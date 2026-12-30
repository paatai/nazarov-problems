# Curated by Paata Ivanisvili
# compares every tex passage copied in the object with the cited lines of the repository files
import re
t=open('/tmp/w/N47.md',encoding='utf8').read()
pat=re.compile(r'\*\[(paper/[^,]+\.tex), lines? (\d+)(?:–(\d+))?\]\*\s*\n+```tex\n(.*?)\n```',re.S)
norm=lambda s: re.sub(r'\s+',' ',s).strip()
for m in pat.finditer(t):
    f,a,b,body=m.group(1),int(m.group(2)),m.group(3),m.group(4)
    b=int(b) if b else a
    L=open(f,encoding='utf8').read().split('\n')
    src=norm('\n'.join(L[a-1:b])); q=norm(body)
    full=norm('\n'.join(L))
    print(f.split('/')[1],a,b,'exact' if src==q else ('found elsewhere in file' if q in full else 'DIFFERENT'))
