# Curated by Paata Ivanisvili
# Semi-one-sided analogue (time condition on the whole line, frequency tail on (-inf,-b)): rate pi^2.
# F(x)=(sin(pi x)/(pi x))^2, F^ supported in [-1,1]; f = F * H * e^{-2 pi i b x}, H outer in the upper half-plane with |H|=1 on (-a/2,a/2),
# |H|=e^{-M} outside, M=pi^2 a b/2.  Expect f^=0 on (-inf,-b-1), f close to F.
import numpy as np
def F(x): return np.sinc(x)**2
for a,b in ((12.0,1.0),(24.0,2.0),(48.0,3.0)):
    M=np.pi**2*a*b/2; h=a/2
    n=4_000_001
    # substitution x = h*tanh(s): log((h+x)/(h-x)) = 2 s, so the phase is (M/pi)*2s - 2 pi b x
    s=np.linspace(-12,12,n); x=h*np.tanh(s); w=h/np.cosh(s)**2*(s[1]-s[0])
    f=F(x)*np.exp(1j*(2*M/np.pi*s-2*np.pi*b*x))
    ft=lambda xi: np.sum(f*np.exp(-2j*np.pi*x*xi)*w)
    out=[abs(ft(xi)) for xi in (-b-1.02,-b-1.2,-b-1.7,-b-3,-b-6)]
    ins=[abs(ft(xi)) for xi in (-b,-0.5*b,0.0)]
    d=np.sqrt(np.sum(np.abs(f-F(x))**2*w))
    print('a=%g b=%g M=%.1f  |f^| at xi<-b-1: %s   inside: %s   ||f-F||=%.4f (||F||=%.4f)  mass outside (-a/2,a/2): e^{-%.1f}*%.1e'%(a,b,M,' '.join('%.1e'%v for v in out),' '.join('%.3g'%v for v in ins),d,np.sqrt(2/3),2*M,2*np.trapezoid(F(np.linspace(h,h+400,400001))**2,np.linspace(h,h+400,400001))))
