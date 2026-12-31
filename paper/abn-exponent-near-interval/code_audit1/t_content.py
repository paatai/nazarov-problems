# Curated by Paata Ivanisvili
# Contents: sup |F(x)|^2 / int_{R\S}|F|^2 over PW_{tT} for x in Q, = K(x,x)+<(1-M)^{-1}K(.,x),K(.,x)>; slope in t against lambda(x_Q)|Q|/2.
import numpy as np
from multiprocessing import Pool
from flint import ctx, arb, acb, acb_mat
from t_eig import nodes
ctx.prec=230
def logsup(S,T,Q,t,npts=5):
    xs=[];ws=[]; hull=max(b for a,b in T)-min(a for a,b in T)
    for a,b in S:
        L=b-a; n=int(24+2.2*np.pi*t*hull*L/2+30*min(1,L*3)); a=arb(a);b=arb(b)
        for x,w in nodes(n): xs.append(((a+b)/2+(b-a)/2*x).mid()); ws.append(((b-a)/2*w).sqrt().mid())
    n=len(xs); pi=arb.pi(); Tt=[((arb(a)+arb(b))/2*t,(arb(b)-arb(a))*t) for a,b in T]
    def ker(x,y):
        u=x-y; s=acb(0)
        for c,l in Tt:
            k=l if u.contains(0) else (pi*l*u).sin()/(pi*u)
            s+=acb(0,2*pi*c*u).exp()*k
        return acb(s.real.mid(),s.imag.mid())
    M=acb_mat([[ (acb(1) if i==j else acb(0))-ker(xs[i],xs[j])*ws[i]*ws[j] for j in range(n)] for i in range(n)])
    pts=[arb(Q[0]+(Q[1]-Q[0])*(k+.5)/npts) for k in range(npts)]
    B=acb_mat([[ker(xs[i],p)*ws[i] for p in pts] for i in range(n)]); Z=M.solve(B); best=0
    out=[]
    for k,p in enumerate(pts):
        v=ker(p,p)+sum((B[i,k].conjugate()*Z[i,k] for i in range(n)),acb(0)); out.append(float(v.real.log()))
    return max(out)
def job(a):
    name,S,T,Q,t1,t2=a; x=(Q[0]+Q[1])/2; lam=abs(x)/np.sqrt(x*x-.25)
    s=(logsup(S,T,Q,t2)-logsup(S,T,Q,t1))/(2*np.pi*(t2-t1)); return name,t1,t2,s,lam*(Q[1]-Q[0])/2
if __name__=="__main__":
    K=(-.5,.5); Q=(1.0,1.2); L=[]
    for name,T in (("T=K",[K]),("T=K+[.62,.72]",[K,(.62,.72)]),("T=K+[.75,.85]",[K,(.75,.85)]),("T=K+[-.85,-.75]+[1.5,1.6]",[K,(-.85,-.75),(1.5,1.6)])):
        for t1,t2 in ((10,14),(18,24)): L.append((name,[K,Q],T,Q,t1,t2))
    with Pool(8) as p:
        for r in p.map(job,L,chunksize=1): print("%-28s t=%g..%g  content slope %.4f   lambda|Q|/2 = %.4f"%r)
