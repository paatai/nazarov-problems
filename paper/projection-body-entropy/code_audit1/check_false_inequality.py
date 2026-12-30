# Curated by Paata Ivanisvili
# Independent check of the remark "S(Pi K) <= S(K) is false for general K" (paper audit 2, issue 1). d = 3, bodies of revolution,
# f_K = 0.05 + (1-t^2)^4 + a bump of mass 1 and width eps at each pole, CONSTANT on its cap (audit 2 used a parabolic bump).
# Method different from audit 2: cumulative trapezoid sums on very fine graded grids; h_{Pi K} from the Legendre expansion of the smooth part.
# Floating point, no error bounds.
import numpy as np
from numpy.polynomial import legendre as Lg
rho=lambda t:.05+(1-t*t)**4
def grid(eps,n=60000):            # nodes in [0,pi/2], graded at 0 with a break at eps
    a=eps*np.concatenate([[0],np.geomspace(1e-6,1,n//3)])
    b=np.geomspace(eps,np.pi/2,n)
    return np.concatenate([a,b[1:]]),len(a)
def cum(y,x): return np.concatenate([[0],np.cumsum((y[1:]+y[:-1])/2*np.diff(x))])
def integ(y,x): return np.sum((y[1:]+y[:-1])/2*np.diff(x))
def S_from(phi,f,h):              # both half spheres
    W=4*np.pi*np.sin(phi); v=integ(W*f*h,phi)/3
    return integ(W*f*h*np.log(f*h**4),phi)/(3*v)-2*np.log(v),v
def run(eps,w=1.0):
    # --- K: solve the Minkowski problem for a body of revolution. The bump is split off, so that no jump is integrated.
    phi,k=grid(eps); c=w/(2*np.pi*(1-np.cos(eps)) if eps>1e-5 else np.pi*eps**2)
    A=[]
    for lo,hi,add in ((0,k,c),(k-1,len(phi),0.0)):
        A.append((phi[lo:hi],rho(np.cos(phi[lo:hi]))+add))
    r2=0;R=[]
    for x,f in A:
        c1=r2+2*cum(f*np.sin(x)*np.cos(x),x); r2=c1[-1]; R.append(np.sqrt(c1))
    # z(phi) = int_phi^{pi/2} f sin^2 / r
    def frac(x,f,r):
        with np.errstate(divide='ignore',invalid='ignore'): y=np.where(r>0,f*np.sin(x)**2/np.where(r>0,r,1),0)
        return y
    tot=[cum(frac(x,f,r),x) for (x,f),r in zip(A,R)]
    z2=tot[1][-1]-tot[1]; z1=tot[0][-1]-tot[0]+z2[0]
    Z=[z1,z2]; H=[r*np.sin(x)+z*np.cos(x) for (x,f),r,z in zip(A,R,Z)]
    W=[4*np.pi*np.sin(x) for x,f in A]
    v=sum(integ(w_*f*h,x) for (x,f),h,w_ in zip(A,H,W))/3
    SK=sum(integ(w_*f*h*np.log(f*h**4),x) for (x,f),h,w_ in zip(A,H,W))/(3*v)-2*np.log(v)
    q=integ(W[0]*c*H[0],A[0][0])/(3*v)
    # --- L = Pi K: theta = pi/2 - delta
    dl,k=grid(eps); s,ws=np.polynomial.legendre.leggauss(60); s=(s+1)*np.pi/4; ws=ws*np.pi/4
    ct=np.cos(dl)                  # sin(theta)
    F=rho(np.sin(s)[None,:]*ct[:,None])
    M1=4*(F*np.cos(s)**2*ws).sum(1); M2=4*(F*np.sin(s)**2*ws).sum(1)
    a2=np.maximum(eps**2-dl**2,0); M2b=2*c*2*np.sqrt(a2); M1b=2*c*(2/3)*a2**1.5
    g=(M1+M1b)*(M2+M2b)
    x,wx=Lg.leggauss(80); co=[(2*l+1)/2*np.sum(wx*rho(x)*Lg.legval(x,[0]*l+[1])) for l in range(0,17)]
    t1,w1=Lg.leggauss(80); t1=(t1+1)/2; w1=w1/2
    lam=[2*np.pi*np.sum(w1*t1*Lg.legval(t1,[0]*l+[1])) if l%2==0 else 0 for l in range(0,17)]
    hL=Lg.legval(np.sin(dl),[a*b for a,b in zip(co,lam)])+w*np.sin(dl)
    Wd=4*np.pi*np.cos(dl); vL=integ(Wd*g*hL,dl)/3
    SL=integ(Wd*g*hL*np.log(g*hL**4),dl)/(3*vL)-2*np.log(vL)
    hPL=.5*integ(Wd*np.sin(dl)*g,dl); m=2*w*hPL/(3*vL)
    c_check=vL/v
    return SK,SL,q,m
prev=None
print('expected by the remark: S(K)-S(Pi K) = -2(m-q) log(1/eps) + O(1), so the slope per unit of log(1/eps) is 2(q-m)')
for e in (1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10,1e-11):
    SK,SL,q,m=run(e); D=SK-SL
    print('eps %.0e  q %.5f  m %.5f  S(K) %.5f  S(PiK) %.5f  S(K)-S(PiK) %+.5f  slope %s  2(q-m) %.5f'%(e,q,m,SK,SL,D,'   -   ' if prev is None else '%.5f'%((D-prev)/np.log(10)),2*(q-m))); prev=D
