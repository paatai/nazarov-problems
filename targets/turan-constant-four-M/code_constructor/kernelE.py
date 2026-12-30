# Curated by Paata Ivanisvili
# Macroscopic sign test. List = clusters (frequency mu*n, multiplicity k). T^ = n-1 prescribed real zeros, base point x0.
# E_t(x)-E_t(x0) = -d/dt log|q(x)/q(x0)| = Re q'(t) l_t(x)/q(x).  Claim to test: sign = sign(x-t) for x0<min(t,x).
import numpy as np, sys
from flint import acb_mat, acb, arb, ctx
I_=acb(0,1)
class Fam:
    def __init__(s,cl,T,x0,prec=1500,c=None):
        ctx.prec=prec; s.cl=cl; s.n=sum(k for _,k in cl); s.idx=[(i,a) for i,(f,k) in enumerate(cl) for a in range(k)]
        s.c=arb(0.5) if c is None else arb(c); s.T=[arb(t) for t in T]; s.x0=arb(x0); assert len(T)==s.n-1
        A=acb_mat([s.ev(t) for t in s.T]+[s.ev(s.x0)]); s.X=A.inv()   # columns = coefficients of the Lagrange functions
        s.q=[s.X[r,s.n-1] for r in range(s.n)]; s.dq=[s.val(s.q,t,1) for t in s.T]
    def ev(s,z,d=0):
        z=acb(z)-s.c; out=[]
        for i,(f,k) in enumerate(s.cl):
            o=I_*arb(f); e=(o*z).exp(); pw=[acb(1)]
            for a in range(1,k): pw.append(pw[-1]*z)
            for a in range(k):
                if d==0: out.append(e*pw[a])
                else: out.append(e*(o*pw[a]+(a*pw[a-1] if a>0 else 0)))
        return out
    def val(s,co,z,d=0): return sum((x*y for x,y in zip(co,s.ev(z,d))),acb(0))
    def logq(s,z): return float(abs(s.val(s.q,z)).log().mid())
    def kernel(s,z):
        e=s.ev(z); v=acb_mat([e])*s.X; q=v[0,s.n-1]
        return np.array([complex(float((s.dq[k]*v[0,k]/q).real.mid()),float((s.dq[k]*v[0,k]/q).imag.mid())) for k in range(s.n-1)])
    def kerPV(s,x,eta): return 0.5*(s.kernel(acb(arb(x),arb(eta)))+s.kernel(acb(arb(x),arb(-eta))))
