# Curated by Paata Ivanisvili
"""Attempt to refute Theorem B_6 (floating point): maximize E Gamma(a,h/N^(1/6))/(V_2/N^(2/3)-1) over isotropic bodies of revolution K={(s,x): |x|<=phi(s)}
in R^6, phi even, concave, piecewise linear.  Polar angle on S^5: density ~sin^4 on [0,pi/2]; the mean over the great sphere orthogonal to u (angle beta)
is the mean over alpha in [0,pi/2], density ~cos^3, of g(arccos(sin(alpha) sin(beta)))."""
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(6); g1,w1=np.polynomial.legendre.leggauss(16)
def comp(a,b,n): e=np.linspace(a,b,n+1); h=np.diff(e)/2; return np.add.outer((e[:-1]+e[1:])/2,0*g1).ravel()+np.outer(h,g1).ravel(),np.outer(h,w1).ravel()
nm=lambda m:m/m.sum(); th,wt=comp(0,np.pi/2,24); mt=nm(np.sin(th)**4*wt); be,wb=comp(0,np.pi/2,10); mb=nm(np.sin(be)**4*wb); al,wa=comp(0,np.pi/2,20); ma=nm(np.cos(al)**3*wa)
def Gam(a,x):
    b=a**7; lo=np.full_like(b,.05); hi=np.full_like(b,20.)
    for _ in range(50): m=(lo+hi)/2; d=b*(m**5+m**7)<2; lo=np.where(d,m,lo); hi=np.where(d,hi,m)
    y=np.maximum((lo+hi)/2,x); return b*(1/y-y)+(1-y**-6.)/3
def chull(pts):
    H=[]
    for p in sorted(pts):
        while len(H)>1 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0: H.pop()
        H.append(p)
    H0=[p for p in H if p[0]>=0]; return np.array(([(0.,np.interp(0.,[p[0] for p in H],[p[1] for p in H]))] if H0[0][0]>0 else [])+H0)
def hull(q): m=len(q)//2; s=np.r_[0,1/(1+np.exp(-q[:m])),1]; f=np.r_[np.exp(q[m:2*m+1]),np.exp(min(q[-1],3))]; P=list(zip(s,f)); return chull(P+[(-a,b) for a,b in P])
def value(H,full=False):
    s,f=H[:,0],H[:,1]; a=b=0.
    for i in range(len(s)-1):
        m,hh=(s[i]+s[i+1])/2,(s[i+1]-s[i])/2
        if hh<=0: continue
        S=m+hh*g1; F=np.interp(S,[s[i],s[i+1]],[f[i],f[i+1]]); a+=(hh*w1*S**2*F**5).sum(); b+=(hh*w1*F**7).sum()/7
    S=s*np.sqrt(b/a); A=[];B=[]                      # isotropic; half spaces A s+B|x|<=1
    for i in range(len(S)-1):
        if S[i+1]-S[i]>1e-12: m=(f[i+1]-f[i])/(S[i+1]-S[i]); c=f[i]-m*S[i]; A.append(-m/c); B.append(1/c)
    A=np.array(A+[1/S[-1]]); B=np.array(B+[0.]); hf=1/np.sqrt(A*A+B*B)
    def rho(t): z=np.outer(np.cos(t),A)+np.outer(np.sin(t),B); return 1/z.max(1),z.argmax(1)
    r,ix=rho(th); k=(mt*r**5).sum()**-.2; r=r*k; N=(mt*r**6).sum(); V2=(mt*r**6/(hf[ix]*k)**2).sum()
    a=np.array([(ma*(rho(np.arccos(np.clip(np.sin(al)*np.sin(x),0,1)))[0]*k)**5).sum() for x in be]); n=(mb*a).sum(); h=(np.outer(np.cos(be),S)+np.outer(np.sin(be),f)).max(1)*k
    EG=(mb*Gam(a/n,h/N**(1/6))).sum(); D=V2/N**(2/3)-1; good=abs(n-1)<2e-3 and D>1e-6; return (D,EG,n,(mt*r**8).sum()/N,N) if full else (EG/D if good else -1e3)     # mean a must be 1
if __name__=='__main__':
    fm='V2/N^(2/3)-1=%.5f E Gamma=%.5f mean a (must be 1)=%.6f lambda=%.4f N=%.4f'
    for name,H in [('double cone',[(0,1),(1,0)]),('cylinder',[(0,1),(1,1)]),('ball',[(np.sin(t),np.cos(t)) for t in np.linspace(0,np.pi/2,60)])]: print(name,fm%value(np.array(H,float),True))
    best=[]
    for m in (1,2,4,6):
        for _ in range(10): q=np.r_[rng.normal(size=m)*1.5,rng.normal(size=m+1)*.6,rng.normal()-1]; o=minimize(lambda q:-value(hull(q)),q,method='Nelder-Mead',options=dict(maxiter=300,maxfev=400)); best.append((-o.fun,m,o.x))
    c=np.cos(np.linspace(0,np.pi/2,240))              # near the ball: rho=1+eps*zonal harmonic of degree 4 or 6 (Gegenbauer polynomials C_k^2 divided by the value at 1), and dents
    from scipy.special import eval_gegenbauer as G
    for name,f in [('degree 4',G(4,2,c)/G(4,2,1.)),('degree 6',G(6,2,c)/G(6,2,1.)),('dent',-np.exp(12*(c*c-1)))]:
        for eps in (.03,.1,-.03,-.1):
            r=1+eps*f; R=value(chull([(float(a),float(b)) for a,b in zip(np.r_[r*c,-r*c],np.r_[r*np.sqrt(1-c*c)]*1 if False else np.r_[r*np.sqrt(1-c*c),r*np.sqrt(1-c*c)])]),True); print('%-9s eps %+.2f: E Gamma/(V2/N^(2/3)-1)=%.4f '%(name,eps,R[1]/R[0]),fm%R)
    best.sort(key=lambda t:-t[0])
    for v,m,q in best[:5]: H=hull(q); print('ratio=%.4f'%v,fm%value(H,True),'profile',np.round(H,3).tolist())
    print('runs',len(best),' largest E Gamma/(V2/N^(2/3)-1) found: %.4f (the theorem says < 1)'%best[0][0])
