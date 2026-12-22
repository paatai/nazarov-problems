# Curated by Paata Ivanisvili
# Tests of Lemma 5.1, Lemma 5.2/Proposition 5.3 with own code: random symmetric convex polygons of perimeter 2 pi, and constrained minimisation/maximisation
import numpy as np, math, sys
from own_scan import tab, mu, M0, mD, PI
from scipy.optimize import minimize
def iota(d): return (d**-2+mD(d)**-2)**-.5
dg=np.linspace(.3,M0,4001); ig=np.array([iota(d) for d in dg]); Mh=lambda h: M0 if ig[-1]<=h else float(np.interp(h,ig,dg))
Lam=lambda p,q: 1/p if abs(p-q)<1e-10*p else math.log(q/p)/(q-p)
def hull(P):
    P=sorted(map(tuple,P)); 
    def half(P):
        H=[]
        for p in P:
            while len(H)>1 and (H[-1][0]-H[-2][0])*(p[1]-H[-1][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-1][0])<=1e-14: H.pop()
            H.append(p)
        return H
    a,b=half(P),half(P[::-1]); return np.array(a[:-1]+b[:-1])
def Avalue(V):
    """V: vertices of the upper half curve from E1=(r0,0) to -E1; closed formula (5.3),(5.2)"""
    r0=V[0][0]; A=r0*math.log(V[1][1]/(2*r0))+r0*math.log(V[-2][1]/(2*r0))
    for p,q in zip(V[1:-2],V[2:-1]): A+=(p[0]*q[1]-p[1]*q[0])*Lam(p[1],q[1])
    return A
def Aquad(V,n=200000):
    """direct quadrature of int (rho-rho0) dr/sin r, to test (5.3)"""
    r=(np.arange(n)+.5)*PI/n; an=np.array([math.atan2(p[1],p[0]) for p in V]); an[-1]=PI; k=np.clip(np.searchsorted(an,r)-1,0,len(V)-2); V=np.array(V); p,q=V[k],V[k+1]; d=q-p; rho=(p[:,0]*d[:,1]-p[:,1]*d[:,0])/(np.cos(r)*d[:,1]-np.sin(r)*d[:,0]); return ((rho-V[0][0])/np.sin(r)).sum()*PI/n
logD=lambda m,a: math.log(m*np.trapezoid(np.exp(m*np.cos(TT))*np.cos(TT),TT)+2*np.trapezoid(np.sinh(m*a*UU/np.sqrt(1+(a*UU)**2)),UU)*a); TT=np.linspace(-PI/2,PI/2,4001); UU=np.linspace(0,1,2001)
def upperhalf(H,th):
    """boundary of the symmetric polygon H seen from the direction th: coordinates with E1 on the positive axis; returns vertices of the half curve and the slopes of the edges at E1"""
    R=np.array([[math.cos(th),math.sin(th)],[-math.sin(th),math.cos(th)]]); Q=H@R.T; an=np.arctan2(Q[:,1],Q[:,0]); Q=Q[np.argsort(an)]; an=np.sort(an); n=len(Q); k=np.searchsorted(an,0); p,q=Q[k-1],Q[k%n]; t=p[1]/(p[1]-q[1]); r0=p[0]+t*(q[0]-p[0]); up=[tuple(v) for v in Q if v[1]>1e-9]; e=q-p
    return [(r0,0.)]+up+[(-r0,0.)], e[0]/e[1]
if __name__=='__main__':
    rng=np.random.default_rng(3); 
    # (5.3) against quadrature
    P=rng.normal(size=(6,2)); H=hull(np.r_[P,-P]); V,a0=upperhalf(H,.3); print('formula (5.3) %.7f, quadrature %.7f'%(Avalue(V),Aquad(V)))
    # Lemma 5.1: random symmetric polygons of perimeter 2 pi, random mu (no other condition is needed in the lemma)
    mn=9;cnt=0
    for t in range(4000):
        n=rng.integers(2,9); P=rng.normal(size=(n,2))*[1,rng.uniform(.3,1)]; H=hull(np.r_[P,-P]); L=np.linalg.norm(H-np.roll(H,-1,0),axis=1).sum(); H=H*2*PI/L; V,a0=upperhalf(H,rng.uniform(0,PI)); 
        if len(V)<3: continue
        r0=V[0][0]; A=Avalue(V); m=math.exp(rng.uniform(-1.5,1.5)); U=min(mm*PI-2*r0*logD(mm,abs(a0)) for mm in (m,mu[min(np.searchsorted(tab[:,1],r0),126)])); mn=min(mn,U-A); cnt+=1
    print('Lemma 5.1: %d polygons, smallest (bound - A) = %.4f'%(cnt,mn))
