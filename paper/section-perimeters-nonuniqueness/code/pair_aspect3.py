# Curated by Paata Ivanisvili
# Numerical example of Section 11.2 (not used in the proofs).
# K_1 = {sqrt(rho^2+a^2) + sqrt(z^2/9+a^2) <= a+sqrt(1+a^2)} (smoothed double cone, aspect ratio 3), K_2 = K_1 with a perturbation of fourfold symmetry,
# equal perimeters of all central sections.  Part 1: the parameter a_0 at which the mode-4 block of the linearization is singular.  Part 2: Newton iteration.
# Usage: python3 pair_aspect3.py [amplitude] [maximal degree] [largest mode divided by 4]; the stored output belongs to the default values 0.003 60 5.
import sys,time
import numpy as np
from scipy.special import lpmv, gammaln, eval_legendre
gl,gw=np.polynomial.legendre.leggauss(24)
def lnorm(l,j): return np.exp(0.5*(np.log((2*l+1)/2)+gammaln(l-j+1)-gammaln(l+j+1)))
class Op:
    def __init__(s,j,L,ns=None):
        s.j=j; s.ls=np.arange(j+(j%2),L+1,2); s.n=lnorm(s.ls,j); ns=ns or L//2+20
        x,w=np.polynomial.legendre.leggauss(2*ns); m=x>0; s.s=x[m]; s.ws=2*w[m]
        s.lam=2*np.pi*np.array([eval_legendre(l,0.0) for l in s.ls])
        s.B=np.array([s.n[i]*lpmv(j,l,s.s) for i,l in enumerate(s.ls)])
    def mat(s,rho,c,full=False):
        T=np.zeros((len(s.s),len(s.ls)))
        for i,si in enumerate(s.s):
            r=np.sqrt(1-si*si); ell=np.sqrt((c*r)**2+si**2)
            q=max(ell,1/ell)
            if ell>=1: br=np.unique(np.clip([0,.7/ell,2/ell,5/ell,15/ell,40/ell,.5,1.,np.pi/2],0,np.pi/2))
            else: br=np.pi/2-np.unique(np.clip([0,.7*ell,2*ell,5*ell,15*ell,.5,1.,np.pi/2],0,np.pi/2))[::-1]
            l=np.diff(br)/2; t=((br[1:]+br[:-1])/2)[:,None]+l[:,None]*gl; w=(l[:,None]*gw).ravel(); t=t.ravel()
            ct,st=np.cos(t),np.sin(t); y=r*ct; R,R1,R2=rho(y)
            Rt=-r*st*R1; Rtt=-r*ct*R1+(r*st)**2*R2
            Xp=Rt*ct-R*st; Zp=Rt*st+R*ct
            W=ell*(R*R+2*Rt*Rt-R*Rtt)*R*R/((ell*Xp)**2+Zp**2)**1.5
            cc=np.clip(si*ct/np.sqrt(1-y*y),-1,1); Tj=np.cos(s.j*np.arccos(cc))
            P=np.array([s.n[k]*lpmv(s.j,l_,y) for k,l_ in enumerate(s.ls)])
            T[i]=4*(P@(W*Tj*w))
        M=(s.B*s.ws)@T*(1.0 if s.j%2==0 else -1.0)
        return M/s.lam[:,None]

def cone(a):
    h=a+np.sqrt(1+a*a); D=h*h-4*a*a
    def f(y):
        q=2*y*y-1; S=np.sqrt(h*h-q*q*D); Sq=-q*D/S; Sqq=-D*h*h/S**3
        u=h*D/(h+S); uq=-h*D*Sq/(h+S)**2; uqq=-h*D*(Sqq/(h+S)**2-2*Sq**2/(h+S)**3)
        uy=uq*4*y; uyy=uqq*16*y*y+uq*4
        R=np.sqrt(u); R1=uy/(2*R); R2=uyy/(2*R)-uy**2/(4*R**3)
        return R,R1,R2
    return f

t0=time.time(); c=3.0
from scipy.optimize import brentq
O=Op(4,90)
def lowest(a):
    ev=np.linalg.eigvals(O.mat(cone(a),c)); r=ev[abs(ev.imag)<1e-9].real; return r[np.argmin(abs(r))]
print("lowest eigenvalue of the mode-4 block (degree <= 90) at a=.12,.15,.2,.25:",[round(float(lowest(a)),6) for a in (.12,.15,.2,.25)])
a0=brentq(lowest,0.12,0.29,xtol=1e-10); U,Sv,Vt=np.linalg.svd(O.mat(cone(a0),c)); ker=Vt[-1]
print("a_0 = %.8f ; two smallest singular values %.1e, %.3f"%(a0,Sv[-1],Sv[-2]))
eps=float(sys.argv[1]) if len(sys.argv)>1 else 0.003
Lm=int(sys.argv[2]) if len(sys.argv)>2 else 60; KM=int(sys.argv[3]) if len(sys.argv)>3 else 5
nt=512; ns=Lm//2+8; nch=2*KM+2
idx=[(4*k,l) for k in range(KM+1) for l in range(4*k,Lm+1,2)]
x,w=np.polynomial.legendre.leggauss(2*ns); s=x[x>0]; ws=2*w[x>0]
ch=(np.arange(nch)+0.5)*(np.pi/4)/nch
t=np.arange(nt)*2*np.pi/nt; ct,st=np.cos(t),np.sin(t)
def dt(f): F=np.fft.rfft(f,axis=-1); k=np.arange(F.shape[-1]); k=np.where(k==nt//2,0,k); return np.fft.irfft(1j*k*F,n=nt,axis=-1)
S,CH=np.meshgrid(s,ch,indexing='ij'); S=S.ravel();CH=CH.ravel(); WS=(ws[:,None]*np.ones(nch)/nch).ravel()
r=np.sqrt(1-S*S); ell=np.sqrt((c*r)**2+S**2)
# top point theta0=(-S cos ch, -S sin ch, r), side k = (sin ch,-cos ch,0) (orthonormal, both orthogonal to u=(r cos ch, r sin ch, S))
Xh=-S[:,None]*np.cos(CH)[:,None]*ct+np.sin(CH)[:,None]*st; Yh=-S[:,None]*np.sin(CH)[:,None]*ct-np.cos(CH)[:,None]*st; Zh=r[:,None]*ct
phi=np.arctan2(Yh,Xh)
Bas=np.empty((len(idx),len(S),nt),dtype=np.float32 if False else float)
for i,(j,l) in enumerate(idx): Bas[i]=lnorm(l,j)*lpmv(j,l,Zh)*np.cos(j*phi)
Out=np.array([lnorm(l,j)*lpmv(j,l,S)*np.cos(j*CH)*(1 if j==0 else 2) for (j,l) in idx])*WS
print("setup %.0fs, unknowns %d, directions %d"%(time.time()-t0,len(idx),len(S)),flush=True)
def per(a,co,grad=False):
    R=cone(a)(Zh)[0]*(1+np.tensordot(co,Bas,1)) if co is not None else cone(a)(Zh)[0]
    X=R*ct; Z=R*st; Xp=dt(X); Zp=dt(Z); q=np.sqrt((ell[:,None]*Xp)**2+Zp**2); P=q.mean(1)*2*np.pi/ell
    if not grad: return P
    R0=cone(a)(Zh)[0]; J=np.empty((len(S),len(idx)))
    A=-dt(ell[:,None]**2*Xp/q); B=-dt(Zp/q); G=(A*ct+B*st)*R0
    for i in range(len(idx)): J[:,i]=(G*Bas[i]).mean(1)*2*np.pi/ell
    return P,J
h0=np.zeros(len(idx))
for i,(j,l) in enumerate(idx):
    if j==4 and (l-4)//2<len(ker): h0[i]=ker[(l-4)//2]
sup=np.abs(np.tensordot(h0,Bas,1)).max(); h0/=sup; nrm=h0@h0
def F(z):
    co=z[:-1]; a=z[-1]; return np.append(Out@(per(a,co)-per(a,None)),(h0@co)/nrm-eps)
z=np.append(eps*h0,a0)
P,J=per(a0,z[:-1],True); da=1e-5; col=(Out@((per(a0+da,z[:-1])-per(a0+da,None))-(per(a0-da,z[:-1])-per(a0-da,None))))/(2*da)
JJ=np.zeros((len(idx)+1,len(idx)+1)); JJ[:-1,:-1]=Out@J; JJ[:-1,-1]=col; JJ[-1,:-1]=h0/nrm
print("condition number of the bordered matrix %.1e"%np.linalg.cond(JJ))
Ji=np.linalg.inv(JJ)
for it in range(12):
    f=F(z); d=per(z[-1],z[:-1])-per(z[-1],None); print("it %d  max|per_2-per_1| at collocation %.2e  projected residual %.2e  a=%.8f"%(it,abs(d*ell).max(),abs(f).max(),z[-1]),flush=True)
    if abs(f).max()<1e-13: break
    z=z-Ji@f
co=z[:-1]; h=np.tensordot(co,Bas,1); print("max|h| %.4f ; mode maxima:"%abs(h).max(),{4*k:float("%.2e"%abs(np.tensordot(np.where([j==4*k for j,l in idx],co,0),Bas,1)).max()) for k in range(KM+1)})
# curvature of the sections of K_2 (positive for all sections <=> convex)
R=cone(z[-1])(Zh)[0]*(1+h); Rt=dt(R); Rtt=dt(Rt); N=R*R+2*Rt*Rt-R*Rtt; N1=cone(z[-1])(Zh)[0]; print("min curvature numerator, K_2: %.4f"%N.min())
# independent directions
rng=np.random.default_rng(5); worst=0
def per_dir(u,a,co,n=4096):
    u=u/np.linalg.norm(u); e=np.array([0,0,1.]); th=e-u[2]*u; th/=np.linalg.norm(th); k=np.cross(u,th); tt=np.arange(n)*2*np.pi/n
    p=np.outer(np.cos(tt),th)+np.outer(np.sin(tt),k); ph=np.arctan2(p[:,1],p[:,0]); R=cone(a)(p[:,2])[0]
    if co is not None: R=R*(1+sum(co[i]*lnorm(l,j)*lpmv(j,l,np.clip(p[:,2],-1,1))*np.cos(j*ph) for i,(j,l) in enumerate(idx)))
    q=p*R[:,None]*np.array([1,1,c]); D=np.fft.irfft(1j*np.arange(n//2+1)[:,None]*np.fft.rfft(q,axis=0),n=n,axis=0); return np.sqrt((D**2).sum(1)).mean()*2*np.pi
print("independent directions u: per(K_1), per(K_2)-per(K_1), per(K_1 with first-order kernel only)-per(K_1)")
for _ in range(8):
    u=rng.normal(size=3); p1=per_dir(u,z[-1],None); p2=per_dir(u,z[-1],co); p3=per_dir(u,z[-1],eps*h0); print("   %s  %.10f  %+.2e  %+.2e"%(np.round(u/np.linalg.norm(u),3),p1,p2-p1,p3-p1))
print("%.0fs"%(time.time()-t0))

