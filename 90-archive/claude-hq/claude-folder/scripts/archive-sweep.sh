#!/bin/bash
# archive-sweep: applies the archive rules in 30-library/workflows/archive-sweep.md (blueprint §2.4, D010).
# Usage: archive-sweep.sh --dry-run | --apply   [--today YYYY-MM-DD]
#   --dry-run  changes nothing except writing ONE fyi inbox item listing what it would do
#   --apply    moves with mv, rewrites board Done lanes, clears scratch; flags go to ONE approval item
# Eligibility comes from frontmatter and filenames only; boards are the one body it reads (Done lane only).
# Never deletes anything outside .claude/scratch/. Never overwrites: a name clash is flagged, not moved.
set -u
HQ="${HQ_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
cd "$HQ" || exit 1
shopt -s nullglob
MODE=""; TODAY="$(date +%Y-%m-%d)"
while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) MODE=dry ;; --apply) MODE=apply ;;
    --today) TODAY="${2:?}"; shift ;;
    *) MODE="" ; break ;;
  esac; shift
done
[ -z "$MODE" ] && { sed -n '2,7p' "$0" | sed 's/^# \{0,1\}//'; exit 2; }
isdate() { [[ "$1" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]]; }
isdate "$TODAY" || { echo "bad --today: $TODAY" >&2; exit 2; }
days_ago() { date -j -v-"$1"d -f %Y-%m-%d "$TODAY" +%Y-%m-%d 2>/dev/null || date -d "$TODAY - $1 days" +%Y-%m-%d; }
C7="$(days_ago 7)"; C30="$(days_ago 30)"

MOVES=(); CARDS=(); DELS=(); FLAGS=()
fm() { awk -v k="$2" '/^---$/{if(++n==2)exit;next} n==1 && index($0,k": ")==1{print substr($0,length(k)+3);exit}' "$1"; }
plan_move() {  # src dstdir
  local dst="$2/$(basename "$1")"
  if [ -e "$dst" ]; then FLAGS+=("$1: destination $dst already exists, not moved"); else MOVES+=("$1|$2"); fi
}

# 1. Inbox: status closed, closed: date 7+ days ago -> 90-archive/YYYY-MM/
for f in 10-inbox/*.md; do
  [ "$(fm "$f" status)" = "closed" ] || continue
  c="$(fm "$f" closed)"
  if [ -z "$c" ]; then FLAGS+=("$f: closed but no closed: date"); continue; fi
  isdate "$c" || { FLAGS+=("$f: closed: '$c' is not YYYY-MM-DD"); continue; }
  [[ "$c" > "$C7" ]] || plan_move "$f" "90-archive/${c:0:7}"
done

# 2. Session logs: filename date 30+ days ago -> 90-archive/YYYY-MM/logs/
for f in 50-logs/*.md; do
  b="$(basename "$f")"; d="${b:0:10}"
  if ! isdate "$d" || [[ "$b" != *.log.md ]]; then FLAGS+=("$f: name doesn't match YYYY-MM-DD-HHMM-<slug>.log.md"); continue; fi
  [[ "$d" > "$C30" ]] || plan_move "$f" "90-archive/${d:0:7}/logs"
done

# 3. Audit reports: open_findings: 0 and date 30+ days ago -> 90-archive/YYYY-MM/reports/
for f in 40-order/reports/*.md; do
  o="$(fm "$f" open_findings)"; d="$(fm "$f" date)"
  if [ -z "$o" ] || ! isdate "$d"; then FLAGS+=("$f: missing open_findings: or date:"); continue; fi
  [ "$o" = "0" ] && ! [[ "$d" > "$C30" ]] && plan_move "$f" "90-archive/${d:0:7}/reports"
done

# 4. Boards: Done-lane cards with "@done YYYY-MM-DD" 30+ days ago
# awk prints "CARD<TAB>date<TAB>text" for each eligible card (continuation lines joined with \n),
# or, with keep=1, the board minus those cards.
board_awk='
  function flush(){ if(card!=""){ if(lane=="Done" && match(card,/@done [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]/) && substr(card,RSTART+6,10)<=cut){
        if(!keep){ t=card; gsub(/\n/,"\\n",t); printf "CARD\t%s\t%s\n", substr(card,RSTART+6,10), t } }
      else if(keep) printf "%s", card } card="" }
  /^## /        { flush(); lane=substr($0,4); if(keep) print; next }
  /^%% kanban:settings/ { flush(); lane=""; if(keep) print; next }
  /^- \[/       { flush(); card=$0 "\n"; next }
  card!="" && /^[ \t]+[^ \t]/ { card=card $0 "\n"; next }
  { flush(); if(keep) print }
  END { flush() }'
for f in 20-projects/*/*.board.md 20-projects/ttrpg-campaigns/*/*.board.md; do
  n="$(awk -v cut="$C30" -v keep=0 "$board_awk" "$f" | grep -c '^CARD' || true)"
  [ "$n" -gt 0 ] && CARDS+=("$f|$n")
done

# 5. Scratch: files older than 24h are deleted (Law 1 exception)
SCR="$HQ/.claude/scratch"
if [ -d "$SCR" ] && [ "$(basename "$(dirname "$SCR")")/$(basename "$SCR")" = ".claude/scratch" ]; then
  while IFS= read -r p; do DELS+=("${p#$HQ/}"); done < <(find "$SCR" -mindepth 1 -type f -mmin +1440 ! -name '.gitkeep' | sort)
fi

# ---- Report ----
summary="${#MOVES[@]} moves, ${#CARDS[@]} boards with old Done cards, ${#DELS[@]} scratch deletions, ${#FLAGS[@]} flags"
detail() {
  echo "### Moves"; for m in "${MOVES[@]+"${MOVES[@]}"}"; do echo "- \`${m%%|*}\` → \`${m#*|}/\`"; done; [ ${#MOVES[@]} -eq 0 ] && echo "- none"
  echo "### Board Done cards (30+ days)"; for c in "${CARDS[@]+"${CARDS[@]}"}"; do echo "- \`${c%%|*}\`: ${c#*|} cards → \`90-archive/YYYY-MM/YYYY-MM-<slug>.board-done.md\`"; done; [ ${#CARDS[@]} -eq 0 ] && echo "- none"
  echo "### Scratch deletions (older than 24h)"; for d in "${DELS[@]+"${DELS[@]}"}"; do echo "- \`$d\`"; done; [ ${#DELS[@]} -eq 0 ] && echo "- none"
  echo "### Flags (not touched; need a decision)"; for x in "${FLAGS[@]+"${FLAGS[@]}"}"; do echo "- $x"; done; [ ${#FLAGS[@]} -eq 0 ] && echo "- none"
}
new_item() {  # title kind -> prints path of a new, unused inbox filename
  local base="10-inbox/$TODAY-claude-hq-$1" p i=2; p="$base.md"
  while [ -e "$p" ]; do p="$base-$i.md"; i=$((i+1)); done; echo "$p"
}

if [ "$MODE" = dry ]; then
  out="$(new_item archive-sweep-dry-run)"
  { printf -- '---\ntype: inbox\ncssclasses:\n  - hq-inbox\nkind: fyi\nproject: claude-hq\nfrom: claude\nstatus: open\ndone: false\npriority: low\ncreated: %s\nclosed:\n---\n' "$TODAY"
    printf '## Ask\nNo answer needed. Tick `done` at the top once read.\n\n## Context\nArchive sweep dry run (%s): %s. Nothing was changed.\n[[#Detail]] · [[archive-sweep]]\n\n## Detail\n' "$TODAY" "$summary"
    detail; } > "$out"
  echo "DRY RUN ($TODAY): $summary"; detail; echo "Wrote $out"; exit 0
fi

# ---- Apply ----
for m in "${MOVES[@]+"${MOVES[@]}"}"; do
  src="${m%%|*}"; dir="${m#*|}"; mkdir -p "$dir" && mv -n "$src" "$dir/" && echo "moved $src -> $dir/"
done
for c in "${CARDS[@]+"${CARDS[@]}"}"; do
  f="${c%%|*}"; slug="$(basename "$f" .board.md)"
  awk -v cut="$C30" -v keep=0 "$board_awk" "$f" | while IFS=$'\t' read -r _ d text; do
    a="90-archive/${d:0:7}/${d:0:7}-$slug.board-done.md"; mkdir -p "$(dirname "$a")"
    [ -e "$a" ] || printf -- '---\ntype: board-archive\nproject: %s\n---\n' "$slug" > "$a"
    printf '%b' "$text" >> "$a"
  done
  tmp="$SCR/$(basename "$f").sweep-tmp"
  awk -v cut="$C30" -v keep=1 "$board_awk" "$f" > "$tmp" && mv "$tmp" "$f" && echo "board $f: ${c#*|} Done cards archived"
done
for d in "${DELS[@]+"${DELS[@]}"}"; do
  p="$HQ/$d"; case "$p" in "$SCR"/*) rm -f -- "$p" && echo "deleted $d" ;; esac
done
[ -d "$SCR" ] && find "$SCR" -mindepth 1 -type d -empty -delete
if [ ${#FLAGS[@]} -gt 0 ]; then
  out="$(new_item archive-sweep-flags)"
  { printf -- '---\ntype: inbox\ncssclasses:\n  - hq-inbox\nkind: approval\nproject: claude-hq\nfrom: claude\nstatus: open\ndone: false\ndecision: pending\npriority: med\ncreated: %s\nclosed:\n---\n' "$TODAY"
    printf '## Ask\nThe sweep skipped %s item(s) that match no rule exactly. Approve fixing them as listed, or say how.\n\n## Context\n[[#Detail]] · [[archive-sweep]]\n\n## Decision\n- [ ] Approve\n- [ ] Changes (write them below)\n- [ ] Reject\n> Changes:\n\n## Detail\n' "${#FLAGS[@]}"
    detail; } > "$out"
  echo "Flags written to $out"
fi
echo "APPLIED ($TODAY): $summary"
