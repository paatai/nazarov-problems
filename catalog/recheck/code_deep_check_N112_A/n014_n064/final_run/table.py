# Curated by Paata Ivanisvili
# FINAL_RUN_14_64.md from the raw outputs only.   usage: python3 table.py raw-folder output.md [notes.md]
import sys, re, os, glob, datetime, subprocess
R,OUT=sys.argv[1:3]; NOTE=open(sys.argv[3],encoding='utf8').read() if len(sys.argv)>3 else ''
g=lambda p,s,d='?': (re.search(p,s) or [None,d])[1]
rows=[]; bad=[]; tot=[0,0,0]
for n in range(41,65):
    f=R+'/n%d.txt'%n
    if not os.path.exists(f): rows.append((n,None)); continue
    s=open(f,encoding='utf8').read()
    if '--- checker 2' not in s or not s.rstrip().endswith('PT') : rows.append((n,None)); continue
    a,b=s.split('--- checker 2'); L1=[z for z in a.split('\n') if z.startswith('THEOREM')]; L2=[z for z in b.split('\n') if z.startswith('n=')]
    ok1=L1==['THEOREM n=%d: OK'%n] and 'exit code 0' in a and 'root ok True cover True' in a; ok2=len(L2)==1 and L2[0].startswith('n=%d OK2 '%n) and 'exit code 0' in b; okp='programs md5: OK' in s
    if not (ok1 and ok2 and okp): bad.append(n)
    e,q,k=(int(g(r"'%s': (\d+)"%z,a,'0')) for z in ('empty','sdp','ball')); e2,q2,k2=(int(g(r"'%s': (\d+)"%z,b,'0')) for z in ('empty','sdp','ball'))
    if (e,q,k)!=(e2,q2,k2): bad.append((n,'counts'))
    c1,c2=int(g(r'cpu (\d+) s',a,'0')),int(g(r'cpu (\d+) s',b,'0')); tot[0]+=e+q+k; tot[1]+=c1; tot[2]+=c2
    rows.append((n,'| %d | %d = %d + %d + %d | %s | %s | %s | `%s` | `%s` | %d | %d | %s |'%(n,e+q+k,q,e,k,g(r'radial pieces (\d+)',a),g(r'min a ([-\d.e+]+)',a),g(r'local ratio ([\d.]+)',a),L1[0] if L1 else 'NO RESULT',' '.join(L2[0].split()[:2]) if L2 else 'NO RESULT',c1,c2,g(r'archive md5: ([0-9a-f]{32})',s))))
done=[n for n,z in rows if z]; miss=[n for n,z in rows if not z]; old=''; oldok=None
f1,f2=R+'/n14_n40_checker1.txt',R+'/n14_n40_checker2.txt'
if os.path.exists(f2) and open(f2).read().rstrip().endswith('PT'):
    s1,s2=open(f1,encoding='utf8').read(),open(f2,encoding='utf8').read(); T=[0,0,0]; r=[]; oldok=True
    for n in range(14,41):
        a=[z for z in s1.split('\n') if z.startswith('n %d {'%n)]; h=[z for z in s1.split('\n') if z.startswith('n %d leaves'%n)]; t='THEOREM n=%d: OK'%n in s1.split('\n'); b=[z for z in s2.split('\n') if z.startswith('n=%d '%n)]; a=a[0] if a else ''; b=b[0] if b else ''
        ok=t and b.startswith('n=%d OK2 '%n) and h and 'root ok True cover True' in h[0]; oldok&=bool(ok); e,q,k=(int(g(r"'%s': (\d+)"%z,a,'0')) for z in ('empty','sdp','ball')); c1,c2=int(g(r'cpu (\d+) s',a,'0')),int(g(r'cpu (\d+) s',b,'0')); T[0]+=e+q+k; T[1]+=c1; T[2]+=c2
        r.append('| %d | %d = %d + %d + %d | %s | %s | %s | %s | %s | %d | %d |'%(n,e+q+k,q,e,k,g(r"'pre': (\d+)",b),g(r'radial pieces (\d+)',a),g(r'min a ([-\d.e+]+)',a),'`THEOREM n=%d: OK`'%n if t else '**NOT PROVED**','`n=%d OK2`'%n if b.startswith('n=%d OK2 '%n) else '**NOT VERIFIED**',c1,c2))
    if 'programs md5: OK' not in s1 or 'programs md5: OK' not in s2: oldok=False
    old='\n## n = 14 to 40\n\nData: `n112_A.tgz` (md5 %s), folder `code_deep_check_N112_A/n014_n040/data`; md5 of the single files: `final_run/n14_n40_data_md5.txt`.\n\n| n | leaves = certificates + empty + ball | auxiliary certificates used (checker 2) | radial pieces (checker 1) | smallest a | checker 1, last line | checker 2 | CPU s, 1 | CPU s, 2 |\n|---|---|---|---|---|---|---|---|---|\n%s\n| sum | %d | | | | | | %d | %d |\n'%(g(r'archive md5: ([0-9a-f]{32})',s1),'\n'.join(r),*T)
    if not oldok: bad.append('14-40')
now=subprocess.run("TZ=America/Los_Angeles date '+%H:%M'",shell=True,capture_output=True,text=True).stdout.strip()
fmt=lambda l: ', '.join(('%d–%d'%(a,b) if b>a else str(a)) for a,b in runs(l))
def runs(l):
    o=[]
    for z in l:
        if o and z==o[-1][1]+1: o[-1][1]=z
        else: o.append([z,z])
    return o
st='**Result: both final checkers accept n = %s.**'%fmt((list(range(14,41)) if oldok else [])+done) if not bad else '**PROBLEMS: %s**'%bad
open(OUT,'w',encoding='utf8').write('''Curated by Paata Ivanisvili

# N112, covariance position: final run of both final checkers

30 December 2026, state %s PT. %s%s

Programs: `checkers_final/` (md5 list in its README, compared before every dimension). Data: only the packed files. Machine: 8 cores, Python 3.12, python-flint 0.9.0. Raw outputs: `final_run/`. This table is made from the raw outputs by `final_run/table.py`.
%s
## n = 41 to 64

| n | leaves = certificates + empty + ball | radial pieces (checker 1) | smallest a | local ratio at the ball (< 1) | checker 1, last line | checker 2 | CPU s, 1 | CPU s, 2 | md5 of certs_n.tgz |
|---|---|---|---|---|---|---|---|---|---|
%s
| sum | %d | | | | | | %d | %d | |
%s'''%(now,st,' Still running or to be run: %s.'%fmt(miss) if miss else '',('\n'+NOTE.strip()+'\n') if NOTE else '','\n'.join(z for n,z in rows if z),*tot,old))
print(st,'missing',miss,'old',oldok)
