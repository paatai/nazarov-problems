# Curated by Paata Ivanisvili
# numerical test of the construction in Proposition 4.1 (multiplier with two values of the modulus, frequency cut at -beta)
import numpy as np
def run(case,a,b,beta,F=lambda x: np.where(np.abs(x)<1,np.exp(-1/np.maximum(1-x**2,1e-300)),0.0)*(1+0.5*x),L=400.0,N=2**21):
    x=(np.arange(N)-N//2)*(2*L/N); dx=2*L/N
    xi=np.fft.fftfreq(N,d=dx)
    ft=lambda g: np.fft.fft(np.fft.ifftshift(g))*dx
    ift=lambda G: np.fft.fftshift(np.fft.ifft(G))/dx
    b1=b-beta
    if case==1:
        mu=1/a; arg=1+x/a
    else:
        mu=4/a; arg=(a+2*x)/(a-2*x+1e-13)
    lam=2*np.pi*b1/mu
    inI=arg>0
    psi=np.log(np.abs(arg)+1e-300)+1j*np.where(inI,0,np.pi)
    H=np.exp(1j*lam*psi)
    E=H*np.exp(-2j*np.pi*b1*x)
    Fv=F(x)
    Gam=Fv*np.conj(E)
    Gh=ft(Gam); cut=xi<-beta
    G1=ift(np.where(cut,0,Gh))
    f=E*G1
    fh=ft(f)
    n2=lambda g,m=None: np.sum(np.abs(g if m is None else g[m])**2)*dx
    dxi=1/(N*dx)
    sig=np.sum(np.abs(fh[xi<-b-0.02])**2)*dxi
    out=n2(f,~inI)
    print('case',case,'a',a,'b',b,'beta',beta,'||f-F||^2/||F||^2=%.3e'%(n2(f-Fv)/n2(Fv)),'sigma/|F|^2=%.3e'%(sig/n2(Fv)),
          'mass outside I=%.3e'%(out/n2(Fv)),'bound=%.3e'%np.exp(-2*np.pi*lam))
for case,a,b,beta in ((1,1.5,1.6,0.8),(1,2.0,2.0,1.4),(1,2.0,3.0,2.6),(1,8.0,40.0,39.93),(2,4.0,1.5,0.7),(2,5.0,3.0,2.5),(2,6.0,20.0,19.9)):
    run(case,a,b,beta)
# closeness to F for large a,b (outside mass negligible)
for case,a,b,beta in ((1,20,20,3.0),(1,20,200,15.0),(1,200,20,2.0),(2,20,20,2.0),(2,20,400,12.0),(1,200,2000,14.0)):
    run(case,a,b,beta,L=50.0,N=2**21)
