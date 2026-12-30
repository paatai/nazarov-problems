# Curated by Paata Ivanisvili
# Numerical verification of the key steps (independent of the proof):
#  (A) projective change of variables on the simplex for complex zeta_j (n=3, Gauss-Legendre on the simplex)
#  (B) Theorem 5: random z_j, |z_j|>=1: sup |S_0|^2/sum|S_k|^2 <= kappa
#  (C) Theorem 1: random complex/real spectra: sup |p(0)|^2/int_a^b |p|^2 <= kappa_n(a,b)
#  (D) the dual polynomial Gamma~ of Theorem 5 built from the proof: coefficients, degree, Gamma~(z_j)=1, norm
import numpy as np, mpmath as mp
from numpy.polynomial.legendre import leggauss, legval
from math import comb
rng=np.random.default_rng(7)
print("Curated by Paata Ivanisvili")
# (A)
def simplex3(m):
    x,w=leggauss(m); x=(x+1)/2; w=w/2
    pts=[];ws=[]
    for i in range(m):
        for j in range(m):
            u=x[i]; v=x[j]*(1-u); pts.append((u,v,1-u-v)); ws.append(w[i]*w[j]*(1-u)*2)
    return np.array(pts),np.array(ws)
P,Wt=simplex3(40); err=0
for _ in range(50):
    z=rng.uniform(0.3,3,3)+1j*rng.uniform(-3,3,3)
    f=lambda s: np.exp(-0.7*s)*(1+s**2)
    m=1/(P @ (1/z)); lhs=np.sum(Wt*m**3*f(m)); rhs=np.prod(z)*np.sum(Wt*f(P @ z)); err=max(err,abs(lhs-rhs)/(1+abs(rhs)))
print("(A) max relative error of the simplex identity:",err)
# (C)
def kap(n,a,b):
    y=(b+a)/(b-a); return sum((2*k+1)*float(mp.legendre(k,y))**2 for k in range(n))/(b-a)
mp.mp.dps=40
worst=0
for t in range(400):
    n=int(rng.integers(2,6)); a=float(rng.choice([0,0.1,0.5,2])); b=a+1
    sc=float(rng.choice([1,4,15,60])); lam=[mp.mpc(rng.uniform(-1,1)*sc, -(rng.random()<0.4)*rng.random()*2) for _ in range(n)]
    mu=[1j*l for l in lam]
    G=mp.matrix(n,n)
    for i in range(n):
        for j in range(n):
            s=mu[i]+mp.conj(mu[j]); G[i,j]=(mp.exp(s*b)-mp.exp(s*a))/s if abs(s)>1e-30 else mp.mpf(b-a)
    one=mp.matrix([1]*n); sol=mp.lu_solve(G,one); K=mp.re(sum(sol[i] for i in range(n)))
    worst=max(worst,float(K)/kap(n,a,b))
print("(C) max of K_Lambda(a,b)/kappa_n(a,b) over 400 random spectra (must be <=1):",worst)
# (B),(D)
def kapd(n,m,N):
    V=mp.matrix(N,n)
    for i in range(N):
        for j in range(n): V[i,j]=mp.binomial(m+1+i,j)
    G=V.T*V; e=mp.matrix([1]+[0]*(n-1)); s=mp.lu_solve(G,e); return s[0], V*s
wB=0; eD=0; wD=0
for t in range(200):
    n=int(rng.integers(2,5)); m=int(rng.integers(0,5)); N=n+int(rng.integers(0,7))
    r=[1+(rng.random()<0.4)*rng.random()*0.5 for _ in range(n)]
    z=[mp.mpc(r[j])*mp.expj(rng.uniform(-1,1)*float(rng.choice([0.2,1,3.1]))) for j in range(n)]
    k0,gam=kapd(n,m,N)
    V=mp.matrix(N,n)
    for i in range(N):
        for j in range(n): V[i,j]=z[j]**(m+1+i)
    G=V.transpose_conj()*V; s=mp.lu_solve(G,mp.matrix([1]*n)); K=mp.re(sum(s[i] for i in range(n))); wB=max(wB,float(K/k0))
    # (D): 1-Gamma=(1-x)^n V0; Gamma~ = 1-prod(1-w_j z) sum v_k hbar_k(w) z^k
    co=[mp.mpf(0)]*(m+N+1); co[0]=mp.mpf(1)
    for i in range(N): co[m+1+i]-=gam[i]
    for _ in range(n):       # divide by (1-x)
        c=mp.mpf(0); new=[]
        for q in co[:-1]: c+=q; new.append(c)
        co=new+[]; 
    v=co; w=[1/zz for zz in z]
    h=[mp.mpf(1)]+[mp.mpf(0)]*len(v)
    for ww in w:
        for k in range(1,len(h)): h[k]+=ww*h[k-1]
    L=[v[k]*h[k]/mp.binomial(n-1+k,k) for k in range(len(v))]
    for ww in w: L=[ (L[k] if k<len(L) else 0)-(ww*L[k-1] if k>0 else 0) for k in range(len(L)+1)]
    g=[-c for c in L]; g[0]+=1
    assert len(g)==m+N+1
    eD=max(eD,max(abs(g[k]) for k in range(m+1)), max(abs(sum(g[k]*zz**k for k in range(len(g)))-1) for zz in z))
    wD=max(wD,float(sum(abs(c)**2 for c in g)/k0))
print("(B) max K_z/kappa (must be <=1):",wB); print("(D) defect of Gamma~ (low coefficients, Gamma~(z_j)-1):",mp.nstr(eD,3)," max ||Gamma~||^2/kappa:",wD)
