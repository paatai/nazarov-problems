# Curated by Paata Ivanisvili
# Hostile audit, N027: recompute the anchors of a certificate of Theorem F2 with low2.cpp and check (3) exactly.  usage: run_low2.py Q C B K cert.json
import sys, json, subprocess
from fractions import Fraction as F
Qs,C,B,K,cert=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
e=lambda f: round(C*f,3)
E=[(C/90,e(.65)),(C/220,e(.87)),(C/450,e(.96)),(C/900,e(.985)),(C/1800,e(1.015)),(C/900,e(1.05)),(C/450,e(1.13)),(C/120,B)]
x=[0.0]
for h,b in [(float('%.6f'%h),float('%.3f'%b)) for h,b in E]:
    s=x[-1]; c=int(round((b-s)/h)); x+=[round((s+(b-s)*t/c)*2**24)/2**24 for t in range(1,c+1)]
d=json.load(open(cert)); Q=F(d['Q']); nodes=[[F(v) for v in n] for n in d['nodes']]; ix={F(v):i for i,v in enumerate(x)}
pts=[(ix.get(n[0]),ix.get(n[2])) for n in nodes]; print('grid points',len(x),' anchors on the grid:',all(None not in p for p in pts))
open('grid.txt','w').write('\n'.join('%.17g'%v for v in x)); open('pts.txt','w').write('\n'.join('%d %d'%p for p in pts))
print(subprocess.run(['./low2',Qs,str(K),'grid.txt','pts.txt','out.txt'],capture_output=True,text=True).stdout.strip())
val=[F(l.split()[2])-F(1,10**17) for l in open('out.txt')]
def bound(G):                                 # largest c obtained with these anchor values: keep the slopes of the certificate, test (3)
    p=F(1); s=1/(2*Q); t0=F(0); m=[]
    for (t,q,be,_),g in zip(nodes,G): p-=q*(t-t0); s-=q*q*(t-t0); t0=t; m.append(g-Q*(p*p-(be-t)*s))
    return t0+p*p/s,min(m),sum(v<0 for v in m)
c,m,bad=bound(val); print('own values: min slack in (3) %.3e, violated anchors %d of %d, c = %.10f'%(float(m),bad,len(nodes),float(c)))
print('own value minus certificate value: min %.3e max %.3e'%(min(float(v-n[3]) for v,n in zip(val,nodes)),max(float(v-n[3]) for v,n in zip(val,nodes))))
