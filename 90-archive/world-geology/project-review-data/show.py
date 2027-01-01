#!/usr/bin/env python3
"""Print one message in full detail, including tool inputs and results that the transcripts leave out.
Usage: python3 -I show.py <raw/world-geology-conversations.json> <chatid#n> [max chars per block, default 600] [text to find]"""
import json, sys
src, ref = sys.argv[1:3]; cap = int(sys.argv[3]) if len(sys.argv) > 3 else 600; find = sys.argv[4].lower() if len(sys.argv) > 4 else ''
cid, n = ref.split('#')
c = next(c for c in json.load(open(src)) if c['uuid'].startswith(cid))
m = sorted(c['chat_messages'], key=lambda m: m['created_at'])[int(n) - 1]
print(c['name'], ref, m['sender'], m['created_at'], '(UTC)')
for i, b in enumerate(m['content']):
    s = b.get('text') or (json.dumps(b.get('summaries')) if b['type'] == 'thinking' else '') or (json.dumps(b.get('input')) if b['type'] == 'tool_use' else json.dumps(b.get('content')) if b['type'] == 'tool_result' else '')
    if find and find not in s.lower(): continue
    at = max(0, s.lower().find(find) - cap // 2) if find else 0
    print(f"[{i}] {b['type']} {b.get('name') or ''}{' FAILED' if b.get('is_error') else ''}: {s[at:at + cap]}")
