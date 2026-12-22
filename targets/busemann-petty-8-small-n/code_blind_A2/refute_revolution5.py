# Curated by Paata Ivanisvili
"""Attempt to refute Theorem B_5 (floating point): maximize E Gamma(a,h/N^(1/5))/(V/v-1) over isotropic bodies of revolution
K={(s,x): |x|<=phi(s)} in R^5, phi even, concave, piecewise linear.  Polar angle on S^4: density (3/2)sin^3 on [0,pi/2]; the mean over the great sphere
orthogonal to u (angle beta) is the mean over alpha in [0,pi/2], density (4/pi)cos^2, of g(arccos(sin(alpha) sin(beta)))."""
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(5); g1,w1=np.polynomial.legendre.leggauss(16)
def comp(a,b,n): e=np.linspace(a,b,n+1); h=np.diff(e)/2; return np.add.outer((e[:-1]+e[1:])/2,0*g1).ravel()+np.outer(h,g1).ravel(),np.outer(h,w1).ravel()
th,wt=comp(0,np.pi/2,24); mt=1.5*np.sin(th)**3*wt; be,wb=comp(0,np.pi/2,10); mb=1.5*np.sin(be)**3*wb; al,wa=comp(0,np.pi/2,20); ma=4/np.pi*np.cos(al)**2*wa
def Gam(a,x): y=np.maximum(x,1/a); return a**6*(1-y)+(1-y**-5.)/5
def hull(q):
    m=len(q)//2; s=np.r_[0,1/(1+np.exp(-q[:m])),1]; f=np.r_[np.exp(q[m:2*m+1]),np.exp(min(q[-1],3))]; P=sorted(zip(s,f)); P=[(-a,b) for a,b in P[::-1]]+P; H=[]
    for p in sorted(P):
        while len(H)>1 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0: H.pop()
        H.append(p)
    H=[p for p in H if p[0]>=0]; return np.array(([(0.,H[0][1])] if H[0][0]>0 else [])+H)
def value(H,full=False):
    s,f=H[:,0],H[:,1]; a=b=0.
    for i in range(len(s)-1):
        m,hh=(s[i]+s[i+1])/2,(s[i+1]-s[i])/2
        if hh<=0: continue
        S=m+hh*g1; F=np.interp(S,[s[i],s[i+1]],[f[i],f[i+1]]); a+=(hh*w1*S**2*F**4).sum(); b+=(hh*w1*F**6).sum()/6
    S=s*np.sqrt(b/a); A=[];B=[]                      # isotropic; half spaces A s+B|x|<=1
    for i in range(len(S)-1):
        if S[i+1]-S[i]>1e-12: m=(f[i+1]-f[i])/(S[i+1]-S[i]); c=f[i]-m*S[i]; A.append(-m/c); B.append(1/c)
    A=np.array(A+[1/S[-1]]); B=np.array(B+[0.]); hf=1/np.sqrt(A*A+B*B)
    def rho(t): z=np.outer(np.cos(t),A)+np.outer(np.sin(t),B); return 1/z.max(1),z.argmax(1)
    r,ix=rho(th); k=(mt*r**4).sum()**-.25; r=r*k; V=(mt*r**5/(hf[ix]*k)).sum(); N=(mt*r**5).sum(); v=N**.8
    a=np.array([(ma*(rho(np.arccos(np.clip(np.sin(al)*np.sin(x),0,1)))[0]*k)**4).sum() for x in be]); n=(mb*a).sum(); h=(np.outer(np.cos(be),S)+np.outer(np.sin(be),f)).max(1)*k
    EG=(mb*Gam(a/n,h/N**.2)).sum(); D=V/v-1; good=abs(n-1)<2e-3 and D>1e-6; return (D,EG,n,(mt*r**7).sum()/N,N) if full else (EG/D if good else -1e3)     # mean a must be 1
if __name__=='__main__':
    fm='V/v-1=%.5f E Gamma=%.5f mean a (must be 1)=%.6f lambda=%.4f N=%.4f'
    for nm,H in [('double cone',[(0,1),(1,0)]),('cylinder',[(0,1),(1,1)]),('ball',[(np.sin(t),np.cos(t)) for t in np.linspace(0,np.pi/2,60)])]: print(nm,fm%value(np.array(H,float),True))
    best=[]
    for m in (1,2,4,6):
        for _ in range(10):
            q=np.r_[rng.normal(size=m)*1.5,rng.normal(size=m+1)*.6,rng.normal()-1]; o=minimize(lambda q:-value(hull(q)),q,method='Nelder-Mead',options=dict(maxiter=300,maxfev=400)); best.append((-o.fun,m,o.x))
    for eps in (.02,.05,.1,.15):                    # near the ball: rho=1+eps*(even zonal harmonic of degree 4 or 6), both signs
        for deg,P in ((4,lambda c:(21*c**4-14*c**2+1)/8),(6,lambda c:(429*c**6-495*c**4+135*c**2-5)/64)):
            for sg in (1,-1):
                c=np.cos(np.linspace(0,np.pi/2,240)); r=1+sg*eps*P(c); q=np.c_[r*c,r*np.sqrt(1-c*c)]; q=q[np.argsort(q[:,0])]; q[:,0]/=q[-1,0]; pts=[(-a,b) for a,b in q[::-1]]+[tuple(p) for p in q]; H=[]
                for p in sorted(pts):
                    while len(H)>1 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0: H.pop()
                    H.append(p)
                H=np.array([p for p in H if p[0]>=0]); H=H if H[0,0]==0 else np.vstack([[0,H[0,1]],H]); R=value(H,True); print('degree %d eps %+.2f: E Gamma/(V/v-1)=%.4f '%(deg,sg*eps,R[1]/R[0]),fm%R)
    best.sort(key=lambda t:-t[0])
    for v,m,q in best[:5]: H=hull(q); print('ratio=%.4f'%v,fm%value(H,True),'profile',np.round(H,3).tolist())
    print('runs',len(best),' largest E Gamma/(V/v-1) found: %.4f (the theorem says < 1)'%best[0][0])
