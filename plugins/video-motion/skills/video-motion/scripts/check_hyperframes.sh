#!/bin/zsh
# uso: chk.sh <pasta-do-projeto>
cd "$1" && npx hyperframes check --json > "$TMPDIR/chk.json" 2>/dev/null
python3 -I -c "
import json,os
raw=open(os.environ['TMPDIR']+'/chk.json').read(); d,_=json.JSONDecoder().raw_decode(raw[raw.find('{'):])
print('ok=',d.get('ok'))
seen=set()
def walk(x):
  if isinstance(x,dict):
    if 'code' in x and 'severity' in x:
      if x['severity']=='info': return
      k=(x['code'],x.get('selector'))
      if k in seen: return
      seen.add(k); print(x['severity'][:4], x['code'], x.get('selector',''), x.get('time',''), '|', (x.get('message') or '')[:170]); return
    for v in x.values(): walk(v)
  elif isinstance(x,list):
    for v in x: walk(v)
walk(d)
"
