# Curated by Paata Ivanisvili
# Theorem D for lists that are NOT symmetric: needed sign  Re Y >= 0 (x*<s<x), Re Y <= 0 (x*<x<s), Y = w'(s)[1/(w(x)-w(s)) - 1/(w(x*)-w(s))], w the pencil of T' (m-1 real nodes)
# phase defect = arg of Y/(polynomial value); find the largest |defect| over real nodes in [0,1] as a function of s = S/m.
import numpy as np, flint, sys, time
from flint import acb, acb_mat, arb
flint.ctx.prec=700; I_=acb(0,1)
def D(lam,X):   # normalised determinant I_Lambda(X) up to a constant depending on Lambda only: det / Vandermonde(X), confluent only for a double first node
    n=len(lam); A=acb_mat([[ (I_*acb(l*x)).exp() for l in lam] for x in X]); return A.det()
def defect(lam,xs,x,s,Tp):
    e=arb('1e-12'); A=lambda *z: [arb(repr(float(a))) if not isinstance(a,arb) else a for a in z]
    lam=A(*lam); Tp=A(*Tp); xs,x,s=A(xs,x,s); s2=s+e
    ss=D(lam,[s,s2]+Tp)/acb(s-s2); xx=D(lam,[xs,x]+Tp)/acb(xs-x); a=D(lam,[s,x]+Tp)/acb(s-x); b=D(lam,[s,xs]+Tp)/acb(s-xs)
    # node ordering signs are the same for all four after division by the differences of the two moving nodes and by prod (moving - T')
    pr=lambda u,v: acb(1)
    def P(u): 
        r=arb(1)
        for t in Tp: r*= (u-t)
        return acb(r)
    q=(ss/(P(s)*P(s2)))*(xx/(P(xs)*P(x)))/((a/(P(s)*P(x)))*(b/(P(s)*P(xs)))); return float(q.arg()), float(abs(a/(P(s)*P(x))).log()), float(abs(q))
def lists(rng,m,s):
    n=m+1; S=s*m; t=rng.integers(0,5); e=1e-4*S/m
    if t==0: a=rng.integers(1,n); l=np.where(np.arange(n)<a,0,1)*S+e*np.arange(n)
    elif t==1: l=np.sort(rng.random(n))*S
    elif t==2: l=np.concatenate([e*np.arange(n-1),[S]])
    elif t==3: p=np.sort(rng.random(2)); l=np.where(rng.random(n)<p[0],0,np.where(rng.random(n)<.5,rng.random(),1))*S+e*np.arange(n)
    else: l=np.sort(rng.random(n)**rng.choice([2,4]))*S
    l=np.sort(l); return (l-l[0])*S/(l[-1]-l[0])
def nodes(rng,k):
    t=rng.integers(0,5); e=1e-4
    if t==0: v=rng.random(k)
    elif t==1: v=np.full(k,1.)-e*rng.random(k)*5
    elif t==2: v=np.where(rng.random(k)<rng.random(),0.,1.)+e*rng.random(k)*np.where(rng.random(k)<.5,1,1)
    elif t==3: v=np.full(k,rng.random())+e*rng.random(k)
    else: v=np.full(k,0.)+e*rng.random(k)
    return np.clip(np.sort(v)+e*1e-2*np.arange(k),0,1.001)
if __name__=="__main__":
    seed,m,TT=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[4]); rng=np.random.default_rng(seed)
    for s in eval(sys.argv[3]):
        best=0; t0=time.time(); c=0
        while time.time()-t0<TT:
            lam=lists(rng,m,s); Tp=nodes(rng,m-1); xs,x,q=(np.sort(rng.random(3)) if rng.random()<.6 else np.array([0.,rng.random(),1.])) 
            if rng.random()<.5: x,q=q,x
            if min(abs(xs-x),abs(x-q),abs(xs-q))<1e-3: continue
            try: d,_,_=defect(lam,xs,x,q,Tp)
            except Exception: continue
            c+=1
            if abs(d)>best: best=abs(d); keep=(np.round(lam/(s*m),2).tolist(),np.round(Tp,2).tolist(),round(xs,2),round(x,2),round(q,2))
        print("m=%d s=%.2f: largest |phase defect| %.4f (pi/2 = 1.5708), %d samples, %s"%(m,s,best,c,keep),flush=True)
