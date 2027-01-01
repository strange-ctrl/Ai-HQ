#!/bin/bash
# hq-scan: frontmatter-only scans for Claude-HQ. Never reads a body line (awk stops at the 2nd `---`).
# Usage (run from anywhere):
#   hq-scan.sh inbox <slug>   answered items + your open requests for <slug> (boot step 3; D003–D005)
#   hq-scan.sh open  [slug]   all unclosed items (optionally one slug), as: file<TAB>kind<TAB>from<TAB>status
#   hq-scan.sh counts         unclosed inbox items per project slug
#   hq-scan.sh states         status/now/blocker/needs_me/updated/phase for every project (both locations)
# Read-only. Exit 0 with no output = nothing found.
set -u
HQ="${HQ_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
cd "$HQ" || exit 1
shopt -s nullglob

# Emits one line per file: file \t project \t kind \t from \t status \t decision \t done
fm_inbox() {
  [ $# -eq 0 ] && return 0
  awk 'FNR==1{n=0;p="";k="";f="";st="";d="";dn="false"}
       /^---$/{if(++n==2){printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\n",FILENAME,p,k,f,st,d,dn;nextfile}next}
       n==1{ if(sub(/^project: /,""))p=$0; else if(sub(/^kind: /,""))k=$0; else if(sub(/^from: /,""))f=$0;
             else if(sub(/^status: /,""))st=$0; else if(sub(/^decision: /,""))d=$0; else if(sub(/^done: /,""))dn=$0 }' "$@"
}

case "${1:-}" in
  inbox)
    s="${2:?usage: hq-scan.sh inbox <slug>}"
    fm_inbox 10-inbox/*-"$s"-*.md | awk -F'\t' -v s="$s" '
      $2==s && $5!="closed" && ($7=="true" || $5=="answered" || ($6!="" && $6!="pending") || ($4=="me" && $5=="open")) {print $1}'
    ;;
  open)
    s="${2:-}"
    if [ -n "$s" ]; then set -- 10-inbox/*-"$s"-*.md; else set -- 10-inbox/*.md; fi
    fm_inbox "$@" | awk -F'\t' -v s="$s" '$5!="closed" && (s=="" || $2==s) {printf "%s\t%s\t%s\t%s\n",$1,$3,$4,$5}'
    ;;
  counts)
    fm_inbox 10-inbox/*.md | awk -F'\t' '$5!="closed"{c[$2==""?"(no project)":$2]++} END{for(k in c)printf "%s\t%d\n",k,c[k]}' | sort
    ;;
  states)
    set -- 20-projects/*/*.state.md 20-projects/ttrpg-campaigns/*/*.state.md
    [ $# -eq 0 ] && exit 0
    awk 'FNR==1{n=0} /^---$/{if(++n==2)nextfile;next}
         n==1 && /^(project|status|phase|now|blocker|needs_me|updated):/{print FILENAME": "$0}' "$@"
    ;;
  *)
    sed -n '2,8p' "$0" | sed 's/^# \{0,1\}//'; exit 2 ;;
esac
