# Curated by Paata Ivanisvili
# Numerical test of the identities (7.16) and (8.7) for k = 2, s = 2 (signs and factors), smooth omega
import numpy as np
k=2; N=256; Lb=30.0; h=Lb/N; x=(np.arange(N)-N//2)*h; X,Y=np.meshgrid(x,x,indexing='ij')
f=np.fft.fftfreq(N,Lb/N)*2*np.pi; F=np.meshgrid(f,f,indexing='ij'); R=np.sqrt(F[0]**2+F[1]**2); R0=R.copy(); R0[0,0]=1
fft=np.fft.fft2; ifft=lambda Z: np.real(np.fft.ifft2(Z))
g=lambda a,b,w,c: c*np.exp(-((X-a)**2+(Y-b)**2)/(2*w*w))
om=g(-2,0.3,0.7,1.0)+g(1.5,1.0,0.5,1.4)+g(0.4,-2,1.0,0.6)
O=fft(om)
# K = v|v|^{-k-1}: symbol -i c xi/|xi|, c = 2 pi for k = 2 (FT of 1/|x|^{1}: 2 pi/|xi|, K = -grad |x|^{-1})
c=2*np.pi
def Vhat(Oh): return [-1j*F[j]*c/R0*Oh for j in range(2)]
heat=lambda t: np.exp(-t*R**2)
def V(t): return [ifft(v) for v in Vhat(O*heat(t))]
om_t=lambda t: ifft(O*heat(t)); grad=lambda Zh:[ifft(1j*F[j]*Zh) for j in range(2)]
tau=0.35
# (8.7)
Vt=Vhat(O*heat(tau)); div=ifft(sum(1j*F[j]*Vt[j] for j in range(2)))
lhs=0.5*(om_t(tau)**2*div).sum()*h*h
V0=V(0); G2=grad(O*heat(2*tau)); first=-(om*(V0[0]*G2[0]+V0[1]*G2[1])).sum()*h*h
xs,ws=np.polynomial.legendre.leggauss(24); us=0.5*tau*(xs+1); wu=0.5*tau*ws; second=0
for u,w in zip(us,wu):
    Ou=O*heat(u); go=grad(Ou); vh=Vhat(Ou); gw=grad(O*heat(2*tau-u))
    s=0
    for j in range(2):
        dv=grad(vh[j]); s=s+(go[0]*dv[0]+go[1]*dv[1])*gw[j]
    second+=w*s.sum()*h*h
print('(8.7): left',lhs,' right',first+2*second)
E=0.0
# div V = int (q(x)-q(y))|x-y|^{-k-1} dy  >= 0 at maxima
q=om_t(tau); i=np.unravel_index(q.argmax(),q.shape); print('div V at the maximum of omega_tau (must be > 0):',div[i], ' at the maximum of -omega: ',div[N//2+60,N//2+60])
