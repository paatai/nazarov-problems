# Curated by Paata Ivanisvili
# Two sheets x -> (x, +-h eta(x)) over R^p with density (1/2)(1+h^2 H) each; kernel K(X)=X/|X|^{s+1}, s=p (or s near p).
# I = (1/2) int int K(X-Y).(F(X)-F(Y)) dnu dnu, F(X)=(X-z0) exp(-|X-z0|^2/2t), centre z0=0 (radial eta, H).
# Quadrature: x at radius r, y=x+rho*omega in polar coordinates about x; no expansion in h.
# The integrand of the flat plane (exact value of its integral: 0) is subtracted pointwise.
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import gamma, pi
def sph(k): return 2*pi**(k/2)/gamma(k/2)            # area of the unit sphere of R^k
def panels(edges,m):
    x,w=leggauss(m); e=np.asarray(edges,float); a=e[:-1,None]; b=e[1:,None]
    return ((a+b)/2+(b-a)/2*x).ravel(), ((b-a)/2*w).ravel()
def field(h,eta,H,t,p,s=None,rmax=8.0,nr=24,mr=8,nth=80,subtract=True,brk=(1.0,2.0)):
    s=p if s is None else s
    R,WR=panels(sorted(set(np.linspace(0,rmax,nr+1))|set(brk)),mr)
    # rho in (0,1): graded towards 0; rho in (1,oo): rho=1/u
    e1=np.concatenate([[0],np.geomspace(h*1e-3,1,36)]); r1,w1=panels(e1,6)
    e2=np.linspace(1,2*rmax+6,int(3*(2*rmax+5))); r2,w2=panels(e2,6); u,wu=panels(np.linspace(0,1/(2*rmax+6),4),6)
    P=np.concatenate([r1,r2,1/u]); WP=np.concatenate([w1,w2,wu/u**2])
    x,w=leggauss(nth); th=pi/2*(x+1); wth=pi/2*w*np.sin(th)**(p-2)*sph(p-1)
    c=np.cos(th); tot=0.0
    f=lambda r:np.exp(-r*r/(2*t))
    for r,wr in zip(R,WR):
        ry2=r*r+P[:,None]**2+2*r*P[:,None]*c[None,:]; ry=np.sqrt(np.maximum(ry2,0))
        ex,ey=h*eta(np.array([r]))[0],h*eta(ry); mx,my=.5*(1+h*h*H(np.array([r]))[0]),.5*(1+h*h*H(ry))
        # tangential: w=x-y=-rho*omega; w.x=-rho r c ; w.y=-rho(r c+rho)
        wx=-P[:,None]*r*c[None,:]; wy=-P[:,None]*(r*c[None,:]+P[:,None]); q2=P[:,None]**2
        G=0
        for sg in (1,-1):                                  # same / opposite sheet, two pairs each
            d=ex-sg*ey; Q=(q2+d*d)**(-(s+1)/2)
            G=G+2*mx*my*Q*((wx+d*ex)*f(r)*np.exp(-ex*ex/(2*t))-(wy+d*sg*ey)*np.exp(-(ry2+ey*ey)/(2*t)))
        if subtract: G=G-q2**(-(s+1)/2)*(wx*f(r)-wy*np.exp(-ry2/(2*t)))
        tot+=wr*r**(p-1)*np.sum(WP[:,None]*P[:,None]**(p-1)*wth[None,:]*G)
    # pairs with |x|>rmax, |y|<rmax: by the symmetry x<->y equal to |x|<rmax, |y|>rmax (y in polar coordinates about 0)
    u,wu=panels(np.linspace(0,1/rmax,9),8); Y=1/u; WY=wu/u**2; x,w=leggauss(nth); th=pi/2*(x+1); c=np.cos(th); wth=pi/2*w*np.sin(th)**(p-2)*sph(p-1)
    for r,wr in zip(R,WR):
        ex=h*eta(np.array([r]))[0]; mx=.5*(1+h*h*H(np.array([r]))[0]); y=Y[:,None]; my=.5*(1+h*h*H(y))
        wdx=r*r-r*y*c; wdy=r*y*c-y*y; q2=r*r+y*y-2*r*y*c; g=np.exp(-ex*ex/(2*t))*f(r); gy=np.exp(-y*y/(2*t))
        G=4*mx*my*(q2+ex*ex)**(-(s+1)/2)*((wdx+ex*ex)*g-wdy*gy)       # eta(y)=0 for |y|>rmax
        if subtract: G=G-q2**(-(s+1)/2)*(wdx*f(r)-wdy*gy)
        tot+=wr*r**(p-1)*np.sum(WY[:,None]*y**(p-1)*wth[None,:]*G)
    return .5*sph(p)*tot
def c_p(p): return sph(p+1)/4
def predict(h,eta,t,p):
    r,w=panels(np.linspace(0,2,81),8); return c_p(p)*h*sph(p)*np.sum(w*r**(p-1)*eta(r)*(r*r/t-(p-1))*np.exp(-r*r/(2*t)))
if __name__=='__main__':
    print('Curated by Paata Ivanisvili')
    z=lambda r:0*r
    print('flat plane, p=2, t=.5, integrand not subtracted: I = %.2e'%field(1e-3,z,z,.5,2,subtract=False,rmax=6,nth=200))
    eta=lambda r:np.maximum(1-r*r,0)
    print('table of the text: a b g lambda h t0 | I (own program) | first order')
    for a,b,g,lam,h,t0 in ((.2,.6,1.2,4.5,.02,.4995),(.2,.6,1.2,4.5,.05,.5007),(.2,.6,1.2,4.5,.10,.5051),(.15,1.2,1.5,3.2,.10,.5423)):
        H=lambda r:lam*(np.exp(-r*r/(2*a))-g*a/b*np.exp(-r*r/(2*b)))
        print(a,b,g,lam,h,t0,'| %.5f %.5f | %.4f'%(field(h,eta,H,t0,2,rmax=6),field(h,eta,H,t0,2,nr=40,nth=240,rmax=7),predict(h,eta,t0,2)),flush=True)
