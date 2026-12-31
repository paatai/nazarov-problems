# Curated by Paata Ivanisvili
# Systems (7.3), (7.4) of Paper III for X = unit disc, y_0 = 0, y_1 = r (coordinates zeta, zeta-r): largest quotients of both sides.
import numpy as np
from math import comb, pi
def ser_mul(a,b,L): return np.convolve(a,b)[:L]
def ser_inv(a,L):
    r=np.zeros(L,complex); r[0]=1/a[0]
    for n in range(1,L): r[n]=-sum(a[k]*r[n-k] for k in range(1,n+1) if k<len(a))/a[0]
    return r
def quotients(N,f0,f1,r):
    # f0: coefficients of zeta*f at 0 (f = 1/zeta+...), f1: Taylor coefficients of f at r
    L=3*N+4; D=2*N
    # coefficient tables: regular coefficients (order 1..N) of candidate functions w^d and (w-t)^-d at both points, and principal parts
    cols=[]
    t=f1[0]; g=np.array(f1[1:L+1],complex)             # f-t = xi*g(xi) at r
    z0=np.array(f0[:L+1],complex)                       # f = zeta^-1*z0 at 0
    def entry(kind,d):
        # returns principal parts pp (2,N) and regular coefficients rg (2,N)
        pp=np.zeros((2,N),complex); rg=np.zeros((2,N),complex)
        if kind==0:
            p=np.array([1]+[0]*L,complex)
            for _ in range(d): p=ser_mul(p,z0,L+1)
            for l in range(1,N+1):
                if d-l>=0: pp[0,l-1]=p[d-l]
                rg[0,l-1]=p[d+l]
            q=np.array([1]+[0]*L,complex); F=np.array(f1[:L+1],complex)
            for _ in range(d): q=ser_mul(q,F,L+1)
            rg[1]=q[1:N+1]
        else:
            h=ser_inv(g,L); p=np.array([1]+[0]*(L-1),complex)
            for _ in range(d): p=ser_mul(p,h,L)
            for l in range(1,N+1):
                if d-l>=0: pp[1,l-1]=p[d-l]
                rg[1,l-1]=p[d+l]
            w=z0.copy(); w[1]-=t; h0=ser_inv(w,L+1); q=np.array([1]+[0]*L,complex)
            for _ in range(d): q=ser_mul(q,h0,L+1)
            for l in range(1,N+1): rg[0,l-1]=q[l-d] if l>=d else 0
        return pp.ravel(),rg.ravel()
    PP=[];RG=[]
    for k in (0,1):
        for d in range(1,N+1):
            a,b=entry(k,d); PP.append(a); RG.append(b)
    PP=np.array(PP).T; RG=np.array(RG).T; C=RG @ np.linalg.inv(PP)   # regular coefficients of r_alpha(T) as a function of alpha
    l=np.array([m for k in (0,1) for m in range(1,N+1)],float)
    # S_alpha = principal part itself: its regular coefficients at the other point
    Sg=np.zeros((D,D),complex)
    for m in range(1,N+1):
        for n in range(1,N+1):
            Sg[N+n-1,m-1]=(-1)**n*comb(m+n-1,n)*r**(-m-n)              # zeta^-m at r
            Sg[n-1,N+m-1]=(-1)**m*comb(m+n-1,n)*r**(-m-n)              # (zeta-r)^-m at 0
    B=pi*l[:,None]*(C-Sg)                                               # B(alpha,beta)=beta^T B alpha
    # Gram matrix <K_a,K_b> = pi (b,K_a); K_{0m}=zeta^m; K_{1m}: pi*l*[g]_{1l}=<g,K_{1l}>
    J=np.arange(1,6000); E=np.zeros((D,len(J)))                          # Taylor coefficients of K at 0
    for m in range(1,N+1): E[m-1,m-1]=1
    for m in range(1,N+1): E[N+m-1]=np.array([m*comb(int(j),m)/j*r**(j-m) if j>=m else 0 for j in J[:400]]+[0]*(len(J)-400))
    G=pi*(E*J) @ E.T
    e1=np.array([r**j/(pi*j) for j in J]); G2=np.zeros((D+1,D+1)); G2[:D,:D]=G; G2[:D,D]=pi*(E*J) @ e1; G2[D,:D]=G2[:D,D]; G2[D,D]=pi*np.sum(J*e1*e1)
    R=np.linalg.cholesky(G); M=np.linalg.solve(R,B) @ np.linalg.inv(R).T   # symmetric; norm = max quotient in (7.3)
    s1=np.linalg.svd(M,compute_uv=False)[0]
    v=np.concatenate([B[:,0],[t-1/r]]); q2=(v.conj() @ np.linalg.solve(G2,v)).real/pi   # ||K_0||^2 = pi
    return s1,np.sqrt(q2),abs(B-B.T).max()
if __name__=='__main__':
    r=0.5
    def fam(b1,b2=0):
        f0=[1,0,b1,b2]+[0]*60
        f1=[1/r+b1*r+b2*r*r,-1/r**2+b1+2*b2*r,1/r**3+b2]+[(-1)**n*r**(-n-1) for n in range(3,60)]
        return f0,f1
    for name,(b1,b2) in {'1/z+z':(1,0),'1/z-0.6z':(-.6,0),'1/z+z^2/2':(0,.5),'1/z+1.05z':(1.05,0),'1/z+0.6z^2':(0,.6)}.items():
        f0,f1=fam(b1,b2); print(name,[tuple(round(float(x),4) for x in quotients(N,f0,f1,r)) for N in (1,2,3,4)])
