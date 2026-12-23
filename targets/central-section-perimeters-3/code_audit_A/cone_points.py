# Identity (4.1) for a convex body that is NOT C^1: K = conv(B u {+-(1+d)e_3}) (two cone points).  For a general body the
# identity reads  left side of (4.1) = int int e^2 b + 2 int (per_K - 2 pi) b.   Everything is axially symmetric.
import numpy as np
from numpy.polynomial import legendre as L
GX,GW=np.polynomial.legendre.leggauss(40)
def quad(f,br):                                            # composite Gauss rule on consecutive break points
    s=0.
    for a,b in zip(br[:-1],br[1:]):
        if b>a: x=.5*(a+b)+.5*(b-a)*GX; s+=(f(x)*GW).sum()*.5*(b-a)
    return s
def graded(a,b,k=14):                                      # break points accumulating at a (inside [a,b])
    return [a]+[a+(b-a)*2.0**(-j) for j in range(k,-1,-1)]
def mu(k,s):
    r=4*np.pi; m=k//2
    for j in range(m): r*=(s-2*j)/(s+2*j+1)
    return r/(s+2*m+1)
def test(d,coef):                                          # coef: Legendre coefficients (even degrees) of w as a function of z
    pt=np.arccos(1/(1+d)); rho=lambda p: np.where(p<pt,1/np.cos(np.minimum(pt-p,pt)),1.0); dr=lambda p: np.where(p<pt,-np.sin(pt-p)/np.cos(np.minimum(pt-p,pt))**2,0.0)
    cb=np.array([c/(mu(k,1)/2) if k%2==0 else 0. for k,c in enumerate(coef)])
    w=lambda z:L.legval(z,coef); b=lambda z:L.legval(z,cb); w1=L.legder(coef); w2=L.legder(coef,2)
    k=np.arange(len(coef)); lap=L.legval; cl=-k*(k+1)*coef
    # w'(phi) cot(phi) = - z w_z
    left=4*np.pi*quad(lambda p:((2*(rho(p)-1)+(rho(p)-1)**2)*(L.legval(np.cos(p),cl)+2*w(np.cos(p)))+w(np.cos(p))*dr(p)**2-dr(p)**2*np.cos(p)*L.legval(np.cos(p),w1))*np.sin(p),list(np.linspace(0,pt,9))+[np.pi/2])
    s=2*np.pi*np.arange(720)/720
    def inner(p):
        P=p[:,None]; e=np.sqrt(rho(P)**2+dr(P)**2*np.cos(s)**2)-1
        return (e**2*b(np.sin(P)*np.sin(s))).mean(1)*2*np.pi*np.sin(p)
    right=4*np.pi*quad(inner,list(np.linspace(0,pt,17)))
    def per(g):                                            # perimeter of the section orthogonal to u, angle(u,e_3)=g
        out=[]
        for a in np.atleast_1d(g):
            S=np.sin(a); c=np.cos(pt)
            if S<=c: out.append(2*np.pi); continue
            t0=np.arccos(c/S)
            def h(t):
                sp=np.sqrt(np.cos(a)**2+(S*np.sin(t))**2); p=np.arctan2(sp,S*np.cos(t)); pt_=S*np.sin(t)/sp
                return np.sqrt(rho(p)**2+(dr(p)*pt_)**2)
            out.append(4*quad(h,graded(0,t0,30))+2*np.pi-4*t0)
        return np.array(out)
    g0=np.pi/2-pt
    extra=8*np.pi*quad(lambda g:(per(g)-2*np.pi)*b(np.cos(g))*np.sin(g),sorted([np.pi/2-x for x in graded(0,pt/2,20)]+graded(g0,g0+pt/2,20)[:-1]))
    return left,right,extra
rng=np.random.default_rng(3)
for d in (.3,.05,.005):
    c=np.zeros(11); c[::2]=rng.normal(size=6); l,r,x=test(d,c); print("random w, deg 10, d=%.3f: left %.10f  int int e^2 b %.10f  2 int(per-2pi)b %.10f  defect %.1e"%(d,l,r,x,l-r-x))
# test function concentrated at the cone point: w = exp(-(1-z^2)/(2 lam^2))
for d,lam in ((.02,.2),(.005,.1),(.00125,.05)):
    N=int(12/lam)//2*2; zz,ww=np.polynomial.legendre.leggauss(2*N); W=np.exp(-(1-zz**2)/(2*lam**2)); c=np.array([(2*k+1)/2*(ww*W*L.legval(zz,np.eye(k+1)[k])).sum() if k%2==0 else 0. for k in range(N+1)])
    l,r,x=test(d,c); print("concentrated w, d=%.5f (slope at the cone point %.3f), lam=%.2f: left/lam^2 = %.6f, nonlocal/lam^2 = %.6f, perimeter term/lam^2 = %.6f, defect %.1e"%(d,np.sqrt((1+d)**2-1)*(1+d),lam,l/lam**2,r/lam**2,x/lam**2,(l-r-x)/lam**2))
