# Curated by Paata Ivanisvili
"""Lemma 6.2 with a constant, (4.2), (4.9), (7.1), E(k_j)=O(j^-2), and the energy of v=log log(1/|x|)."""
import numpy as np
trap=getattr(np,'trapezoid',None) or np.trapz
psi=lambda t: np.where(t>0,np.exp(-1/np.where(t>0,t,1)),0.)
chi=lambda x: psi(2-np.abs(x))/(psi(2-np.abs(x))+psi(np.abs(x)-1))
Phi=lambda x: chi(x)*np.log(4/np.abs(x))
# Lemma 6.2 with phi=P_a(.-b): |D|P_a=(a^2-x^2)/(pi (x^2+a^2)^2), int P_a(x-b)/(1+x^2)dx=(1+a)/(b^2+(1+a)^2)
best=(0,);
for a in (.01,.03,.1,.3,1.,3.,10.):
    for b in (0,.05,.2,.5,1,1.3,1.5,1.7,2,2.5,4,8,20):
        y=np.unique(np.r_[np.geomspace(1e-9,2,6001),np.clip(b+a*np.sinh(np.linspace(-9,9,8001)),1e-9,2)]); y=y[(y>0)&(y<=2)]
        D=lambda z:(a*a-z*z)/(np.pi*(z*z+a*a)**2)
        val=trap(Phi(y)*(D(y-b)+D(y+b)),y)-a/(b*b+a*a)
        q=abs(val)*(b*b+(1+a)**2)/(1+a)
        if q>best[0]: best=(q,a,b,val)
print('Lemma 6.2: largest quotient |int Phi |D|phi - pi phi(0)|/int phi/(1+x^2) =%.3f at a=%.2f b=%.2f'%best[:3])
# (4.2)
for e,x in ((.3,.2),(1.,2.),(.1,5.)):
    z=np.geomspace(1e-8,1e6,400001); P=lambda s:e/(np.pi*(s*s+e*e)); print('(4.2) eps=%.1f x=%.1f: %.7f  %.7f'%(e,x,trap((P(x-z)-P(x+z))/z,z),x/(x*x+e*e)))
# (4.9) on the Fourier side, phi=x^2 exp(-x^2)
N=2**14; L=80.; x=(np.arange(N)-N/2)*L/N; k=np.fft.fftfreq(N,L/N); ph=(1+x**2)*np.exp(-x**2)
F=lambda g,mu: np.real(np.fft.ifft(np.fft.fft(g)*mu))
aD=2*np.pi*np.abs(k); H=-1j*np.sign(k)
i=np.abs(x)<4; print('(4.9): max difference on |x|<4: %.1e (periodization error of order 1/L^2)'%np.max(np.abs(F(x*ph,aD)-x*F(ph,aD)-F(ph,H))[i]))
# (7.1): exact bound 8(B pi^2/3+6 zeta(3)); energy by FFT, E(g)=2 pi int 2 pi |xi| |g^|^2
def E(f,L=16.,N=2**20):
    x=(np.arange(N)-N/2+.5)*L/N; g=f(x); G=np.fft.rfft(g)*(L/N); xi=np.arange(len(G))/L
    return 2*np.pi*2*np.sum(2*np.pi*xi*np.abs(G)**2)/L
lp=lambda z: np.maximum(np.log(np.maximum(z,1e-300)),0)
for B in (1,2,4,8): print('(7.1): B=%d  E(m_B)=%.2f  E/B=%.2f  bound of the proof %.1f'%(B,E(lambda z:np.minimum(B,lp(1/np.abs(z)))),E(lambda z:np.minimum(B,lp(1/np.abs(z))))/B,8*(B*np.pi**2/3+6*1.2020569)))
for j in (4,8,16,24,32): print('E(k_j) j^2: j=%d  %.1f'%(j,j*j*E(lambda y:np.where((y>1.25)&(y<1.75),4*j**-1.5*np.minimum(j/4,lp(1/np.maximum(np.abs(4*y-6),1e-300)))/np.maximum(y,1e-9),0.))))
# v=log log(1/|x|): inner integral of the energy, substitution x=e^-p
for s in (.9,.5,.1,.01):
    l=np.log(1/s); p=np.r_[np.linspace(-l+1e-12,1,200001),1+np.geomspace(1e-9,1e8,400001)]
    v=lambda p: np.where(p>1,np.log(np.maximum(p,1)),0.)
    print('energy of loglog: s=%.2f inner integral %.4f <= log^2+log^3=%.4f'%(s,trap((v(p+l)-v(p))**2,p),l*l+l**3))
print('so E(v)<=8(pi^2/3+6 zeta(3))=%.1f'%(8*(np.pi**2/3+6*1.2020569)))
