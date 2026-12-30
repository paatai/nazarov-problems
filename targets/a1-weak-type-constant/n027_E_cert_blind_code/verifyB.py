# Curated by Paata Ivanisvili
# Exact check (64-bit integers, unit 1/T, T=10^12) of the certificate for reading B. All quantities are integers; no rounding.
# Usage: python3 verifyB.py file Qp Qq Bnum Bden n K i1 g(1000ths, <0) eta(10^-6)
import numpy as np, sys
from fractions import Fraction as Fr
T=10**12
def I(x):
    x=Fr(x)*T; assert x.denominator==1; return int(x)
fn=sys.argv[1]; Qp,Qq,Bn,Bd,n,K,i1,gm,em=map(int,sys.argv[2:])
Q=Fr(Qp,Qq); h=Fr(Bn,Bd*n); h2=I(h/2); p=[Fr(k**3,K**3) for k in range(K+1)]
P=np.array([I(x) for x in p],dtype=np.int64); PQ=np.array([I(x*Q) for x in p],dtype=np.int64)
W=np.fromfile(fn,dtype=np.int64).reshape(K+1,n+1,n+1).copy()
idx=np.arange(n+1,dtype=np.int64); X=np.abs(idx[:,None]-idx[None,:])*h2          # |x|
for k in range(K+1):
    b=I(Q*(1-p[k])); W[k,0,:]=b-X[0,:]; W[k,:,0]=b-X[:,0]
assert (np.abs(W)<100*T).all()
ok={}
ok['V0 symmetric']=bool((W==W.transpose(0,2,1)).all())
R=W[:,:,1:]                                                                       # rows b=j*h, j>=1, variable a=i*h
ok['V1 concave']=bool((R[:,:-2,:]+R[:,2:,:]<=2*R[:,1:-1,:]).all() and (R[:,1,:]-R[:,0,:]<=h2).all())
f=W[:,:,n]; dn=f-W[:,:,n-1]; D=f[:,1:]-f[:,:-1]; m=np.arange(n,dtype=np.int64)
ok['V2 side b=B']=bool((n*dn[:,:-1]+n*h2+m*(D-h2)>=0).all() and (n*dn[:,1:]+n*h2+(m+1)*(D-h2)>=0).all() and (D[:,-1]>=0).all())
mx=np.maximum(np.maximum(W[:,:-1,:-1],W[:,1:,:-1]),np.maximum(W[:,:-1,1:],W[:,1:,1:]))
Phi=W+PQ[:,None,None]; good=True
corners=[(slice(None,-1),slice(None,-1)),(slice(1,None),slice(None,-1)),(slice(None,-1),slice(1,None)),(slice(1,None),slice(1,None))]
neg=mx<=0; assert neg[K].all(); k0=neg.argmax(axis=0)                             # smallest k with W_k<=0 on the cell
for l in range(K+1):
    need=mx[l]>0; done=~need
    for e in range(K+1):                                                          # try k0, k0+1, ...
        k=np.minimum(k0+e,K); t=~done & np.take_along_axis(neg,k[None],0)[0]
        for c in corners: t&=np.take_along_axis(Phi[(slice(None),)+c],k[None],0)[0]<=Phi[(l,)+c]
        done|=t
        if done.all(): break
    good&=bool(done.all())
ok['V3 slope condition']=good
tc=(W+P[:,None,None]+X>=0)[:,1:,1:].all()
dg=all((W[:,i:i+2,i:i+2]+P[:,None,None]>=0)[:, (0 if i else 1):, (0 if i else 1):].all() for i in range(n))
c00=(W[:,0,0]+P>=0).all() and (W[:,0,1]+P>=0).all()
ok['V4 terminal']=bool(tc and dg and c00)
g=Fr(gm,1000); eta=Fr(em,10**6); assert -1<=g<0
Wc=W[:,:i1+1,i1:]; Xc=X[:i1+1,i1:]; gX=Xc*gm; assert (np.abs(gX)<2**62).all()
E=I(eta)
c1=(1000*(Wc+PQ[:,None,None])<=1000*E+gX)                                          # W_k+p_k Q <= eta+g|x|
c2=(1000*Qp*(Wc+P[:,None,None])<=1000*Qq*E+Qp*gX)                                  # Q(W_k+p_k) <= eta+Q g|x|
c=c1&c2; cell=c[:,:-1,:-1]&c[:,1:,:-1]&c[:,:-1,1:]&c[:,1:,1:]
ok['V5 cross region']=bool(cell.any(axis=0).all() and Q-eta<=(1+g)*i1*h/2 and eta<Q*(-g))
bound=i1*h/(1-eta/(Q*(-g)))
print('Q=%s box %s n=%d h=%s K=%d c1=%s eta=%s theta=%s'%(Q,Fr(Bn,Bd),n,h,K,i1*h,eta,-g)); print(ok)
print('ALL OK: C(%s) <= %s = %.6f'%(Q,bound,float(bound)) if all(ok.values()) else 'FAILED')
