# Curated by Paata Ivanisvili
# Steady collision core Lambda psi = F(psi) on the quadrant (odd in x and y; inflow along the x-axis,
# outflow along the y-axis, which is the wall x=0), and the linearized inviscid equation
#   g_t + u.grad(g - G_c[V g]) = 0,  V = F'(psi),
# in the class c = 'oo' (odd,odd) or 'oe' (odd in x, even in y: asymmetric along the wall).
# usage: core_linear.py n R T class seed
import sys, numpy as np
from scipy.interpolate import RectBivariateSpline
n=int(sys.argv[1]); R=float(sys.argv[2]); T=float(sys.argv[3]); cl=sys.argv[4]; seed=int(sys.argv[5])
h0=float(sys.argv[6]) if len(sys.argv)>6 else 0.05
forced=(len(sys.argv)>7 and sys.argv[7]=='forced')
# graded edges: spacing h0 near 0, geometric growth
from scipy.optimize import brentq
def edges(q): return np.concatenate([[0],np.cumsum(h0*q**np.arange(n))])
q=brentq(lambda q: edges(q)[-1]-R,1.0,1.5)
e=edges(q); c=0.5*(e[1:]+e[:-1])
X,Y=np.meshgrid(c,c,indexing='ij'); A=np.outer(np.diff(e),np.diff(e))
def FF(a,b): # antiderivative of 1/r
    a=np.where(np.abs(a)<1e-14,1e-14,a); b=np.where(np.abs(b)<1e-14,1e-14,b)
    return a*np.arcsinh(b/np.abs(a))+b*np.arcsinh(a/np.abs(b))
def block(sx,sy): # integral of 1/(2 pi |z-(sx x',sy y')|) over cells
    P=np.empty((n*n,n*n),dtype=np.float32)
    x=X.ravel(); y=Y.ravel()
    dx=(sx*e[None,:]-x[:,None]); dy=(sy*e[None,:]-y[:,None])
    for i in range(n*n):
        f=FF(dx[i][:,None],dy[i][None,:])
        P[i]=((f[1:,1:]-f[:-1,1:]-f[1:,:-1]+f[:-1,:-1])*sx*sy/(2*np.pi)).ravel()
    return P
B=[block(1,1),block(-1,1),block(1,-1),block(-1,-1)]
Goo=B[0]-B[1]-B[2]+B[3]
Gc=Goo if cl=='oo' else (B[0]-B[1]+B[2]-B[3])
del B
F=lambda s: np.where(s<1,np.sin(np.pi*np.minimum(s,1)/2),1.0)
dF=lambda s: np.where(s<1,np.pi/2*np.cos(np.pi*np.minimum(s,1)/2),0.0)
psi0=2/np.pi*(X*np.arcsinh(Y/X)+Y*np.arcsinh(X/Y))
psi=psi0.copy()
for it in range(400):
    new=psi0-(Goo@((1-F(psi)).ravel())).reshape(n,n)
    err=np.abs(new-psi).max(); psi=0.5*psi+0.5*new
    if err<1e-7: break
# splines with the odd reflections, for derivatives and interpolation
def spl(f,px,py):
    if px==0: # one-sided in x (g has a jump at the wall x=0)
        xx=np.concatenate([-c[:4][::-1],c]); f0=f[:1]+(f[:1]-f[1:2])*0.0
        ff=np.concatenate([py*f[:,:4][:,::-1],f],1); return RectBivariateSpline(c,xx,ff,kx=3,ky=3,s=0)
    xx=np.concatenate([-c[:4][::-1],c]); fx=np.concatenate([px*f[:4][::-1],f],0)
    ff=np.concatenate([py*fx[:,:4][:,::-1],fx],1)
    return RectBivariateSpline(xx,xx,ff,kx=3,ky=3,s=0)
sp=spl(psi,-1,-1)
u=lambda x,y:(-sp.ev(x,y,dy=1),sp.ev(x,y,dx=1))
strain=float(sp.ev(0,0,dx=1,dy=1))
print(f"n={n} R={R} q={q:.4f} it={it} err={err:.1e} strain(0)={strain:.4f} min psi_x={sp.ev(X.ravel(),Y.ravel(),dx=1).min():.3f} min psi_y={sp.ev(X.ravel(),Y.ravel(),dy=1).min():.3f}",flush=True)
V=dF(psi); dt=0.05
# backward trajectories over dt (RK4)
def back(x,y,dt):
    def f(x,y):
        a,b=u(np.minimum(x,c[-1]),np.minimum(y,c[-1])); return -a,-b
    k1=f(x,y);k2=f(x+dt/2*k1[0],y+dt/2*k1[1]);k3=f(x+dt/2*k2[0],y+dt/2*k2[1]);k4=f(x+dt*k3[0],y+dt*k3[1])
    return x+dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]),y+dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
Xb,Yb=back(X.ravel(),Y.ravel(),dt); inflow=(Xb>c[-1])
Xb=np.clip(Xb,(0 if cl=='oo' else c[0]),c[-1]);Yb=np.clip(Yb,0,c[-1])
py=-1 if cl=='oo' else 1   # parity in y of g
px=-1 if cl=='oo' else 0
U1,U2=u(X.ravel(),Y.ravel())
act=(V>0).ravel()
def src(p):
    s=spl(p.reshape(n,n),-1,py); return U1*s.ev(X.ravel(),Y.ravel(),dx=1)+U2*s.ev(X.ravel(),Y.ravel(),dy=1)+(U1*p1x if forced else 0)
p1=(2/np.pi*X*(1+np.log(R/X))).ravel(); p1x=(2/np.pi*np.log(R/X)).ravel()
rng=np.random.default_rng(seed)
kx,ky,ph=rng.normal(size=(3,8))
g=sum(np.cos(kx[i]*1.5*X+ky[i]*1.5*Y+6*ph[i]) for i in range(8))*np.exp(-(X**2+Y**2)/8)
g=(g*np.tanh(X)*(np.tanh(Y) if cl=='oo' else 1)).ravel()
w=(V*A).ravel()
def P(g): return Gc@((w/A.ravel()*g).astype(np.float32)).astype(float)
def energy(g,p,m=None):
    k=g-p; m=1 if m is None else m
    return np.sum(w*g*k*m)
r=np.hypot(X,Y).ravel(); near=(r<3); 
vtr=(sp.ev(X.ravel(),Y.ravel(),dy=1) if cl=='oe' else None)
if forced: g=g*0
p=P(g); s=src(p); E0=energy(g,p) or 1.0; L0=np.sqrt(np.sum(w*g*g)) or 1.0
nt=int(round(T/dt)); out=max(1,nt//25)
for it in range(nt+1):
    if it%out==0:
        k=g-p; loc=np.sqrt(np.sum((w*g*g)[near])); lk=np.sqrt(np.sum((w*k*k)[near]))
        a=(np.sum((w*g*vtr)[near])/np.sum((w*vtr*vtr)[near]) if vtr is not None else 0.0)
        rest=np.sqrt(np.sum((w*(g-a*vtr)**2)[near])) if vtr is not None else loc
        ax=g.reshape(n,n)[:,0]; wl=g.reshape(n,n)[0,:]
        i1=np.argmin(np.abs(c-1.0)); i3=np.argmin(np.abs(c-3.0))
        print(f"{'content c/m at wall y=0.3,1,3: '+' '.join('%8.4f'%(1+np.pi/2*np.cos(np.pi*min(psi[0,i],1)/2)*wl[i]) for i in (np.argmin(np.abs(c-0.3)),i1,i3)) if forced else ''} axis g(1,0)={ax[i1]:9.5f} wall g(0,1)={wl[i1]:9.5f} g(0,3)={wl[i3]:9.5f} ",end='')
        print(f"t={it*dt:6.1f} E/E0={energy(g,p)/E0:9.5f} |g|core/|g0|={loc/L0:9.5f} |k|core={lk/L0:9.5f} transl={a:9.5f} rest={rest/L0:9.5f}",flush=True)
    sg=spl(g.reshape(n,n),px,py); ss=spl(s.reshape(n,n),px,py)
    gb=sg.ev(Xb,Yb); sb=ss.ev(Xb,Yb); gb[inflow]=0; sb[inflow]=0
    gn=gb+dt*sb; pn=P(gn); sn=src(pn)
    gn=gb+dt/2*(sb+sn); p=P(gn); s=src(p); g=gn
