# Numerical checks for paper audit 1 (evidence only; no proof uses them).
import numpy as np
from numpy import pi
rng=np.random.default_rng(1)
# --- entropy inequality for mixtures of Gaussians-like bumps with explicit potentials
# bump density rho(r)=(m/(pi s^2)) (1-(r/s)^2)^2*3 on r<s : mass function M(t)=1-(1-t^2)^3
def mk(n):
    c=rng.uniform(-1,1,n)+1j*rng.uniform(-1,1,n); s=rng.uniform(0.15,0.6,n); m=rng.uniform(0.2,1,n); return c,s,m
def fields(z,c,s,m):
    f=np.zeros_like(z); U=np.zeros(z.shape); rho=np.zeros(z.shape)
    for a,b,q in zip(c,s,m):
        w=z-a; r2=np.abs(w)**2/b**2; ins=r2<1
        M=np.where(ins,1-(1-np.minimum(r2,1))**3,1.0)
        f+=q*np.where(ins,(3-3*r2+r2**2)/b**2*np.conj(w),1/np.where(w==0,1,w))
        rho+=q*np.where(ins,3*(1-np.minimum(r2,1))**2/(pi*b**2),0)
        # potential: U(r)=log b - int_r^b M(t/b)/t dt = log b - [3 r2/2 -3 r2^2/4 + r2^3/6]_{r}^{1}
        F=lambda x:1.5*x-0.75*x**2+x**3/6
        U+=q*np.where(ins,np.log(b)-(F(1)-F(np.minimum(r2,1))),0.5*np.log(np.maximum(np.abs(w)**2,1e-300)))
    return f,U,rho
for k in range(4):
    c,s,m=mk(rng.integers(1,6))
    L=1.7;N=2400;x=(np.arange(N)+.5)/N*2*L-L;X,Y=np.meshgrid(x,x);z=X+1j*Y;h=(2*L/N)**2
    f,U,rho=fields(z,c,s,m); mt=m.sum()
    lhs=(rho*np.log(np.maximum(np.abs(f),1e-300))).sum()*h
    rhs=mt*np.log(mt)-mt-U.min()
    print('entropy n=%d mass err %.1e lhs %.5f rhs %.5f diff %.5f'%(len(m),rho.sum()*h-mt,lhs,rhs,lhs-rhs))

# ---- part 2: signs and constants
# checks: (a) principal value and Gauss formula for the arcsine measure, (b) blow-up constants V_+-V_-=2 pi g n for a tilted segment,
# (c) smearing with delta=0: C nu_0 continuous extension on K for a complex measure (finite atoms near K), (d) (2.8)
import numpy as np
from numpy import pi
# (a)
def C0(z): 
    s=np.sqrt(z-1)*np.sqrt(z+1); return 1/s
x=0.3
for eps in (1e-1,1e-2,1e-3):
    th=(np.arange(200000)+.5)/200000*2*pi
    v=C0(x+eps*np.exp(1j*th))
    print('arcsine eps',eps,'mean',np.round(v.mean(),6),' gauss',np.round((eps*(v*np.exp(1j*th)).mean()).real,8),' exact',
      np.round((np.arcsin(x+eps)-np.arcsin(x-eps))/pi,8))
# (b) uniform length measure on tilted segment through 0, tau=e^{i a}: C mu(z)=conj(tau)*log((u+1)/(u-1)), z=tau*u
a=0.7;tau=np.exp(1j*a);n=1j*tau
for r in (1e-2,1e-4):
    zp=r*n; zm=-r*n
    f=lambda z:np.conj(tau)*np.log((z/tau+1)/(z/tau-1))
    Vp=np.conj(f(zp));Vm=np.conj(f(zm))
    print('blow-up V+ /(pi n)',np.round(Vp/(pi*n),5),' V- /(pi n)',np.round(Vm/(pi*n),5),' (V+-V-)/(2 pi n)',np.round((Vp-Vm)/(2*pi*n),5))
# (d) (2.8): formula C_r nu(z) = mean_{B(z,r)} C nu - r^-2 int_{B(z,r)} conj(z-w) d nu(w), atoms
rng=np.random.default_rng(3)
w=rng.normal(size=6)*.7+1j*rng.normal(size=6)*.7; c=rng.normal(size=6)+1j*rng.normal(size=6); z=0.1+.2j; r=0.9
def mean_inv(z,r,w): 
    d=z-w; return np.where(abs(d)>r,1/d,np.conj(d)/r**2)
lhs=(c[abs(w-z)>r]/(z-w[abs(w-z)>r])).sum()
rhs=(c*mean_inv(z,r,w)).sum()-(c*np.conj(z-w))[abs(w-z)<=r].sum()/r**2
# check mean_inv by quadrature
R=(np.arange(1500)+.5)/1500*r; T=(np.arange(1500)+.5)/1500*2*pi; RR,TT=np.meshgrid(R,T); Z=z+RR*np.exp(1j*TT)
q=[((1/(Z-ww))*RR).sum()*(r/1500)*(2*pi/1500)/(pi*r*r) for ww in w]
print('(2.8) diff',abs(lhs-rhs),' quadrature err of the kernel mean',np.round(max(abs(np.array(q)-mean_inv(z,r,w))),4))
