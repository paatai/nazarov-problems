# Curated by Paata Ivanisvili
# Version 2 of the paper: numerical checks of single formulas (evidence only).
import numpy as np
from numpy.fft import fft,ifft,fftfreq
rng=np.random.default_rng(1)
L=200.0; n=2**19; h=2*L/n; x=(np.arange(n)-n//2+0.5)*h
xi=fftfreq(n,d=h); D=2*np.pi*np.abs(xi)
absD=lambda f: np.real(ifft(D*fft(f)))
H=lambda f: np.real(ifft(-1j*np.sign(xi)*fft(f)))
bump=lambda c,w: np.where(np.abs(x-c)<w,np.exp(1-1/np.maximum(1e-300,1-((x-c)/w)**2*(np.abs(x-c)<w))),0.)
# (4.9) commutator
ph=bump(0.7,1.3)+0.5*bump(-2,.4)
print('commutator |D|(x phi)-x|D|phi-H phi: max', np.max(np.abs(absD(x*ph)-x*absD(ph)-H(ph))[np.abs(x)<20]))
# Lemma 6.2: Phi with a smooth cut-off
def smooth(t):
    a=np.where(t>0,np.exp(-1/np.maximum(t,1e-300)),0.); b=np.where(t<1,np.exp(-1/np.maximum(1-t,1e-300)),0.); return a/(a+b)
chi=smooth(2-np.abs(x)); 
worst=0
for _ in range(60):
    c=rng.uniform(-6,6); w=10**rng.uniform(-1.3,1)
    p=bump(c,w); d=absD(p)
    # int Phi |D|phi, log singularity integrated by exact cell averages near 0
    lg=np.log(4/np.abs(x)); near=np.abs(x)<3*h
    F=lambda t: t*np.log(4/np.abs(t))+t
    lg[near]=(F(x[near]+h/2)-F(x[near]-h/2))/h if False else lg[near]
    I=np.sum(chi*lg*d)*h; p0=np.exp(1-1/(1-(c/w)**2)) if abs(c)<w else 0.
    q=np.sum(p/(1+x*x))*h
    worst=max(worst,abs(I-np.pi*p0)/q)
print('Lemma 6.2: largest constant', worst)
# (4.3) for odd functions
for _ in range(5):
    g=np.zeros(n)
    for i in range(6):
        c=np.exp(rng.uniform(-1,3)); g+=rng.uniform(0,1)*(bump(c,c*rng.uniform(.05,.9))-bump(-c,c*rng.uniform(.05,.9))*0)
    g=np.where(x>0,g,-g[::-1]); E=2*np.pi*np.sum(g*absD(g))*h
    print('4 int g^2/x / E(g) =', 4*np.sum((g**2/x)[x>0])*h/E, end='; ')
print()
# (7.1)
for B in (1,2,4,6):
    m=np.minimum(B,np.maximum(0,-np.log(np.abs(x)))); print('E(m_B)/B, B=',B, 2*np.pi*np.sum(m*absD(m))*h/B)
from scipy.integrate import quad
for B in (1,2,4,6): print('bound', 8*quad(lambda s: np.log(1/s)**2*(B+np.log(1/s))/(1-s)**2,0,1)[0]/B, end=' ')
print()
# E(v)<infty for v=loglog(1/|x|), and the weight 1/x near [1,2]: bounded partial energies
for k in (15,17,19):
    nn=2**k; hh=8/nn; y=(np.arange(nn)-nn//2+.5)*hh; v=np.where(np.abs(y)<1/np.e,np.log(np.maximum(1e-9,np.log(1/np.abs(y)))),0.); v=np.maximum(v,0)
    DD=2*np.pi*np.abs(fftfreq(nn,d=hh)); print('E(loglog), n=2^',k, 2*np.pi*np.sum(v*np.real(ifft(DD*fft(v))))*hh)
