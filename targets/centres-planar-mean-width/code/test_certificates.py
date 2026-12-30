# Curated by Paata Ivanisvili
# Sanity test (floating point, not part of the proof): certificate bounds versus a conic program for the primal problem (package cvxpy)
import sys,math,random
import numpy as np, cvxpy as cp

from certlib import *
def primal(k,mu,d,h,N=60):
    s,c=math.sin(d),math.cos(d); obj=2/3*s*s*c-2*mu; cons=[]; tops=[]
    for y0 in (s,-s):
        y=y0+(h-y0)*(1-np.cos(np.linspace(0,math.pi,N+1)))/2; x=cp.Variable(N+1); dy=np.diff(y)
        cons+= [x[0]==c, x<=np.sqrt(np.maximum(1-y*y,0))]
        sl=cp.multiply(cp.diff(x),1/dy); cons.append(cp.diff(sl)<=0)
        ln=cp.sum(cp.norm(cp.vstack([dy,cp.diff(x)]),axis=0))
        # exact moment of piecewise linear x: int (y-k)x
        a,b=y[:-1]-k,y[1:]-k; w0=dy*(2*a+b)/6; w1=dy*(a+2*b)/6
        obj=obj-mu*ln+w0 @ x[:-1]+w1 @ x[1:]; tops.append(x[N])
    w=tops[0]+tops[1]; cons.append(w>=0); obj=obj-mu*w
    p=cp.Problem(cp.Maximize(obj),cons); p.solve(solver=cp.CLARABEL); return p.value
random.seed(5); res=[]
for t in range(60):
    d=random.choice([0.0,random.uniform(0,0.3),random.uniform(0.3,1.16)]); mu=random.choice([random.uniform(0.003,0.05),random.uniform(0.05,0.2)]); k=random.uniform(0.34,0.43)
    hm=(3*k+math.sin(d))/2
    if hm>=0.99: continue
    p=plan(k,mu,d,hm)
    if p is None: continue
    try: v=verify(k,mu,d,hm,p[1])
    except ArithmeticError as e: print("skip",e); continue
    hs=[hm+(1-hm)*u for u in (0,0.1,0.25,0.4,0.55,0.7,0.85,0.95,1.0)]
    pr=[primal(k,mu,d,h) for h in hs]; m=max(x for x in pr if x is not None)
    res.append(float(v.mid())-m); print("d %.3f k %.4f mu %.4f bound %.6f primal max %.6f (h=%.3f) gap %.2e"%(d,k,mu,float(v.mid()),m,hs[pr.index(m)],res[-1]),flush=True)
print("tests",len(res),"min gap %.2e  max gap %.2e"%(min(res),max(res)))
