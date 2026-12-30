# Curated by Paata Ivanisvili
# Test for constructor_G2.md, 14.2 (s = k = 2, plane R^2): T_kappa(q) = int V[q].W[q] q,
# renormalised part int Qtilde_x q = T_kappa - c_6 kappa int q^2 (-Delta)^{kappa/2} q  (must be >= 0),
# and the ratio T_kappa / I_kappa for kappa -> 0 (must stay bounded below).
import numpy as np
from math import gamma
rng=np.random.default_rng(5)
N=1024; L=60.0
x=(np.arange(N)-N//2)*L/N; X,Y=np.meshgrid(x,x,indexing='ij'); dx=L/N
k=2*np.pi*np.fft.fftfreq(N,d=dx); KX,KY=np.meshgrid(k,k,indexing='ij'); A=np.sqrt(KX**2+KY**2); A0=A.copy(); A0[0,0]=1
def ift(h): return np.real(np.fft.ifft2(h))
def test(q,kappas):
    qh=np.fft.fft2(q); out=[]
    m=-2*np.pi/A0; m[0,0]=0
    V=[ift(1j*KX*m*qh),ift(1j*KY*m*qh)]
    sig=np.exp(np.linspace(np.log(1e-4),np.log(1e4),161)); g3=[]
    for s in sig:
        e=np.exp(-s*A**2)*qh
        gx=ift(1j*KX*e); gy=ift(1j*KY*e); g3.append(np.sum((gx**2+gy**2)**1.5)*dx*dx)
    g3=np.array(g3); dl=np.log(sig[1]/sig[0])
    for ka in kappas:
        Ak=np.pi*2**(1-ka)*gamma((1-ka)/2)/gamma((1+ka)/2)
        mm=-Ak/(1+ka)*A0**(-(1-ka)); mm[0,0]=0
        W=[ift(1j*KX*mm*qh),ift(1j*KY*mm*qh)]
        T=np.sum((V[0]*W[0]+V[1]*W[1])*q)*dx*dx
        lap=ift(A**ka*qh) if ka>0 else q
        E=ka*np.pi*Ak/(1+ka)*np.sum(q*q*lap)*dx*dx
        I=np.sum(sig**((3-ka)/2)*g3)*dl
        out.append((ka,T,T-E,E,I,T/I))
    return out
def mix(n,smin,smax,spread):
    q=np.zeros_like(X)
    for _ in range(n):
        s=np.exp(rng.uniform(np.log(smin),np.log(smax))); c=rng.normal(0,spread,2); a=np.exp(rng.normal(0,1))
        th=rng.uniform(0,np.pi); u=(X-c[0])*np.cos(th)+(Y-c[1])*np.sin(th); v=-(X-c[0])*np.sin(th)+(Y-c[1])*np.cos(th)
        r=np.exp(rng.uniform(0,1.5)); q+=a*np.exp(-(u/s)**2/2-(v/(s*r))**2/2)
    return q
for name,q in [('gauss',np.exp(-(X**2+Y**2)/2)),('mix1',mix(5,.4,1.5,2)),('mix2',mix(12,.3,1.0,4)),('mix3',mix(30,.3,.6,3)),('two far',np.exp(-((X-8)**2+Y**2)/2)+np.exp(-((X+8)**2+Y**2)/2))]:
    print(name)
    for o in test(q,[0.0,1e-3,1e-2,0.1,0.3,0.6,0.9]): print('  kappa=%.3f T=%.5g renormalised part=%.5g second term=%.5g I=%.5g ratio T/I=%.4g'%o)
