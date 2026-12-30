# Curated by Paata Ivanisvili
# Numerical control for constructor_W.md (no proof uses it). d = 3, k = 2.
# (1) identity (1.1) for F = sgn(v) grad v, v harmonic (|F| not normalized; r may be negative; the identity does not need r >= 0)
# (2) sign of the integrand for chi = psi(h+a-|y|^2), random r >= 0 and F_perp
# (3) Laplace(p) = -|D_y w|^2 for p = c Q - |w|^2/2
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
k=2; n=161; L=2.2
x=np.linspace(-L,L,n); dx=x[1]-x[0]
Y1,Y2,H=np.meshgrid(x,x,x,indexing='ij')
def field(t):
    # v = h + t*( y1 h + 0.3 (y1^2-y2^2) + 0.2 (h^2-y2^2) ), harmonic
    v=H+t*(Y1*H+0.3*(Y1**2-Y2**2)+0.2*(H**2-Y2**2))
    F=np.stack([t*(H+0.6*Y1),t*(-0.6*Y2-0.4*Y2),1+t*(Y1+0.4*H)])
    return v,np.where(v>=0,1.0,-1.0)*F
def terms(F,chi):
    r=0.5*(1-(F**2).sum(0)); f1,f2,fe=F
    D=lambda f,i: np.gradient(f,dx,axis=i,edge_order=2)
    c1,c2,ch=D(chi,0),D(chi,1),D(chi,2)
    c11,c12,c22,chh=D(c1,0),D(c1,1),D(c2,1),D(ch,2)
    g=r+f1**2+f2**2
    I=g*chh+(f1**2+r)*c11+(f2**2+r)*c22+2*f1*f2*c12
    return I.sum()*dx**3,np.abs(I).sum()*dx**3
rho2=(Y1-0.1)**2+(Y2+0.2)**2+(H-0.15)**2
chi=np.where(rho2<3.6,np.exp(-1/np.maximum(1e-9,1-rho2/3.6)),0)*(1+0.5*Y1*H-0.3*Y2)
for t in (0.1,0.3,0.6):
    v,F=field(t); a,b=terms(F,chi); print("(1) t=%.1f integral %.2e, integral of the modulus %.2e, ratio %.1e"%(t,a,b,a/b))
v,F=field(0.3)
Fbad=np.stack([F[0]+0.3*(H>0),F[1],F[2]]); a,b=terms(Fbad,chi); print("(1') a field that does not satisfy (F4): ratio %.1e"%(a/b))
rng=np.random.default_rng(1); worst=1e9
for _ in range(200000):
    K=rng.integers(1,8); y=rng.normal(size=K)*rng.uniform(0,5); t=rng.uniform(1e-3,6); r=rng.uniform(0,1); f=rng.normal(size=K)*rng.uniform(0,1)
    E=1.0; l=4*K; p1=(3*t**2+l*t**3)*E; p2=(6*t+6*l*t**2+l**2*t**3)*E
    g=r+f @ f; Ny=(f @ y)**2+r*(y @ y); val=g*p2+4*p2*Ny-2*p1*(f @ f+K*r); worst=min(worst,val/(g*p2))
print("(2) smallest value of integrand/(g psi''): %.4f (claimed at least 0.5)"%worst)
h=1e-3; c=0.9
w=lambda y: np.array([2*y[0]*y[1]+0.3*y[0],y[0]**2-y[1]**2-0.3*y[1]])      # gradient of a harmonic function of y
Q=lambda z: z[0]*z[2]+0.5*(z[2]**2-z[1]**2)                                 # harmonic
P=lambda z: c*Q(z)-0.5*(w(z[:2])**2).sum()
z=np.array([0.4,-0.7,0.3]); lap=sum(P(z+h*e)+P(z-h*e)-2*P(z) for e in np.eye(3))/h**2
J=np.array([[2*z[1]+0.3,2*z[0]],[2*z[0],-2*z[1]-0.3]]); print("(3) Laplace p = %.5f, -|Dw|^2 = %.5f"%(lap,-(J**2).sum()))
