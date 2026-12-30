# Curated by Paata Ivanisvili
# N203, paper audit 1: formula (5.10) for m = 1, 2 by quadrature on the bent contour, bound (a) and (c); and Lemma 6.3 for random products.
import numpy as np
rng=np.random.default_rng(4); rho=1/2.002
def dnu(u,t,b,sig):
    m=len(t); Om=sum(u[r]+t[r] for r in range(m)); v=[b+1j*u[r] for r in range(m-1)]+[-m*b-rho*np.abs(Om)+1j*u[m-1]]
    return Om,(sig/np.sqrt(2*np.pi))**m*np.exp(sig**2/2*sum(z*z for z in v))*(1+1j*rho*np.sign(Om))
e1=e2=0
for tr in range(40):
    sig=10**rng.uniform(.3,1.2); b=rng.uniform(.01,.3)/sig; j=int(rng.integers(-12,13)); t=[rng.uniform(-b,b)]
    L=60/sig/np.sqrt(1-4*rho**2+.75)*3; g=np.concatenate([np.linspace(-L,-t[0],200001),np.linspace(-t[0],L,200001)])   # kink at Omega=0
    Om,w=dnu([g],t,b,sig); s=b+rho*np.abs(Om); f=np.exp((-s+1j*Om)*j)*w; w0=w.copy(); val=np.trapezoid(f[:200001],g[:200001])+np.trapezoid(f[200001:],g[200001:])
    e1=max(e1,abs(val-np.exp(-j*j/(2*sig**2)+1j*t[0]*j)))
for tr in range(6):
    sig=rng.uniform(2,6); b=.1/sig; t=[rng.uniform(-2,2)]; t.append(-t[0]+rng.uniform(-b,b)); j=np.sort(rng.integers(-6,7,2)); L=9/sig*3
    N=1801; u1=np.linspace(-L,L,N); tot=0
    x=(np.arange(N)-N//2)*(2*L/(N-1))                      # u2 = -u1-t1-t2 + x, so the kink is at x=0 (a grid point)
    U1,X=np.meshgrid(u1,x,indexing='ij'); U2=X-U1-t[0]-t[1]; Om,w=dnu([U1,U2],t,b,sig); s=b+rho*np.abs(Om)
    z1=np.exp(-b-1j*(U1+t[0])); f=np.exp((-s+1j*Om)*j[1])*z1**(j[1]-j[0])*w; f[:,N//2]=.5*(f[:,N//2-1]+f[:,N//2+1])
    val=np.trapezoid(np.trapezoid(f,x,axis=1),u1); e2=max(e2,abs(val-np.exp(-(j[0]**2+j[1]**2)/(2*sig**2)+1j*(t[0]*j[0]+t[1]*j[1]))))
print('(5.10): max error m=1: %.1e, m=2: %.1e'%(e1,e2))
worst=9
for tr in range(200000):
    gam=10**rng.uniform(-6,np.log10(1/3)); Dp=int(rng.integers(1,65)); D=int(rng.integers(Dp,4*Dp+1)); ph=rng.choice([-1,1],Dp)*10**rng.uniform(-5,1,Dp)
    if rng.random()<.5: ph=abs(ph)
    a=gam*np.minimum(abs(ph),D*ph**2)*(1+(rng.random(Dp)<.3)*rng.random(Dp)); Z=np.exp((-a+1j*ph).sum()); worst=min(worst,((1+Z)/(1-Z)).real/gam)
print('Lemma 6.3: min of Re((1+Z)/(1-Z))/gamma = %.3f (>= 0.09)'%worst)
