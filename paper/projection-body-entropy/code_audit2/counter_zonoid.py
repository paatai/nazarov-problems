# Curated by Paata Ivanisvili
# The same phenomenon for ZONOIDS of revolution K = Z(f0), f0 = rho0 + s*(thin equatorial band of width eps) > 0  (d = 3).
import sys; sys.path.insert(0,'.'); sys.path.insert(0,'/tmp/work')
import numpy as np
from scipy.interpolate import CubicSpline
from counter_S import panels,graded,profile,Sval
def band(t,eps): return np.where(np.abs(t)<eps,15/(16*eps)*(1-(t/eps)**2)**2,0.0)
def curv_from_gen(rho0,s,eps,al):
    # density of the surface area measure of Z(f0) at polar angle al : M1*M2, M1=int f0 cos^2, M2=int f0 sin^2 over the circle
    out=[]
    for a in al:
        sa=np.sin(a); tb=np.arcsin(min(1,eps/sa)) if sa>0 else np.pi/2
        pts=[0,tb/2,tb]; x=tb
        while x*3<np.pi/2: x*=3; pts.append(x)
        pts.append(np.pi/2); pts=np.unique(np.minimum(pts,np.pi/2))
        tau,w=panels(pts); f=rho0(np.sin(tau)*sa)+s*band(np.sin(tau)*sa,eps)
        out.append(16*(f*np.cos(tau)**2*w).sum()*(f*np.sin(tau)**2*w).sum())
    return np.array(out)
def curv_from_density(F,eps,al):
    # F(phi): even density as a function of the angle phi in [0,pi/2] from the pole; circle: cos(phi)=sin(tau) sin(al)
    out=[]
    for a in al:
        e=np.pi/2-a; sc=max(eps,abs(e))
        u=graded(0,np.pi/2,0,eps/2) ; uu,w=panels(np.unique(u))   # u=pi/2-tau
        # stable angle: sin^2(phi/2)=(1-cos u cos e)/2 = sin^2(u/2)+sin^2(e/2)-2 sin^2(u/2) sin^2(e/2)
        p=np.sin(uu/2)**2;q=np.sin(e/2)**2; phi=2*np.arcsin(np.sqrt(np.minimum(p+q-2*p*q,0.5)))
        f=F(phi); out.append(16*(f*np.sin(uu)**2*w).sum()*(f*np.cos(uu)**2*w).sum())
    return np.array(out)
def run(rho0,s,eps):
    g1=np.unique(np.concatenate([graded(0,np.pi/4,0,eps),np.linspace(np.pi/4,np.pi/2,8)]))
    phi,w=panels(g1); fK=curv_from_gen(rho0,s,eps,phi)
    r,z,h=profile(phi,w,fK); SK,vK=Sval(phi,w,fK,h)
    lp=CubicSpline(np.log(phi),np.log(fK)); lo,hi=np.log(phi[0]),np.log(phi[-1])
    F=lambda x:np.exp(lp(np.clip(np.log(np.maximum(x,1e-300)),lo,hi)))
    g2=np.unique(np.concatenate([np.linspace(0,np.pi/4,8),graded(np.pi/4,np.pi/2,np.pi/2,eps)]))
    al,wa=panels(g2); fL=curv_from_density(F,eps,al)
    rl,zl,k=profile(al,wa,fL); SL,vL=Sval(al,wa,fL,k)
    W=w*np.sin(phi)*4*np.pi; hPLpole=0.5*(wa*np.sin(al)*4*np.pi*np.cos(al)*fL).sum(); hKpole=z[0]
    ratio=(hPLpole/vL)/(hKpole/vK)
    near=phi<30*eps; q=(W*fK*h)[near].sum()/(3*vK)
    return SK,SL,ratio,q,vL*3/(( wa*np.sin(al)*4*np.pi)*fL*k).sum()
if __name__=='__main__':
    b=run(lambda t:1+0*t,0.0,1e-2); print('ball check',b[0]-b[1],b[2])
    for nm,rho0 in (('1',lambda t:1+0*t),('.05+|t|^2',lambda t:.05+t*t),('.05+t^6',lambda t:.05+t**6),('.02+t^20',lambda t:.02+t**20),('.05+(1-t^2)^2',lambda t:.05+(1-t*t)**2)):
        for s in (0.02,0.1,0.3,1.0,3.0):
            r=run(rho0,s,1e-3); print('%-14s s %.2f  ratio h(Pi^2K)/|PiK| : h(K)/|K| at the pole %.4f, q~%.4f, S(K)-S(PiK) at 1e-3: %.4f, expected slope %.5f'%(nm,s,r[2],r[3],r[0]-r[1],-2*r[3]*(r[2]-1)))
