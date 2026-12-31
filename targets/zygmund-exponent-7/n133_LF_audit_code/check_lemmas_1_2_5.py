# Curated by Paata Ivanisvili
# N133, audit of n133_blind_local_3.md: small tests of the algebra in Lemma 1, Lemma 2 and Lemma 5 (no proof depends on them).
import numpy as np
from math import comb, log, exp, pi
rng=np.random.default_rng(7); e=lambda t:np.exp(2j*pi*t)
def lemma1(lams,mult,tau,B):
    q=sum(mult); N=4*q; rows=[]
    for l,m in zip(lams,mult):
        z=e(l*tau)
        for k in range(m): rows.append([comb(i,k)*z**(i-k) if i>=k else 0 for i in range(N)])   # k-th derivative/k!
    A=np.array(rows,complex); u,s,vh=np.linalg.svd(A); rk=(s>1e-9*s[0]).sum(); R=vh[rk:]           # rows: orthonormal basis of the (conjugated) kernel
    R=R.conj(); assert np.abs(A@R.T).max()<1e-7
    F=np.zeros(2*N-1,complex)                                                             # F^(k), k=-(N-1)..N-1
    for r in R: F+=np.convolve(r,np.conj(r[::-1]))
    F/=N; Fh=lambda k:F[k+N-1] if abs(k)<N else 0
    th=np.linspace(0,1,2001); val=sum(F[k+N-1]*e(k*th) for k in range(-N+1,N)).real
    B=sorted(B); M=np.array([[Fh(j-i) for i in B] for j in B]); h=np.linalg.solve(M,np.array([1.0 if j==0 else 0 for j in B],complex))
    a={}
    for j in range(min(B)-N,max(B)+N+1): a[j]=sum(h[t]*Fh(j-i) for t,i in enumerate(B))
    err=0
    for l,m in zip(lams,mult):
        for k in range(m):
            for y in (0.0,0.37): err=max(err,abs(sum(a[j]*(y+j*tau)**k*e(l*(y+j*tau)) for j in a))/(1+abs(max(a)*tau))**k)
    zeros=max([abs(a[j]) for j in B if j!=0]+[0]+[abs(a[j]) for j in a if min(abs(j-i) for i in B)>=N]); s2=sum(abs(v)**2 for v in a.values())
    return val.min(),val.max(),F[N-1].real,err,abs(a[0]-1),zeros,s2,s2-1,1/np.linalg.eigvalsh(M)[0]
w=[9,-9,9,0,0,0]; m0=0; mb=-9
for _ in range(300):
    c=rng.integers(1,4); lams=rng.uniform(-3,3,c); mult=rng.integers(1,3,c)
    if rng.random()<0.3 and c>1: lams[1]=lams[0]+rng.choice([1e-3,2.0])
    tau=rng.choice([0.05,0.3,0.5,1.0]); B=[0] if rng.random()<0.4 else [0]+list(rng.choice(np.r_[-9:0,1:10],rng.integers(1,6),replace=False))
    r=lemma1(lams,mult,tau,B); w=[min(w[0],r[0]),max(w[1],r[1]),min(w[2],r[2]),max(w[3],r[3]),max(w[4],r[4]),max(w[5],r[5])]
    if B==[0]: m0=max(m0,r[7])
    else: mb=max(mb,log(r[6])/len(B))
print("Lemma 1: min F %.1e, max F %.6f, min F^(0) %.3f (>=0.75), annihilation error %.1e, |a_0-1| %.1e, zeros %.1e"%tuple(w)); print("   B={0}: max sum_{j!=0}|a_j|^2 = %.3f (<=4/9);  other B: max log(sum|a_j|^2)/b = %.2f (<=20)"%(m0,mb))
# (1.1): kernel sum_{Y/2<=j<=Y} 1/j <= 3 for Y>=1
print("(1.1): max of sum_{Y/2<=j<=Y}1/j = %.3f (<=3)"%max(sum(1/j for j in range(int(np.ceil(Y/2)),int(np.floor(Y))+1)) for Y in np.linspace(1,60,20000)))
# Lemma 5: divided differences of z^-m (60 digits), bound (3.1), 1-f vanishes on Lambda_i
import mpmath as mp
mp.mp.dps=80; bad=0; mx=0
for _ in range(300):
    n=int(rng.integers(1,6)); m=int(rng.integers(max(1,10*n),10*n+8)); lam=[mp.mpf(float(v)) for v in rng.uniform(1,2,n)*rng.choice([-1,1],n)]
    if n>1 and rng.random()<0.4: lam[1]=lam[0]*(1+mp.mpf(10)**-12)
    T=[l**(-m) for l in lam]; coef=[]
    for l in range(n):
        coef.append(T[0]); T=[(T[r+1]-T[r])/(lam[l+1+r]-lam[r]) for r in range(n-l-1)]
    for l in range(n):
        if abs(coef[l])>comb(m+l-1,l)*(1+mp.mpf(10)**-20): bad+=1
    P=[mp.mpf(0)]*n; W=[mp.mpf(1)]
    for l in range(n):
        for k,c in enumerate(W): P[k]+=coef[l]*c
        W=[ (W[k-1] if k>0 else 0)-(lam[l]*W[k] if k<len(W) else 0) for k in range(len(W)+1)]
    Z=mp.mpf(float(rng.uniform(0.02,1))); lhs=Z**m*sum(abs(c)*Z**k for k,c in enumerate(P)); mx=max(mx,float(lhs/(mp.mpf(6)**n*(2*Z)**m)))
    if max(abs(1-l**m*sum(c*l**k for k,c in enumerate(P))) for l in lam)>mp.mpf(10)**-25: bad+=1
print("Lemma 5: divided differences and vanishing: violations",bad,"; max |f|(Z)/(6^n(2Z)^m) = %.2e (<=1)"%mx)
# sum e^{-3m_i} <= 0.65 e^{-m_0}, with m_i=max(m_0,2^{i/2}m_0/2)
print("sum e^{-3m_i}/e^{-m_0}: max %.3f (<=0.65)"%max(sum(exp(-3*max(m0_,2**(i/2)*m0_/2)) for i in range(60))/exp(-m0_) for m0_ in range(1,40)))
