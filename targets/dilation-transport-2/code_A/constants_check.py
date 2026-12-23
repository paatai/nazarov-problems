# Curated by Paata Ivanisvili
# Evidence only: the explicit constants used in constructor_A.md (N105, dimension n>=2), alpha=1/40.
import numpy as np
al=1/40
print("Knothe plan")
for N in [100,300,1000,3000]:
    eta=1/N; x=np.linspace(0,1,2000001)
    g=1-0.5*np.cos(np.pi*x)+al*np.sin(2*np.pi*N*x); h=eta*g
    hp=eta*0.5*np.pi*np.sin(np.pi*x)+2*np.pi*al*np.cos(2*np.pi*N*x)
    D=eta/(1-eta)*(np.sin(np.pi*x)/(2*np.pi)-al*eta/(2*np.pi)*(1-np.cos(2*np.pi*N*x))); Dp=eta/(1-eta)*(1-g)
    r0=h+hp*D; r1=(1+Dp)*h; a=0.5*(1-np.cos(2*np.pi*N*x))
    print(N,"max|D|/eta",abs(D).max()/eta,"max|D'|/eta",abs(Dp).max()/eta,"max|h'|",abs(hp).max(),"min r0/eta",r0.min()/eta,"int a(r1-r0)/eta",np.trapezoid(a*(r1-r0),x)/eta," lower bound al/(2pi)-2eta =",al/(2*np.pi)-2*eta)
print("Brenier plan")
for N in [100,300,1000]:
    eta=1/N; sg=1+eta; M=400*N; th=2*np.pi*(np.arange(M)+0.5)/M; E=np.exp(1j*th)
    m=E/sg
    for _ in range(40): m=E/sg+0.5*np.conj(2*al*eta*m**(N-1))
    W=np.conj(2*al*eta*m**(N-1)); v=eta/(1+eta)*E-W; ne=np.conj(E)*v; nu,tau=ne.real,ne.imag
    k=np.fft.fftfreq(M,1/M); d=np.fft.ifft(1j*k*np.fft.fft(ne)); nup,taup=d.real,d.imag
    dif=taup*nu-nup*tau+tau**2+nu**2; r1=nu; r0=nu-dif; a=0.5*(1+np.cos(N*th))
    print(N,"nu/eta in",nu.min()/eta,nu.max()/eta,"max|tau|/eta",abs(tau).max()/eta,"max|(nu+i tau)'|",abs(d).max(),"2.2al",2.2*al,"min r0/eta",r0.min()/eta,"int a(r1-r0)/eta",np.mean(a*dif)*2*np.pi/eta, "area check",np.mean((r0+r1)/2)*2*np.pi/np.pi,1-sg**-2)
