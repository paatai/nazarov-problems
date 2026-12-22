# Curated by Paata Ivanisvili
# numerics (sanity check only): F' = (F^ O)^v with O = e^{2 pi i a xi} exp(-L U_-(xi)) e^{i(L/pi) log b},
# U_- = 1 on (-inf,-b) and (i/pi) log|xi+b| part; L = 2 pi^2 a b. Expect: F' ~ 0 left of -(A+a); tail of F'^ beyond -b ~ e^{-2L}.
import numpy as np
N=2**18; X=64.0; dx=2*X/N; x=(np.arange(N)-N//2)*dx; xi=np.fft.fftshift(np.fft.fftfreq(N,dx))
def ft(g): return np.fft.fftshift(np.fft.fft(np.fft.ifftshift(g)))*dx
def ift(G): return np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(G)))/dx
A=1.0; F=np.where(np.abs(x)<A,np.exp(-1/np.maximum(1-(x/A)**2,1e-12)),0.0); F=F/np.sqrt((np.abs(F)**2).sum()*dx); Fh=ft(F)
for a,b in ((1.0,1.0),(1.0,2.0),(2.0,2.0),(1.5,3.0)):
    L=2*np.pi**2*a*b
    lm=np.where(xi<-b,-L,0.0); ph=2*np.pi*a*xi-(L/np.pi)*np.log(np.abs(xi+b)+1e-300)+(L/np.pi)*np.log(b)
    O=np.exp(lm+1j*ph); G=Fh*O; f=ift(G)
    left=(np.abs(f[x<-(A+a)-0.05])**2).sum()*dx; tail=(np.abs(G[xi<-b])**2).sum()*(xi[1]-xi[0]); near=np.abs(O-1)[(np.abs(xi)<0.5)].max()
    print("a=%.1f b=%.1f L=%.2f: mass left of -(A+a): %.2e ; freq tail beyond -b: %.3e = e^{-%.2f}, predicted e^{-2L}*tail(F)=e^{-%.2f}; sup|O-1| on |xi|<.5: %.3f ; ||F'-F||=%.3f"%(a,b,L,left,tail,-np.log(tail),2*L-np.log((np.abs(Fh[xi<-b])**2).sum()*(xi[1]-xi[0])),near,np.sqrt((np.abs(f-F)**2).sum()*dx)))
