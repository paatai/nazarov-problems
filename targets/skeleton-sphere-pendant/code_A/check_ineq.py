# Curated by Paata Ivanisvili
# Sanity check (floating point, not used in the proof) of the spherical inequality
#   |int_D (1/eta + conj eta) rho dA| < 2 int_D rho dA,  rho = |psi'|^2/(1+|psi|^2)^2, area fraction lambda <= 1/2,
# and of the quantitative form 2 lambda - |M|/pi >= delta(P) = 2 - sqrt(1-2P) - sqrt((1+P)/(1-P)).
import numpy as np, time
rng=np.random.default_rng(0)
nt=2048; E=np.exp(2j*np.pi*np.arange(nt)/nt)
def outer_data(c):
    """lambda, M/pi, P from the coefficients of f = q(1,psi), |q|^2 (1+|psi|^2) = 1 on the circle."""
    b=np.polynomial.polynomial.polyval(E,c)
    u=-0.5*np.log1p(np.abs(b)**2); h=np.fft.fft(u)/nt
    g=np.zeros(nt,complex); g[0]=h[0]; g[1:nt//2]=2*h[1:nt//2]
    q=np.exp(np.fft.ifft(g)*nt)
    F=np.array([np.fft.fft(q)/nt,np.fft.fft(q*b)/nt])[:,:nt//2]
    n=np.arange(nt//2); s=np.sum(np.abs(F)**2,axis=0)
    lam=np.sum(n*s); T=np.sum(n[:-1]*np.sum(F[:,1:]*np.conj(F[:,:-1]),axis=0))
    beta=np.sum(F[:,1]*np.conj(F[:,0]))/s[0]
    # (1/pi) int (1/eta + conj eta) rho dA = 2T - beta (complex form, see the report)
    return lam,2*T-beta,1-s[0]
def direct(c,nr=200,na=512):
    x,w=np.polynomial.legendre.leggauss(nr); r=(x+1)/2; wr=w/2; t=2*np.pi*np.arange(na)/na
    Z=r[:,None]*np.exp(1j*t)[None,:]; W=(wr*r)[:,None]*2*np.pi/na
    p=np.polynomial.polynomial.polyval(Z,c); dp=np.polynomial.polynomial.polyval(Z,np.arange(1,len(c))*c[1:])
    rho=np.abs(dp)**2/(1+np.abs(p)**2)**2
    return np.sum(rho*W)/np.pi, np.sum((1/Z+np.conj(Z))*rho*W)/np.pi
def delta(P): return 2-np.sqrt(1-2*P)-np.sqrt((1+P)/(1-P))
for k in range(3):
    c=(rng.normal(size=5)+1j*rng.normal(size=5))*0.4
    print('formula',outer_data(c)[:2],'direct',direct(c))
t0=time.time(); worst=0; gap=9; cnt=0; info=None
while time.time()-t0<60:
    d=rng.integers(1,9)
    if rng.random()<0.5: c=(rng.normal(size=d+1)+1j*rng.normal(size=d+1))*np.exp(rng.normal(size=d+1))
    else:
        y=rng.uniform(0.3,0.97); n=np.arange(1,60); c=np.concatenate([[rng.normal()*rng.integers(0,2)],(y**n)*n**rng.uniform(-1,1.5)*(1+0.2*rng.normal(size=59))]).astype(complex)
    target=rng.uniform(0.02,0.5) if rng.random()<0.5 else 0.5
    ss=np.exp(np.linspace(-7,5,25)); v=[outer_data(c*s)[0] for s in ss]
    k=[i for i in range(len(v)) if v[i]>target]
    if not k or k[0]==0: continue
    a,b=ss[k[0]-1],ss[k[0]]
    for _ in range(20):
        m=(a+b)/2
        if outer_data(c*m)[0]>target: b=m
        else: a=m
    lam,M,P=outer_data(c*a)
    if not (0<lam<=0.5): continue
    cnt+=1; q=2*lam-abs(M); gap=min(gap,q-delta(P))
    if abs(M)/(2*lam)>worst: worst=abs(M)/(2*lam); info=(lam,P,q,delta(P))
print('samples',cnt,'max |M|/(2 pi lambda)',worst,'at (lambda,P,q,delta)',info,'min(q-delta(P))',gap)
