# Curated by Paata Ivanisvili
# Independent check of Lemma 11.2 (exact recursion), Lemma 11.3 and (11.15), (11.16)
from fractions import Fraction as F
import numpy as np, sys
# Laurent polynomials in Z=e^{i th}: dict k->coefficient (Gaussian rationals as pairs)
class L:
    def __init__(s,d=None): s.d={k:v for k,v in (d or {}).items() if v!=(0,0)}
    def __add__(a,b):
        d=dict(a.d)
        for k,v in b.d.items():
            u=d.get(k,(F(0),F(0))); d[k]=(u[0]+v[0],u[1]+v[1])
        return L(d)
    def sc(a,c): return L({k:(v[0]*c,v[1]*c) for k,v in a.d.items()})
    def __sub__(a,b): return a+b.sc(F(-1))
    def __mul__(a,b):
        d={}
        for k,v in a.d.items():
            for l,w in b.d.items():
                u=d.get(k+l,(F(0),F(0)))
                d[k+l]=(u[0]+v[0]*w[0]-v[1]*w[1],u[1]+v[0]*w[1]+v[1]*w[0])
        return L(d)
    def der(a): return L({k:(-k*v[1],k*v[0]) for k,v in a.d.items()})
    def prim0(a): # primitive vanishing at 0; needs zero mean
        assert a.d.get(0,(0,0))==(0,0)
        d={k:(v[1]/k,-v[0]/k) for k,v in a.d.items()}
        s=(sum(v[0] for v in d.values()),sum(v[1] for v in d.values()))
        d[0]=(-s[0],-s[1]); return L(d)
    def divsin(a): # divide by sin = (Z-Z^-1)/(2i)
        d=dict(a.d); q={}
        while any(v!=(0,0) for v in d.values()):
            k=max(k for k,v in d.items() if v!=(0,0)); v=d[k]
            # v Z^k = c*(Z^{k})/(2i) -> c = 2i v
            c=(-2*v[1],2*v[0]); q[k-1]=c
            d[k]=(F(0),F(0))
            u=d.get(k-2,(F(0),F(0))); d[k-2]=(u[0]+v[0],u[1]+v[1])
            assert len(q)<400
        return L(q)
    def refl(a): # th -> pi-th : Z -> -Z^{-1}
        return L({-k:(v[0]*(-1)**k,v[1]*(-1)**k) for k,v in a.d.items()})
    def ev(a,th):
        th=np.asarray(th,dtype=complex); r=0
        for k,v in a.d.items(): r=r+complex(float(v[0]),float(v[1]))*np.exp(1j*k*th)
        return r
SIN=L({1:(F(0),F(-1,2)),-1:(F(0),F(1,2))})
def ser_mul(a,b,K):
    r=[L() for _ in range(K+1)]
    for i,x in enumerate(a):
        if not x.d: continue
        for j,y in enumerate(b):
            if i+j<=K and y.d: r[i+j]=r[i+j]+x*y
    return r
def Eser(X,ecoef,K):
    # X: list of X_1..; e(t)=sum ecoef[j] t^j ; returns series of E[T_V] up to eps^K
    V=[L()]+list(X)+[L()]*(K-len(X)); V=V[:K+1]
    def flow(sgn):
        # T-id = sum_k (sgn V d)^k th /k!
        cur=[v.sc(F(sgn)) for v in V]; tot=[v for v in cur]; f=1
        W=[v.sc(F(sgn)) for v in V]
        for k in range(2,K+1):
            cur=ser_mul(W,[c.der() for c in cur],K); f*=k
            tot=[t+c.sc(F(1,f)) for t,c in zip(tot,cur)]
        return tot
    P=flow(1); Mi=[c.sc(F(-1)) for c in flow(-1)]
    def ecomp(t):
        r=[L() for _ in range(K+1)]; pw=None
        for j in range(1,len(ecoef)):
            pw=t if pw is None else ser_mul(pw,t,K)
            if ecoef[j]!=0: r=[a+b.sc(ecoef[j]) for a,b in zip(r,pw)]
        return r
    A=ecomp(P); B=ecomp(Mi)
    return [a-b for a,b in zip(A,B)]
def formal(M,ecoef):
    X=[SIN]
    half=(SIN*SIN.der()) # 1/2 sin 2th
    while len(X)<M:
        m=len(X); E=Eser(X,ecoef,m+2)
        assert not (E[2]-half).d, 'order2'
        for j in range(3,m+2): assert not E[j].d, ('order',j)
        Phi=E[m+2]
        assert not (Phi.refl()+Phi).d
        Psi=Phi.prim0(); assert not (Psi.refl()-Psi).d
        Xn=Psi.divsin().sc(F(-1))
        assert not (Xn.refl()-Xn).d
        s0=sum(v[0] for v in Xn.d.values()); assert s0==0
        X.append(Xn)
    return X
if __name__=='__main__':
    # e for N=4: 2(tan(pi/4+t/4)-1) = Taylor ; tan(pi/4+x)= (1+tan x)/(1-tan x)
    # series of tan(pi/4+x)-1 = 2x+2x^2+8/3x^3+10/3x^4+64/15x^5+244/45x^6+...
    c=[F(0),F(2),F(2),F(8,3),F(10,3),F(64,15),F(244,45),F(2176,315),F(554,63)]
    e4=[F(2)*c[j]*F(1,4)**j for j in range(len(c))]
    print('e coefficients N=4:',[str(x) for x in e4[:5]])
    X=formal(6,e4)
    kap=e4[2]
    S2=SIN*SIN
    print('X2 == -(2 kappa/3) sin^2 :', not (X[1]-S2.sc(-F(2,3)*kap)).d)
    for i,x in enumerate(X): print('X',i+1,'degree',max(abs(k) for k in x.d))
    # the first 4 orders with other nonlinearities
    for ec in ([F(0),F(1),F(3,2)],[F(0),F(1),F(5),F(-7,3),F(11)]):
        X=formal(5,ec); print('ok for e=',[str(z) for z in ec], 'X2 ok:', not (X[1]-S2.sc(-F(2,3)*ec[2])).d)
