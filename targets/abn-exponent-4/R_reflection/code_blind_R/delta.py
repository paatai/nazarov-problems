# Curated by Paata Ivanisvili
# High precision computation of delta(S,t Sigma) = 1 - (largest eigenvalue of 1_S Q_{t Sigma} 1_S), F^(xi)=int F e^{-2 pi i x xi}.
import flint, math, random
from flint import arb, acb, acb_mat, arb_mat, ctx
def gl(n):
    xs=[];ws=[]
    for k in range(n):
        x,w=arb.legendre_p_root(n,k,weight=True); xs.append(x); ws.append(w)
    return xs,ws
_c={}
def nodes(S,per):
    X=[];W=[]
    for a,b in S:
        n=max(10,int(per*(b-a))+10); key=(n,ctx.prec)
        if key not in _c: _c[key]=gl(n)
        xs,ws=_c[key]; h=(arb(b)-arb(a))/2; m=(arb(b)+arb(a))/2
        for x,w in zip(xs,ws): X.append(m+h*x); W.append((h*w).sqrt())
    return X,W
def delta(S,Sig,t,prec=260,per=None,it=6):
    ctx.prec=prec; I=acb(0,1); pi=arb.pi()
    band=max(b for a,b in Sig)-min(a for a,b in Sig)
    if per is None: per=int(2.6*t*band+45)
    X,W=nodes(S,per); n=len(X); sh=(max(b for a,b in Sig)+min(a for a,b in Sig))/2
    ends=[(2*pi*t*(arb(a)-arb(sh)),2*pi*t*(arb(b)-arb(sh))) for a,b in Sig]
    tot=sum((q-p for p,q in ends),arb(0))/(2*pi)
    E=[[(acb(0,q*x).exp(),acb(0,p*x).exp()) for p,q in ends] for x in X]
    M=acb_mat(n,n)
    for i in range(n):
        for j in range(i+1):
            if i==j: k=acb(tot)
            else:
                s=acb(0)
                for (ei,fi),(ej,fj) in zip(E[i],E[j]): s+=ei*ej.conjugate()-fi*fj.conjugate()
                k=s/(2*pi*I*(X[i]-X[j]))
            v=-k*W[i]*W[j]; M[i,j]=v.mid(); M[j,i]=v.conjugate().mid()
    for i in range(n): M[i,i]=(M[i,i]+1).mid()
    inv=M.inv(nonstop=True) if False else None
    b=acb_mat(n,1,[acb(random.random()+.1) for _ in range(n)]); lam=None
    for _ in range(it):
        z=M.solve(b,algorithm='approx'); nz=sum((abs(z[i,0])**2 for i in range(n)),arb(0)).sqrt(); nb=sum((abs(b[i,0])**2 for i in range(n)),arb(0)).sqrt()
        lam=(nb/nz).mid(); b=acb_mat(n,1,[(z[i,0]/nz).mid() for i in range(n)])
    return float(lam.log().mid()),n
def slope(S,Sig,c1=16.0,c2=24.0,**k):
    mS=sum(b-a for a,b in S); mG=sum(b-a for a,b in Sig)
    r=[]
    for c in (c1,c2):
        t=c/(math.pi*mS*mG); r.append(-delta(S,Sig,t,**k)[0])
    return (r[1]-r[0])/(c2-c1), r
if __name__=='__main__':
    import time
    t0=time.time(); print('interval/interval',slope([(0,1)],[(0,1)]),time.time()-t0)
    t0=time.time(); print('S=[0,1]+sat, two',slope([(0,1),(1.1,1.3)],[(0,1),(1.5,2.5)]),time.time()-t0)
