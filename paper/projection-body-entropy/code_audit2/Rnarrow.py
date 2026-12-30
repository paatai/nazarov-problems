# Curated by Paata Ivanisvili
# R(f) of (10.4) for zonal f with narrow parts: f = rho + mass*polar bump(eps) + s*equatorial band(eps2)
import sys; sys.path.insert(0,'.')
import numpy as np
from scipy.interpolate import CubicSpline
from counter_S import panels,graded,profile,Sval,bump
def band(t,eps): return np.where(np.abs(t)<eps,15/(16*eps)*(1-(t/eps)**2)**2,0.0)
def gridboth(e1,e2):
    return np.unique(np.concatenate([graded(0,np.pi/4,0,e1),graded(np.pi/4,np.pi/2,np.pi/2,e2)]))
class Fun:  # even density as a function of polar angle, spline in log distance to pole and to equator
    def __init__(s,phi,val):
        s.p=phi;m=phi<np.pi/4*1.0001; s.a=CubicSpline(np.log(phi[m]),np.log(val[m])); e=np.pi/2-phi[~m]; o=np.argsort(e); s.b=CubicSpline(np.log(e[o]),np.log(val[~m][o])); s.l1=np.log(phi[0]);s.l2=np.log(e[o][0])
    def __call__(s,phi,eta): # phi angle to pole, eta angle to equator (both given for accuracy)
        return np.where(phi<np.pi/4,np.exp(s.a(np.maximum(np.log(np.maximum(phi,1e-300)),s.l1))),np.exp(s.b(np.maximum(np.log(np.maximum(eta,1e-300)),s.l2))))
def circ(F,al,e1,e2):
    out=[]
    for a in al:
        sa=np.sin(a); e=np.pi/2-a
        tb=np.arcsin(min(1,e2/max(sa,1e-300)))
        pts=[0,tb/3,2*tb/3,tb];x=tb
        while x*2<np.pi/4: x*=2;pts.append(x)
        left=np.unique(np.minimum(pts+[np.pi/4],np.pi/4))
        right=np.pi/2-graded(0,np.pi/4,0,e1/2)[::-1]
        t1,w1=panels(left); u2,w2=panels(np.unique(graded(0,np.pi/4,0,e1/2)))
        # left part: tau=t1 ; right part: tau=pi/2-u2
        s1=np.sin(t1)*sa; eta1=np.arcsin(np.minimum(s1,1)); 
        f1=F(np.pi/2-eta1,eta1)
        p=np.sin(u2/2)**2;q=np.sin(e/2)**2;ph=2*np.arcsin(np.sqrt(np.minimum(p+q-2*p*q,0.5))); f2=F(ph,np.pi/2-ph)
        M1=(f1*np.cos(t1)**2*w1).sum()+(f2*np.sin(u2)**2*w2).sum(); M2=(f1*np.sin(t1)**2*w1).sum()+(f2*np.cos(u2)**2*w2).sum()
        out.append(16*M1*M2)
    return np.array(out)
def R(rho,mass,e1,s,e2):
    f=lambda ph,eta: rho(np.sin(eta))+mass*bump(ph,e1)+s*band(np.sin(eta),e2)
    em=min(e1,e2); phi,w=panels(gridboth(em,em)); al,wa=phi,w
    fx=f(phi,np.pi/2-phi)
    g=circ(f,al,em,em); r,z,k=profile(al,wa,g)
    G=Fun(al,g); gg=circ(G,phi,em,em)      # g has a band of width e1 at the equator and a bump of width e2 at the pole
    r2,z2,hh=profile(phi,w,gg)
    W=w*np.sin(phi)*4*np.pi
    VL=(W*g*k).sum()/3;VP=(W*gg*hh).sum()/3; chk=(W*fx*hh).sum()/3/VL
    m=W*fx*hh; m/=m.sum(); mp=W*g*k; mp/=mp.sum()
    return (m*np.log(fx*hh**4)).sum()-(mp*np.log(g*k**4)).sum()-np.log(VP/VL),chk
if __name__=='__main__':
    print('ball',R(lambda t:1+0*t,0,1e-2,0,1e-2))
    for nm,rho in (('1',lambda t:1+0*t),('.05+(1-t^2)^4',lambda t:.05+(1-t*t)**4),('.05+t^2',lambda t:.05+t*t)):
        for mass,s in ((4,0),(3,3),(1,.1),(.1,1)):
            print('%-14s mass %.1f band %.1f :'%(nm,mass,s),' '.join('%.5f'%R(rho,mass,e,s,e2)[0] for e,e2 in ((1e-4,1e-4),(1e-4,1e-2),(1e-2,1e-4),(1e-6,1e-2),(1e-2,1e-6))),flush=True)
