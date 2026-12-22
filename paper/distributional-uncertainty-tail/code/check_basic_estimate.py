# Curated by Paata Ivanisvili
# numerical test of Lemma 2.2(i): |h(z)| <= y^{-1/2} exp(2 pi b y - M omega_z(G)), G = (-infinity,-a)
import numpy as np
L=200.0;N=2**20
x=(np.arange(N)-N//2)*(2*L/N); dx=2*L/N; xi=np.fft.fftfreq(N,d=dx)
ft=lambda g: np.fft.fft(np.fft.ifftshift(g))*dx
ift=lambda G: np.fft.fftshift(np.fft.ifft(G))/dx
F=np.exp(-np.pi*x**2)*(1+0.3*x)
F/=np.sqrt(np.sum(np.abs(F)**2)*dx)
worst=-1e9
for a,b in((2,1.5),(3,1.5),(3,2.5),(4,1.0)):
    fh=ft(F)
    hh=np.where(xi>-b,fh,0)
    G=(x<-a)
    M=-0.5*np.log(4*(np.sum(np.abs(F[G])**2)*dx+np.sum(np.abs(fh[xi<=-b])**2)/(N*dx)))
    for y in(0.05,0.2,0.5,1.0,2.0):
        hz=ift(np.where(xi>-b,hh*np.exp(-2*np.pi*np.maximum(xi,-b)*y),0))
        om=0.5-np.arctan((x+a)/y)/np.pi
        bound=-0.5*np.log(y)+2*np.pi*b*y-M*om
        d=np.log(np.abs(hz)+1e-300)-bound
        m=np.abs(x)<20
        worst=max(worst,d[m].max())
print('max of log|h|-bound (must be <=0):',worst)
