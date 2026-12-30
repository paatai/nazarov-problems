# Curated by Paata Ivanisvili
# b-o relative to R: lower bounds. c_{d-1} (thin), lune with half disc, wedge over E5-type F with conical opening alpha.
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar, minimize
def cd(d):
    f=lambda g: quad(lambda t:(t-g)*t**(d-2)*np.sqrt(1-t*t),(d+1)*g/d,1)[0]-((d+1)*g/d)**d/((d-1)*d*(d+1))
    return brentq(f,0.05,d/(d+1)-1e-9) if d>=2 else 0.0
def wedge(d,al,h):
    # K={(x,z): (x,|z|) in F_h, angle(z,e)<=al}, F_h=conv([-1,1] u {y>=h})
    s,c=np.sin(al),np.cos(al)
    # lateral faces theta=al: density r^{d-3} s^{d-3} on F
    ph=np.arcsin(h)
    X=lambda r:(1-r*(1-np.sqrt(1-h*h))/h) if r<h else np.sqrt(1-r*r)
    A1=s**(d-3)*(quad(lambda r:2*X(r)*r**(d-3),0,h)[0]+quad(lambda r:2*X(r)*r**(d-3),h,1)[0])
    M1=c*s**(d-3)*(quad(lambda r:2*X(r)*r**(d-2),0,h)[0]+quad(lambda r:2*X(r)*r**(d-2),h,1)[0])
    I0=quad(lambda t:np.sin(t)**(d-3),0,al)[0]; I1=s**(d-2)/(d-2)
    L=np.hypot(1-np.sqrt(1-h*h),h)/h
    r2=2*quad(lambda p:np.sin(p)**(d-2),ph,np.pi/2)[0]+2*L*h**(d-1)/(d-1)
    r3=2*quad(lambda p:np.sin(p)**(d-1),ph,np.pi/2)[0]+2*L*h**d/d
    return (M1+I1*r3)/(A1+I0*r2)
for d in range(3,13):
    best=None
    for al0 in (0.1,0.3,0.5,0.8):
        for h0 in (0.2,0.5,0.7):
            r=minimize(lambda p:-wedge(d,min(max(p[0],1e-4),1.5),min(max(p[1],1e-4),0.9999)),[al0,h0],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-12))
            if best is None or -r.fun>best[0]: best=(-r.fun,*r.x)
    print(d,'c_{d-1}=%.6f'%cd(d-1),' wedge: %.6f alpha=%.4f h=%.4f'%best,' upper 1-1/(2d)=%.6f'%(1-1/(2*d)), ' d(1-wedge)=%.4f'%(d*(1-best[0])))
