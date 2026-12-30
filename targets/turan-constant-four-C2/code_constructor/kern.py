# Curated by Paata Ivanisvili
# L2 extremal value on the exponential scale: list = union of clusters (frequency f_i, multiplicity k_i); E = union of intervals in [0,1]; base point 0
import numpy as np
from flint import acb_mat, acb, arb, ctx
I_=acb(0,1)
def moments(om,A,B,Kmax,c=0.5):
    A=arb(A)-arb(c);B=arb(B)-arb(c)
    if om==0: return [acb((B**(k+1)-A**(k+1))/(k+1)) for k in range(Kmax+1)]
    o=I_*arb(om); eA=(o*A).exp(); eB=(o*B).exp(); out=[(eB-eA)/o]; pa=arb(1);pb=arb(1)
    for k in range(1,Kmax+1):
        pa*=A;pb*=B; out.append((pb*eB-pa*eA)/o-out[-1]*k/o)
    return out
def logK(cl,E,prec=1200,c=0.5):
    ctx.prec=prec
    idx=[(i,a) for i,(f,k) in enumerate(cl) for a in range(k)]; n=len(idx); mom={}
    def key(i,j): return (cl[i][0]-cl[j][0],cl[i][1]+cl[j][1]-2)
    for i in range(len(cl)):
        for j in range(len(cl)):
            q=key(i,j)
            if q in mom: continue
            s=None
            for (A,B) in E:
                v=moments(q[0],A,B,q[1],c); s=v if s is None else [x+y for x,y in zip(s,v)]
            mom[q]=s
    G=acb_mat([[mom[key(i,j)][a+b] for (j,b) in idx] for (i,a) in idx])
    # value at t=0: (0-c)^a e^{-i f c}, in shifted variable t-c = -c
    e=[ (I_*arb(cl[i][0])*arb(-c)).exp()*(arb(-c)**a) for (i,a) in idx]
    X=G.solve(acb_mat([[v] for v in e]))
    # K = e^* G^{-1} e  (up to conjugation)
    v=sum((X[r,0]*e[r].conjugate() for r in range(n)),acb(0)).real
    if not v.is_finite() or v.rel_accuracy_bits()<15: raise ValueError('prec')
    return float(v.log().mid())
def logKpoly(n,d):
    ctx.prec=300; x=arb(2)/arb(d)-1; p0=arb(1);p1=x; s=arb(1)+3*p1*p1 if n>1 else arb(1)
    for j in range(1,n-1):
        p2=((2*j+1)*x*p1-j*p0)/(j+1); p0,p1=p1,p2; s+=(2*j+3)*p1*p1
    return float((s/arb(d)).log().mid())
if __name__=="__main__":
    n=12; print(logK([(0.0,n)],[(.6,1.)]),logKpoly(n,.4)); print(logK([(2.0**-20*j,1) for j in range(6)],[(.6,1.)]),logKpoly(6,.4))
