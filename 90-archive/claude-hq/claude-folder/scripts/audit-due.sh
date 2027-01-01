#!/bin/bash
# audit-due: prints only the Inquisitor audits that are due (blueprint §4.6, D010). Read-only.
# Usage: audit-due.sh [--today YYYY-MM-DD]
# Output, one line per due audit:  <inquisitor> <TAB> <target> <TAB> diff|full <TAB> <reasons>
# Reads: charter/report/state frontmatter, and log FILENAMES in 50-logs/ (never log bodies).
#   activity:N          N+ logs for the target dated after the last report's date
#   milestone:phase-end state `phase` differs from the last report's `phase`
#   full:quarterly      no full audit in the last 90 days
#   (no report yet)     due as a full baseline audit
#   manual              never printed
set -u
HQ="${HQ_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
cd "$HQ" || exit 1
shopt -s nullglob
TODAY="$(date +%Y-%m-%d)"
[ "${1:-}" = "--today" ] && TODAY="${2:?}"
[[ "$TODAY" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || { echo "bad --today" >&2; exit 2; }
C90="$(date -j -v-90d -f %Y-%m-%d "$TODAY" +%Y-%m-%d 2>/dev/null || date -d "$TODAY - 90 days" +%Y-%m-%d)"

fm() { awk -v k="$2" '/^---$/{if(++n==2)exit;next} n==1 && index($0,k": ")==1{print substr($0,length(k)+3);exit}' "$1"; }
list() { echo "$1" | tr -d '[]' | tr ',' '\n' | sed 's/^ *//;s/ *$//' | grep -v '^$'; }

# slug -> phase, from state frontmatter (both project locations)
STATES=(20-projects/*/*.state.md 20-projects/ttrpg-campaigns/*/*.state.md)
phase_of() { local f; for f in "${STATES[@]+"${STATES[@]}"}"; do [ "$(fm "$f" project)" = "$1" ] && { fm "$f" phase; return; }; done; }
ALL_SLUGS="$(for f in "${STATES[@]+"${STATES[@]}"}"; do fm "$f" project; done | sort -u)"

# report index: auditor|target|date|audit|phase
REPORTS="$(for f in 40-order/reports/*.md; do
  printf '%s|%s|%s|%s|%s\n' "$(fm "$f" auditor)" "$(fm "$f" target)" "$(fm "$f" date)" "$(fm "$f" audit)" "$(fm "$f" phase)"; done)"

for ch in 40-order/inquisitors/*.charter.md; do
  name="$(fm "$ch" name)"; [ -n "$name" ] || name="$(basename "$ch" .charter.md)"
  triggers="$(list "$(fm "$ch" triggers)")"
  targets="$(list "$(fm "$ch" targets)")"
  [ "$targets" = "all" ] && targets="$ALL_SLUGS"
  for t in $targets; do
    mine="$(echo "$REPORTS" | awk -F'|' -v a="$name" -v t="$t" '$1==a && $2==t' | sort -t'|' -k3)"
    last="$(echo "$mine" | tail -1)"; ldate="$(echo "$last" | cut -d'|' -f3)"; lphase="$(echo "$last" | cut -d'|' -f5)"
    lfull="$(echo "$mine" | awk -F'|' '$4=="full"{d=$3} END{print d}')"
    reasons=(); kind=diff
    if [ -z "$ldate" ]; then
      reasons+=("no baseline report"); kind=full
    else
      for tr in $triggers; do
        case "$tr" in
          activity:*)
            n="$(ls 50-logs/ | awk -v t="$t" -v d="$ldate" '
                 $0 ~ "^[0-9]{4}-[0-9]{2}-[0-9]{2}-[0-9]{4}-" && substr($0,17)==t".log.md" && substr($0,1,10)>d' | wc -l | tr -d ' ')"
            [ "$n" -ge "${tr#activity:}" ] && reasons+=("activity: $n logs since $ldate") ;;
          milestone:phase-end)
            p="$(phase_of "$t")"
            [ -n "$lphase" ] && [ -n "$p" ] && [ "$p" != "$lphase" ] && reasons+=("phase $lphase → $p") ;;
          full:quarterly)
            if [ -z "$lfull" ] || ! [[ "$lfull" > "$C90" ]]; then reasons+=("quarterly full due (last full: ${lfull:-never})"); kind=full; fi ;;
        esac
      done
    fi
    [ ${#reasons[@]} -gt 0 ] && printf '%s\t%s\t%s\t%s\n' "$name" "$t" "$kind" "$(IFS=';'; echo "${reasons[*]}" | sed 's/;/; /g')"
  done
done
exit 0
