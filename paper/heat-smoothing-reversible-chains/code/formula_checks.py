# Curated by Paata Ivanisvili
# numerical sanity checks of formulas in the paper (nothing in the proofs depends on this file)
import numpy as np
rng=np.random.default_rng(5)
# Lemma 4.1
w=0
for it in range(3000):
    L=rng.integers(1,7); m=1+rng.exponential(size=L)+1j*rng.normal(size=L)*3; c=rng.normal(size=L)+1j*rng.normal(size=L)
    if it%2: # near extremal: make u flat at 0
        V=np.vander(-m*.1,L,increasing=True).T; c=np.linalg.lstsq(V,np.eye(L)[:,0].astype(complex),rcond=None)[0]
    t=rng.uniform(.1,12); s=np.linspace(0,t,400); u=abs((c[:,None]*np.exp(-m[:,None]*s)).sum(0)); w=max(w,u[-1]/(8.**L*np.exp(-(L+1)/(2*L)*t)*u.max()))
print('Lemma 4.1: largest quotient %.3f'%w)
# Section 4.4 : function Psi, coefficients b_j, limit O_inf
from math import pi,log,atan
for p,l in ((4,40.),(4,160.),(8,80.),(3,80.)):
    h=(p-2)/(4*p); modd=np.arange(1,int(60*l),2); H=lambda w:h*l/pi*(pi/2-4/pi*(w[:,None]**modd/modd**2).sum(1))
    j0=max(1,round(2*h/pi*log(2*l/pi)*l/pi)); V=pi*j0/l; G0=H(np.array([np.exp(-pi/l)+0j]))[0]
    s=np.linspace(-l,l,1601); Psi=np.exp(1j*V*s+H(np.exp(1j*pi*(s+1j)/l))-G0); g=(abs(Psi)/np.exp(h*abs(s))).max()
    K=4096; th=2*pi*np.arange(K)/K; cm=np.fft.fft(np.exp(H(np.exp(1j*th)*np.exp(-pi/l))))/K  # coefficients of exp H(e^{-pi/l} w) = c_m e^{-pi m/l}
    b=(cm*np.exp(-G0)); mm=np.arange(0,int(8*l)); O=sum(b[m].real*np.sin(pi*(j0+m)/l*s) for m in mm); e1=abs(O-Psi.imag).max()
    q=max(abs(b[m])/np.exp(h*l-pi*m/l) for m in mm if m<2*l); ss=np.linspace(0,2,41); I1=np.array([np.trapezoid(np.arctan(np.linspace(0,x,400)),np.linspace(0,x,400)) for x in ss]); I2=np.array([np.trapezoid(np.log1p(np.linspace(0,x,400)**2),np.linspace(0,x,400)) for x in ss])
    Oi=np.exp(2*h/pi*I1)*np.sin(h/pi*I2); P2=np.exp(1j*V*ss+H(np.exp(1j*pi*(ss+1j)/l))-G0).imag
    print('p=%d l=%d V=%.3f |Psi|/e^{h|s|}<=%.4f  sine series error %.1e  imag part of b %.1e  |b_j|/bound<=%.3f  |O-O_inf|<=%.3f (max O_inf %.3f)'%(p,l,V,g,e1,abs(b[mm].imag).max(),q,abs(P2-Oi).max(),Oi.max()))
# Theorem 7.4 (one variable) and Proposition 7.3
# (Theorem 7.4: see gauss_check.py)
x,wq=np.polynomial.hermite_e.hermegauss(150); wq/=wq.sum(); from numpy.polynomial.hermite_e import hermeval
worst=9; w3=9
for it in range(4000):
    n=rng.integers(1,9); c=rng.normal(size=n+1)*rng.choice([0,1],size=n+1,p=[.4,.6]); c[-1]=1; c/=np.sqrt([float(np.prod(np.arange(1,k+1))) for k in range(n+1)]); p=rng.choice([2.5,3,4,6]); f=hermeval(x,c); Nf=hermeval(x,c*np.arange(n+1)); I=(wq*abs(f)**(p-2)*f*Nf).sum()/(wq*abs(f)**p).sum(); t=rng.choice([.05,.2,.5,1,2,4]); g=hermeval(x,c*np.exp(-t*np.arange(n+1))); r=((wq*abs(g)**p).sum()/(wq*abs(f)**p).sum())**(1/p)
    worst=min(worst,np.log(r)+p/4*I*np.log(1+2*(p-1)/p*(np.exp(2*t)-1)))
    k=rng.integers(2,7); W=rng.exponential(size=(k,k))**3; W=np.triu(W,1); W+=W.T; pi_=rng.exponential(size=k)+.01; S=np.diag(1/np.sqrt(pi_)) @ (np.diag(W.sum(1))-W) @ np.diag(1/np.sqrt(pi_)); ev,U=np.linalg.eigh(S); p=rng.uniform(1.05,9); f=rng.exponential(size=k)**3; N=np.diag(1/np.sqrt(pi_)) @ S @ np.diag(np.sqrt(pi_)); I=(pi_*f**(p-1)*(N @ f)).sum()/(pi_*f**p).sum(); t=rng.exponential(); Pt=np.diag(1/np.sqrt(pi_)) @ U @ np.diag(np.exp(-t*ev)) @ U.T @ np.diag(np.sqrt(pi_)); g=Pt @ f; w3=min(w3,np.log((pi_*g**p).sum()/(pi_*f**p).sum())/p+p*p/(4*(p-1))*t*I)
print('Theorem 7.4: least value of log quotient %.2e (>=0); Proposition 7.3: %.2e (>=0)'%(worst,w3))
