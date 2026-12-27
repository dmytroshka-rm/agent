#!/bin/bash
# print board without injected lib block
ROOT="$(cd "$(dirname "$0")/.." && pwd)" python3 - "$@" <<'PY'
import sys,os
for f in sys.argv[1:]:
    s=open(os.environ['ROOT']+'/project/'+f+'.dc.html').read()
    if '\n  ctx() { try' in s:
        i=s.index('\n  ctx() { try'); j=s.index('  backHref() {',i); j=s.index('\n',j)+1; s=s[:i]+'\n  /*LIB*/\n'+s[j:]
    s=s[s.index('</helmet>'):]
    print('=====',f); print(s)
PY
