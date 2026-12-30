# Curated by Paata Ivanisvili
# Test of (2.3), (2.6), (2.7) of the text n050_EL on a state with mass at infinity (sigma != 0):
# s=1.5, n=k=2, a=s-n=-1/2, lambda = H^1 on the two lines x2=+-1/2 in R^2 (light planes), held by the quadratic field q.
import numpy as np
from math import gamma, pi, sqrt
s=1.5; a=-0.5; h=1.0
B=sqrt(pi)*gamma(s/2)/gamma((s+1)/2); cL=(s-1)*B/(2-s); C=2*B*h**(-s); c0=(s-1)*2*pi*2/(1+a)
def U_grad(x1,x2,y):
    U=((1-s)/2)*(-C*x2**2+C/(1+a)*y**2); g2=(s-1)*C*x2; gy=(1-s)*C/(1+a)*y
    for e in (h/2,-h/2):
        r2=(x2-e)**2+y**2; r2=np.maximum(r2,1e-300); U=U-cL*r2**((2-s)/2); f=-cL*(2-s)*r2**(-s/2); g2=g2+f*(x2-e); gy=gy+f*y
    return U,g2,gy
def ts(n=60,H=0.075):      # tanh-sinh nodes on (0,1)
    k=np.arange(-n,n+1)*H; x=0.5*(1+np.tanh(pi/2*np.sinh(k))); w=0.5*H*pi/2*np.cosh(k)/np.cosh(pi/2*np.sinh(k))**2; m=(x>1e-8)&(x<1-1e-8); return x[m],w[m]
X,W=ts()
def sph(z2,t):             # returns int |y|^a |grad U|^2, |y|^a (d_rho U)^2, |y|^a U d_rho U, |y|^a U^2, |y|^a d_rho U on the sphere of radius t
    br=[0,2*pi]
    for e in (h/2,-h/2):
        q=(e-z2)/t
        if abs(q)<1: th=np.arcsin(q); br+= [th%(2*pi),(pi-th)%(2*pi)]
    br=sorted(set(br)); out=np.zeros(5)
    v=X*sqrt(t); wv=W*sqrt(t); y=v*v; rr=np.sqrt(np.maximum(t*t-y*y,0))
    for A,Bb in zip(br[:-1],br[1:]):
        for lo,hi in ((A,(A+Bb)/2),((A+Bb)/2,Bb)):
            th=lo+(hi-lo)*X; wt=(hi-lo)*W; TH,Y=np.meshgrid(th,y,indexing='ij'); R=rr[None,:]
            x1=R*np.cos(TH); x2=R*np.sin(TH); u,g2,gy=U_grad(x1,z2+x2,Y); dr=(g2*x2+gy*Y)/t; w=4*t*wt[:,None]*wv[None,:]
            out+= [np.sum(w*(g2**2+gy**2)),np.sum(w*dr**2),np.sum(w*u*dr),np.sum(w*u*u),np.sum(w*dr)]
    return out
gl,gw=np.polynomial.legendre.leggauss(24)
def E(z2,r):
    br=sorted({0,r}|{abs(z2-e) for e in (h/2,-h/2) if 0<abs(z2-e)<r}); tot=0
    for A,Bb in zip(br[:-1],br[1:]):
        x,w=X,W; tot+=sum(w_*(Bb-A)*sph(z2,A+(Bb-A)*x_)[0] for x_,w_ in zip(x,w) if A+(Bb-A)*x_>1e-9)
    return tot
Vline=float(U_grad(0,h/2,0.0)[0])
for z2,r in ((h/2,.7),(h/2,1.6),(0.2,.9),(1.1,2.0)):
    e=E(z2,r); Ep,dr2,udr,u2,dr1=sph(z2,r); Vz=float(U_grad(0,z2,0.0)[0]); area=sph(z2,r)
    M=sum(2*sqrt(max(r*r-(z2-l)**2,0))*(Vline-Vz) for l in (h/2,-h/2)); lam=sum(2*sqrt(max(r*r-(z2-l)**2,0)) for l in (h/2,-h/2))
    print(f"z2={z2} r={r}: (2.3) (s-1)E={(s-1)*e:.5f}  rE'-2r int={r*Ep-2*r*dr2:.5f} | flux: int d_rho U={dr1:.5f}  -c0 lambda={-c0*lam:.5f} | (2.6) E={e:.5f} rhs={udr-Vz*dr1+c0*M:.5f}  (M={M:.4f})")
