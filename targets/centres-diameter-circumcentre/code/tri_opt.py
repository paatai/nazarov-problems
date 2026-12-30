# Curated by Paata Ivanisvili
"""Numerical sup of the height of the centroid for a contact TRIANGLE P (n=2) in dimension d (floating point, evidence only).
F in R^2 x [0,inf), weight t^(d-3), P x {0} in F, F in the unit ball and in the balls B(p_j,D).
F = Omega  cap  cap_theta { <xi,e_theta> <= h_P(theta) + t*sigma(theta) },  sigma free.  Rays from the origin."""
import numpy as np, sys
from scipy.optimize import minimize, brentq
from scipy.integrate import quad

def cd(d):
    f=lambda g:(lambda eta: quad(lambda t:(t-g)*t**(d-2)*np.sqrt(1-t*t),eta,1,epsabs=1e-14,epsrel=1e-13)[0]-eta**d/((d-1)*d*(d+1)))((d+1)/d*g)
    return brentq(f,0.3,d/(d+1)-1e-9,xtol=1e-14)

class Tri:
    def __init__(s,ang,d,D=None,a=(0,0),nph=360,nz=160,nth=120,useD=True):
        s.d=d; s.k=d-3
        s.P=np.array([[np.cos(x),np.sin(x)] for x in ang])
        diam=max(np.linalg.norm(p-q) for p in s.P for q in s.P)
        s.D=diam if D is None else D
        a=np.array(a,float); s.v=np.array([a[0],a[1],np.sqrt(max(0,1-a @ a))])
        z,w=np.polynomial.legendre.leggauss(nz); z=(z+1)/2; w=w/2           # z=omega_t
        ph=(np.arange(nph)+.5)*2*np.pi/nph
        Z,PH=np.meshgrid(z,ph,indexing='ij'); r=np.sqrt(1-Z**2)
        s.om=np.stack([(r*np.cos(PH)).ravel(),(r*np.sin(PH)).ravel(),Z.ravel()],1)
        s.w=(w[:,None]*np.ones(nph)[None,:]*2*np.pi/nph).ravel()*s.om[:,2]**s.k
        th=(np.arange(nth)+.0)*2*np.pi/nth
        # add the exact edge normals
        en=[]
        for i in range(3):
            p,q=s.P[i],s.P[(i+1)%3]; m=(p+q)/2; n=np.array([q[1]-p[1],p[0]-q[0]]); n/=np.linalg.norm(n)
            if n @ m<0 or (abs(n @ m)<1e-14 and n @ s.P[(i+2)%3]>0): n=-n
            en.append(np.arctan2(n[1],n[0])%(2*np.pi))
        s.th=np.unique(np.round(np.concatenate([th,en]),12))
        s.e=np.stack([np.cos(s.th),np.sin(s.th)],1); s.h=(s.e @ s.P.T).max(1)
        rho=np.ones(len(s.om))
        if useD:
            for p in s.P:
                c=s.om[:,:2] @ p; rho=np.minimum(rho,c+np.sqrt(c*c+s.D**2-1))
        s.rho0=rho; s.c=s.om[:,:2] @ s.e.T; s.ov=s.om @ s.v
    def rho(s,sig):
        den=s.c-s.om[:,2:3]*sig[None,:]
        with np.errstate(divide='ignore',invalid='ignore'):
            R=np.where(den>1e-12,s.h[None,:]/den,np.inf)
        j=R.argmin(1); r=R[np.arange(len(j)),j]
        act=r<s.rho0
        return np.where(act,r,s.rho0),np.where(act,j,-1)
    def val(s,sig):
        r,j=s.rho(sig); d=s.d
        A=(s.w*s.ov*r**(d+1)).sum()/(d+1); B=(s.w*r**d).sum()/d
        g=A/B
        dr=np.zeros(len(sig)); m=j>=0
        com=s.w[m]*(s.ov[m]*r[m]**d-g*r[m]**(d-1))*r[m]**2*s.om[m,2]/s.h[j[m]]
        np.add.at(dr,j[m],com)
        return g,dr/B
    def opt(s,sig0=None,it=400):
        best=None
        for s0 in ([sig0] if sig0 is not None else [np.full(len(s.th),c) for c in (-0.6,-0.2,0.0)]):
            f=lambda x:(lambda g:( -g[0],-g[1]))(s.val(x))
            r=minimize(f,s0,jac=True,method='L-BFGS-B',options=dict(maxiter=it,maxfun=2*it,ftol=1e-13,gtol=1e-9))
            if best is None or -r.fun>best[0]: best=(-r.fun,r.x)
        return best

if __name__=="__main__":
    reg=[np.pi/2,np.pi/2+2*np.pi/3,np.pi/2+4*np.pi/3]
    for d in (3,4,5,6,7,8):
        T=Tri(reg,d); g,sig=T.opt(); U=Tri(reg,d,useD=False); g2,sig2=U.opt()
        print("d=%d c_d/2=%.6f  regular triangle: g=%.6f g/D=%.6f | without D-constraint g=%.6f g/D=%.6f"%(d,cd(d)/2,g,g/T.D,g2,g2/T.D),flush=True)
