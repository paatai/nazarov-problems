# Curated by Paata Ivanisvili
# Numerical test of Proposition 7.3 (k = 2) and of the quotient in the proof of Lemma 4.10.
import numpy as np
from math import gamma, pi
from scipy.special import loggamma
rng=np.random.default_rng(1)
k=2; N=512; Lbox=40.0; x=(np.arange(N)-N//2)*Lbox/N; X,Y=np.meshgrid(x,x,indexing='ij')
f=np.fft.fftfreq(N,Lbox/N)*2*pi; FX,FY=np.meshgrid(f,f,indexing='ij'); R=np.sqrt(FX**2+FY**2); R[0,0]=1.0
def ft_power(a):   # FT of |x|^{-a} on R^k is cst*|xi|^{a-k}
    return pi**(k/2)*2**(k-a)*gamma((k-a)/2)/gamma(a/2)
def Clap(b):       # (-Delta)^b f = C int (f(x)-f(y))|x-y|^{-k-2b}
    return 4**b*gamma(k/2+b)/(pi**(k/2)*abs(gamma(-b)))
def test(s,kap,q):
    kc=2*(k-s); kp=kap-kc; sp=s+kap; beta=(s+1-k)/2
    Q=np.fft.fft2(q)
    def pot(a):    # |.|^{-a} * q, zero mode irrelevant for gradients and differences
        m=ft_power(a)*R**(a-k); m[0,0]=0; return m*Q
    ps=pot(s-1); pw=pot(sp-1)
    grad=lambda P:(np.real(np.fft.ifft2(1j*FX*P)),np.real(np.fft.ifft2(1j*FY*P)))
    V=[g/(1-s) for g in grad(ps)]; W=[g/(1-sp) for g in grad(pw)]
    h=(Lbox/N)**2
    T=((V[0]*W[0]+V[1]*W[1])*q).sum()*h
    w=pw/(1-sp); lap=R**(2*beta); lap[0,0]=0
    I=-(kp/2)/Clap(beta)*np.real(np.fft.ifft2(lap*w))          # I_x = kp/2 int (w(y)-w(x))|y-x|^{-s-1}
    second=(q*q*I).sum()*h
    lap2=R**kp; lap2[0,0]=0
    E=2/Clap(kp/2)*(q*q*np.real(np.fft.ifft2(lap2*Q))).sum()*h  # E(q)
    return T,second,E
print('s, kappa, kappa prime, T, e_k E, T - e_k E, e_k/kp^2')
for s,kap in ((1.5,1.05),(1.5,1.2),(1.5,1.4),(1.8,0.5),(1.8,0.9),(1.2,1.65),(1.2,1.75)):
    worst=1e9
    for tr in range(12):
        q=np.zeros_like(X)
        for i in range(rng.integers(2,9)):
            c=rng.uniform(-5,5,2); w=rng.uniform(0.25,2.0); q+=rng.uniform(0.2,2)*np.exp(-((X-c[0])**2+(Y-c[1])**2)/(2*w*w))
        if tr%3==0:  # nearly constant on a large disc
            q=1/(1+np.exp((np.sqrt(X**2+Y**2)-6)/0.5))*(1+0.2*q/q.max())
        T,sec,E=test(s,kap,q); worst=min(worst,(T-sec)/T)
    kp=kap-2*(k-s)
    print(s,kap,round(kp,3),'%.4g %.4g %.4g  min (T-e_kE)/T over 12 tests: %.4f  e_k/kp^2=%.4f'%(T,sec,T-sec,worst,sec/E/kp**2))
# quotient of Lemma 4.10
def quo(d,s,g,eta):
    tau=(s-1)/2; sig=(d+1-s)/2
    lg=lambda z:loggamma(z)
    b=np.exp(lg(1+g/2+1j*eta)+lg(tau-g/2-1j*eta)-lg(g/2+sig+1j*eta)-lg(d/2-g/2-1j*eta)+2*np.real(lg((d-tau)/2+1j*eta))-2*np.real(lg(tau/2+1j*eta)))
    return np.real(b)
et=np.concatenate([np.linspace(0,30,3001),np.linspace(30,2000,2000)])
for d,s in ((19,10.5),(19,8),(12,6.5),(30,4.7),(30,27.5),(6,4)):
    q=[quo(d,s,g,et) for g in (0,0.05)]
    print('d,s',d,s,'min of quotient for gamma=0, 0.05:',[float(round(v.min(),5)) for v in q],' value at eta=2000:',float(round(q[0][-1],4)),' sigma*tau=',(s-1)/2*(d+1-s)/2)
