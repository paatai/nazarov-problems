# Curated by Paata Ivanisvili
# Second search, only Sigma with 2 or 3 intervals, c from 20 to 30 (T = S'): slope of log(1/delta(S,t Sigma)) per 2 pi t, compared with |Sigma| m(S), for S with (W1),(W2).
import sys, math, random, time
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','R_reflection','code_blind_R'))
from delta import slope
from martin import Martin
random.seed(int(sys.argv[1])); T=float(sys.argv[2]); c1,c2=20.0,30.0
ref=slope([(0,1)],[(0,1)],c1,c2,prec=260)[0]; print('reference (interval/interval, limit 1):',ref,flush=True)
def lu(a,b): return math.exp(random.uniform(math.log(a),math.log(b)))
def side(e):
    if e<=0: return []
    g=lu(.01,.95)*e; r=[(g,e)]
    if random.random()<.4 and e-g>.02:
        p=g+(e-g)*random.uniform(.2,.6); q=p+(e-p)*random.uniform(.1,.6); r=[(g,p),(q,e)]
    return r
def ok(eR,eL,gR,gL): return eR+eL/2<=.5 and eL+eR/2<=.5 and (eR==0 or 3*eR<=1+2*gR) and (eL==0 or 3*eL<=1+2*gL)
best=[];t0=time.time();k=0
while time.time()-t0<T:
    eR=random.choice([0,lu(.05,.5)]); eL=random.choice([0,lu(.05,.5)])
    if eR+eL==0: continue
    R,L=side(eR),side(eL)
    if not ok(eR,eL,R[0][0] if R else 0,L[0][0] if L else 0): continue
    S=[(-b,-a) for a,b in reversed(L)]+[(0.0,1.0)]+[(1+a,1+b) for a,b in R]
    N=random.choice([2,2,3]); Sig=[];x=0
    for _ in range(N):
        l=lu(.1,1); Sig.append((x,x+l)); x+=l+lu(.01,1.0)
    m=sum(b-a for a,b in Sig); Sig=[(a/m,b/m) for a,b in Sig]
    s=slope(S,Sig,c1,c2,prec=260)[0]; mS=sum(b-a for a,b in S); r=s*mS/2/Martin(S).m()/ref; k+=1
    best.append((r,2*Martin(S).m()/mS,S,Sig)); best.sort(key=lambda z:-z[0]); best=best[:6]
print('configurations',k)
for r,q,S,Sig in best: print('ratio %.4f  2m(S)/|S| %.4f'%(r,q),[(round(a,3),round(b,3)) for a,b in S],[(round(a,3),round(b,3)) for a,b in Sig])
