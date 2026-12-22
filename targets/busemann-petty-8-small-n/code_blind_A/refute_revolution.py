# Curated by Paata Ivanisvili
"""Attempt to refute Theorem B (floating point): minimize L/J over isotropic bodies of revolution K={(s,x): |x|<=phi(s)} in R^4, phi even, concave, piecewise linear.
On S^3 the polar angle theta from the axis has the density (2/pi) sin^2; the mean over the great sphere orthogonal to u (angle beta) is the mean over c in [-1,1] of g(arccos(c sin beta))."""
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(3); g1,w1=np.polynomial.legendre.leggauss(16)
def comp(a,b,n): e=np.linspace(a,b,n+1); h=np.diff(e)/2; return ((e[:-1]+e[1:])/2+np.outer(g1,h).T.T).T.ravel() if False else (np.add.outer((e[:-1]+e[1:])/2,0*g1)+np.outer(h,g1)).ravel(),np.outer(h,w1).ravel()
th,wt=comp(0,np.pi/2,24); mt=4/np.pi*np.sin(th)**2*wt; be,wb=comp(0,np.pi/2,10); mb=4/np.pi*np.sin(be)**2*wb; cc,wc=comp(0,1,24)
def hullpoly(q):
    # points (s_i,phi_i), s in [0,1]; concave hull including the reflection
    s=np.r_[0,1/(1+np.exp(-q[:len(q)//2])),1]; f=np.r_[np.exp(q[len(q)//2:-1]),np.exp(q[-1])*0+np.exp(np.minimum(q[-1],3))]
    s=s[:len(f)]; s[-1]=1; P=sorted(zip(s,f)); P=[(-a,b) for a,b in P[::-1]]+P; H=[]
    for p in sorted(P):
        while len(H)>1 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0: H.pop()
        H.append(p)
    H=[p for p in H if p[0]>=0]; 
    if H[0][0]>0: H=[(0.0,H[0][1])]+H
    return np.array(H)
def LJ(H,full=False):
    s,f=H[:,0],H[:,1]
    # half spaces: a_i s + b_i |x| <= 1 on every edge, and s<=1 (flat end)
    def moments(sc):
        S=s*sc; A=[];Bn=[]
        for i in range(len(S)-1):
            if S[i+1]-S[i]<1e-12: continue
            m=(f[i+1]-f[i])/(S[i+1]-S[i]); c=f[i]-m*S[i]; A.append(-m/c);Bn.append(1/c)
        A.append(1/S[-1]);Bn.append(0.0); A=np.array(A);Bn=np.array(Bn); return A,Bn,1/np.sqrt(A*A+Bn*Bn)
    def rho(t,A,Bn): z=np.outer(np.cos(t),A)+np.outer(np.sin(t),Bn); return 1/z.max(1),z.argmax(1)
    # scale s for isotropy: second moments by integration of rho^6
    # isotropic scale from exact one-dimensional integrals (piecewise polynomials): int s^2 ~ int s^2 phi^3/3, int x1^2 ~ int phi^5/15
    a=b=0.0
    for i in range(len(s)-1):
        m,hh=(s[i]+s[i+1])/2,(s[i+1]-s[i])/2
        if hh<=0: continue
        S=m+hh*g1; F=np.interp(S,[s[i],s[i+1]],[f[i],f[i+1]]); a+=(hh*w1*S**2*F**3).sum(); b+=(hh*w1*F**5).sum()/5
    A,Bn,h=moments(np.sqrt(b/a)); r,ix=rho(th,A,Bn); k=(mt*r**3).sum()**(-1/3); r=r*k; V=(mt*r**4/(h[ix]*k)).sum(); E4=(mt*r**4).sum(); L=np.log(V)-.75*np.log(E4)
    Z=np.array([(wc*(rho(np.arccos(np.clip(cc*np.sin(x),0,1)),A,Bn)[0]*k)**3).sum() for x in be]); n=(mb*Z).sum(); Z=Z/n
    J=np.log((mb*Z**5).sum())-1.25*np.log((mb*Z**4).sum()); good=abs(n-1)<2e-3; return (L,J,n,(mt*r**6).sum()/E4/2) if full else (L/J if J>1e-7 and good else 1e3)   # mean Z must be 1: test of the quadrature
if __name__=='__main__':
    for nm,H in [('double cone',[(0,1),(1,0)]),('cylinder',[(0,1),(1,1)]),('ball',[(np.sin(t),np.cos(t)) for t in np.linspace(0,np.pi/2,60)])]: print(nm,'L=%.5f J=%.6f mean Z (must be 1)=%.6f R=%.4f'%LJ(np.array(H,float),True))
    best=[]
    for m in (2,3,5):
        for _ in range(14):
            q=np.r_[rng.normal(size=m)*1.5,rng.normal(size=m+1)*.6,rng.normal()-1]; fun=lambda q:LJ(hullpoly(q)); o=minimize(fun,q,method='Nelder-Mead',options=dict(maxiter=300,maxfev=400)); best.append((o.fun,m,o.x))
    best.sort(key=lambda t:t[0])
    for v,m,q in best[:6]: H=hullpoly(q); print('L/J=%.3f'%v,'L=%.5f J=%.6f meanZ=%.4f R=%.4f'%LJ(H,True),'profile',np.round(H,3).tolist())
    print('number of runs',len(best),' smallest L/J found: %.3f'%best[0][0],' (second order at the ball, degree 4: 11.67; degree 6: %.2f)'%((24-1.5)/(22.5/49)))
