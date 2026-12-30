# Curated by Paata Ivanisvili
# f = x_1...x_m: the limit of e^{M_f(sigma)+m sigma} for sigma -> infinity is at least sup_u Phi(u)^{1/2}, where
# Phi(u) = sum_T k_T^2/||u||_2^{2 alpha}, k_T = coefficient of y^T in (sum_S u^(S) y^S)^alpha modulo y_i^2=0.  u=1 gives 1.
# Part 1: the function u = 1 on {|x_1+...+x_5|>=3}, 0 elsewhere (formula of audit 2).  Part 2: numerical maximization over all u>=0.
import numpy as np
from scipy.linalg import hadamard
from scipy.optimize import minimize
def setup(m):
    M=2**m; P=[(A,T^A,T) for T in range(M) for A in range(M) if A&T==A]; return M,hadamard(M).astype(float),np.array(P)
def Phi(u,al,S,grad=False):
    M,W,P=S; h=W @ u/M; a=h[0]; G=h/a; G[0]=0; A,B,T=P.T
    mul=lambda f,g: np.bincount(T,f[A]*g[B],M)
    def power(b):
        r=np.zeros(M); r[0]=1; s=r.copy(); c=1.
        for k in range(1,int(np.log2(M))+1): c*=(b-k+1)/k; s=mul(s,G); r=r+c*s
        return r
    k=power(al); n2=(u*u).mean(); F=(k*k).sum(); val=a**(2*al)*F/n2**al
    if not grad: return val
    k1=power(al-1); dG=2*al*np.bincount(A,k[T]*k1[B],M)      # derivative of F in G_A
    dh=dG/a; dh[0]=-(dG[1:]*G[1:]).sum()/a
    g=val*(2*al/a*np.r_[1,np.zeros(M-1)]+dh/F); return val,W @ g/M-val*al*2*u/M/n2
S5=setup(5); sg=np.array([5-2*bin(i).count("1") for i in range(32)]); u=(abs(sg)>=3).astype(float)
for p in (4,5,5.9,6,8,10,20,100):
    al=1-2/p; q=(3/8)**al*(4+20*al+5*(1-al)**4)/9; print("m=5, p=%g: Phi=%.6f, formula %.6f"%(p,Phi(u,al,S5),q))
rng=np.random.default_rng(2)
def best(m,p,starts=60):
    S=setup(m); al=1-2/p; M=S[0]; b=(0,None)
    fun=lambda w: (lambda r:(-np.log(r[0]),-r[1]*2*w/r[0]))(Phi(w*w+1e-12,al,S,True))
    for _ in range(starts):
        w=rng.random(M)*(rng.random(M)<rng.uniform(.1,1))+1e-3; r=minimize(fun,w,jac=True,method="L-BFGS-B",options=dict(maxiter=600))
        if np.exp(-r.fun)>b[0]: b=(np.exp(-r.fun),r.x**2/(r.x**2).max())
    return b
for m in (3,4,5,6):
    out=[]
    for p in (2.2,2.5,3,3.5,4,4.5,5,6,8,20): v,x=best(m,p,60 if m<6 else 25); out.append("p=%g: %.4f"%(p,v))
    print("m=%d, sup of Phi (numerical): "%m,"; ".join(out),flush=True)
# Part 3: finite sigma for u = 1 on {|x_1+...+x_5|>=3}: log||P(f(Pu)^a)||_2 - a log||u||_2 + 5 sigma; limit (1/2) log Phi
W=S5[1]; deg=np.array([bin(i).count("1") for i in range(32)]); f=W[31]; P=lambda g,s: W @ (np.exp(-s*deg)*(W @ g))/32
for p in (6,8,10):
    al=1-2/p; print("p=%g:"%p,", ".join("sigma=%g: %.5f"%(s,.5*np.log((P(f*P(u,s)**al,s)**2).mean())-al/2*np.log((u*u).mean())+5*s) for s in (2,3,4,5,6)),"; limit %.5f"%(.5*np.log(Phi(u,al,S5))))
