# Curated by Paata Ivanisvili
import re, json
out=[]
# t2: reflection
cur=None; adm={}; non={}
for l in open('t2.txt'):
    m=re.match(r'T=(\d+)',l)
    if m: cur=int(m.group(1)); continue
    m=re.match(r'\s+c=([\d.]+) (\w+): .*= (.*)',l); v=[float(x) for x in m.group(3).split()]
    (adm if m.group(2)=='adm' else non).setdefault((cur,m.group(1)),v)
for T in (10,20,30):
    out.append(f"t2 T={T}: max rho over admissible mirrors {max(max(v) for k,v in adm.items() if k[0]==T):+.4f}; not admissible c=1.15: {[v for v in non[(T,'1.15')][:3]]}, c=0.55 max {max(non[(T,'0.55')]):+.4f}")
# t1: reality on the real axis
cur=None; d={}
for l in open('t1.txt'):
    m=re.match(r'T=(\d+)',l)
    if m: cur=int(m.group(1)); continue
    m=re.match(r'\s+x=([-\d.]+): psi=([\d.]+)',l)
    if m: d.setdefault(cur,{})[m.group(1)]=float(m.group(2))
for T in sorted(d): x=max(d[T],key=d[T].get); out.append(f"t1 T={T}: max psi {d[T][x]:.4f} at x={x}; at x=0.95 {d[T]['0.95']:.4f}")
for l in open('t3.txt'):
    m=re.match(r'(\w) T=(\d+) t=([\d.]+): .*points: (.*)',l); v=[float(x) for x in m.group(4).split()]; out.append(f"t3 {m.group(1)} T={m.group(2)}: max psi over 11 points {max(v):.4f}")
# t4b
nm=None
for l in open('t4b.txt'):
    if l.startswith('S='): nm=l.strip(); rows=[]; out.append(nm); continue
    m=re.match(r'\s+T=([\d.]+): Phi-Phi_int=([-\d.]+), 1-lambda=(1e[-\d.]+)(?: rate ([\d.]+) \(intervals ([\d.]+)\))?',l)
    if m and float(m.group(1))>=60: out.append(f"    T={m.group(1)} 1-lambda={m.group(3)} rate={m.group(4)} (intervals {m.group(5)})")
# w1
for f in ('w1a.txt','w1b.txt','w1c.txt'):
    try:
        for l in open(f):
            x=json.loads(l); out.append(f"{f} {x['S']}: T0={x['T0']} evals={x['evaluations']} E>0: {x['of them E>0']} best {x['best E(T0)']} end slope {x['slope of E/(2 pi t) at the end']}")
    except FileNotFoundError: out.append(f+' not there yet')
# weighted
for l in open('wreal.txt'):
    m=re.match(r't=(\d+)',l); v=re.findall(r'([-\d.]+): psi=([\d.]+), chi/pi=([\d.]+)',l); b=max(v,key=lambda z: float(z[1])); out.append(f"wreal t={m.group(1)}: max psi {b[1]} at x={b[0]}; chi/pi at 1.05: {[z[2] for z in v if z[0]=='1.05'][0]}, at 1.35: {[z[2] for z in v if z[0]=='1.35'][0]}")
for l in open('wrefl.txt'):
    v=[float(x) for part in re.findall(r'c=[\d.]+: ([-\d. ]+)',l) for x in part.split()]; out.append(f"wrefl {l.split(':')[0]}: max rho {max(v):+.4f}")
print("\n".join(out)); open('extract.txt','w').write("\n".join(out))
