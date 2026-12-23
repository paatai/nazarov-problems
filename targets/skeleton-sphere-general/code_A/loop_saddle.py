# Curated by Paata Ivanisvili
# Floating-point check (not used in the proof) of the equatorial example: N = 2n+1 points, loop saddle at -1.
import numpy as np
from numpy.polynomial import polynomial as P, legendre as L
def example(n,eps):
    c=np.zeros(n+1); c[n%2::2]=[2*k+1 for k in range(n%2,n+1,2)]
    K=L.leg2poly(c); Fp=P.polymul(K,K); Fp=P.polyadd(Fp,[eps]); F=P.polyint(Fp)          # F' = K^2+eps, F(0)=0, odd
    # T(c) with F(x)=x T(1-2x^2): substitute x^2=(1-c)/2
    G=F[1::2]                                    # F(x)/x = sum G_j (x^2)^j
    T=np.zeros(1); w=np.array([.5,-.5]); pw=np.array([1.])
    for g in G: T=P.polyadd(T,g*pw); pw=P.polymul(pw,w)
    r=P.polyroots(T)                             # roots in c = (z+1/z)/2
    b=[]
    for c0 in r:
        z=c0+np.sqrt(c0*c0-1+0j); z=z if abs(z)<1 else 1/z; b.append(z)
    return np.array(b),P.polyval(1,Fp)/P.polyval(1,F)
for n in (5,6,7,8):
    b,ratio=example(n,1e-2); A=np.concatenate([[1],b,1/np.conj(b)]); N=2*n+1
    th=np.linspace(1e-4,np.pi-1e-4,4000); z=np.exp(1j*th)
    dU=np.array([np.imag(-np.sum(w/(w-A))) for w in z])      # d/dtheta sum log|w-a| = Re(i w/(w-a)) = -Im(w/(w-a))
    h=1e-4; f=lambda w:np.sum(np.log(np.abs(w-A)))-N/2*np.log(1+abs(w)**2)
    Unn=(f(-1-h)-2*f(-1)+f(-1+h))/h**2; Utt=(f(-np.exp(1j*h))-2*f(-1)+f(-np.exp(-1j*h)))/h**2
    print('n',n,'N',N,'|beta|<1:',np.all(np.abs(b)<1),'min dU/dtheta/sin %.4f'%np.min(dU/np.sin(th)),"F'(1)/F(1) %.3f > %d ?"%(ratio,4*n+2),'U_rr(-1) %.4f'%Unn,'U_tt %.4f'%Utt,'max |radial gradient| on circle %.1e'%max(abs(np.real(np.sum(w/(w-A)))-N/2) for w in z[::50]))
