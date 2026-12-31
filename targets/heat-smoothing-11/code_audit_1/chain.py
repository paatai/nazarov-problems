# Curated by Paata Ivanisvili
# Drift chain on {0..M}, rates up q, down 1, pi_k = q^k. min over f in Spec[D,oo) of (E f^3 Nf + C E f^2 N f^2)/(D E f^4), p = 4.
# h_k = q^{k/4} f_k; the low modes are orthonormalised with multiprecision, the eigenvectors are exact.
import numpy as np, sys, time
from mpmath import mp, mpf, sqrt, sin, cos, pi, matrix
from scipy.optimize import minimize
def lowproj(q,M,D,dps=120):
    mp.dps=dps; q=mpf(q); V=[[q**(mpf(3*k)/4) for k in range(M+1)]]; lev=[mpf(0)]          # constants: sum f_k q^k = sum h_k q^{3k/4}
    for j in range(1,M+1):
        t=j*pi/(M+1); l=q+1-2*sqrt(q)*cos(t)
        if l<D: V.append([q**(mpf(k)/4)*(sin((k+1)*t)-sin(k*t)/sqrt(q)) for k in range(M+1)]); lev.append(l)
    Q=[]
    for v in V:
        for _ in range(2):
            for u in Q:
                s=mp.fdot(u,v); v=[a-s*b for a,b in zip(v,u)]
        n=sqrt(mp.fdot(v,v)); Q.append([a/n for a in v])
    return np.array([[float(a) for a in u] for u in Q]),M+1-len(V),[float(x) for x in lev]
def run(q,M,D,C,starts=6,seed=0):
    Q,L,lev=lowproj(q,M,D); P=lambda h:h-Q.T @ (Q @ h); k=np.arange(M+1.); a=q**.25; up=np.r_[np.ones(M),0]*q; dn=np.r_[0,np.ones(M)]
    def fg(x):
        h=P(x); S=(h**4).sum()
        # edge k,k+1: conductance q^{k+1}; f_k=h_k a^-k. E = sum c (f'^3-f^3)(f'-f) + C (f'^2-f^2)^2, with c a^{-4(k+1)} = 1
        g=h[1:]; b=h[:-1]*a; d3=g**3-b**3; d1=g-b; d2=g*g-b*b; E=(d3*d1+C*d2*d2).sum(); gr=np.zeros(M+1)
        gr[1:]+=3*g*g*d1+d3+4*C*d2*g; gr[:-1]+=-(3*b*b*d1+d3+4*C*d2*b)*a
        return E/(D*S),P(gr-E/S*4*h**3)/(D*S)
    best=np.inf; rng=np.random.default_rng(seed)
    for t in range(starts):
        x=np.exp(-((k-rng.uniform(0,M))/(rng.uniform(.1,.6)*M))**2)*(1+.3*rng.normal(size=M+1)*(t%2)) if t else np.ones(M+1)*np.sin(np.pi*(k+1)/(M+2))
        for _ in range(3):
            o=minimize(fg,x/np.abs(x).max(),jac=True,method='L-BFGS-B',options=dict(maxiter=4000,maxfun=8000,maxcor=30)); x=o.x
        best=min(best,o.fun)
    return best,L
if __name__=="__main__":
    t0=time.time(); g=lambda q:(q**.5-1)**2; kp=lambda q:q+1-q**.25-q**.75
    print("q=2, D=4 gamma, C=3/4; text: .982 .849 .733 (M=40,80,160); limit <= %.4f"%((kp(2)+.75*g(2))/(4*g(2))))
    for M in (40,80,160): print("  M=%d: %.3f (%d levels)"%((M,)+run(2.,M,4*g(2),.75)),flush=True)
    print("q=9, rates divided by q+1=10, d=.783 (D=7.83); text: .561 .483 .439 .416 (C=0), 1.046 .930 .856 .818 (C=3/4*... =2(p-1)(p-2)/p^2)")
    for M in (24,48,96,160): print("  M=%d: C=0: %.3f   C=3/4: %.3f"%(M,run(9.,M,7.83,0.)[0],run(9.,M,7.83,.75)[0]),flush=True)
    print("top band, q=9, D=4 sqrt q=12, C=lam/2=3/2; text: 1.312 1.299 1.088 .977 for 10 19 39 78 levels; limit <= %.4f"%((kp(9)+1.5*g(9))/12))
    for M in (24,48,98,198): print("  M=%d: %.3f (%d levels)"%((M,)+run(9.,M,12.,1.5)),flush=True)
    print("time %.0f s"%(time.time()-t0))
