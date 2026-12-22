# Curated by Paata Ivanisvili
# check: W(w)-2j = 2 Q_e + QQ(Q_o) + O(3), QQ(Q) = Q^2/j + 2 Q DQ + Q'^2/j   (level set of J_0 + q)
import numpy as np
from scipy.special import jv, jvp, jn_zeros
from scipy.optimize import brentq
j=jn_zeros(0,1)[0]; J1=jv(1,j)
rng=np.random.default_rng(1)
N=720; om=2*np.pi*np.arange(N)/N
for scale in (1e-2,1e-3,1e-4):
    ks=[2,3,4,5,7,9]
    amp={k:(scale if k%2 else scale**2)*rng.normal(size=2)/k for k in ks}      # Q-amplitudes: odd ~ scale, even ~ scale^2
    def q(r,th,d=0):
        f=jv if d==0 else (lambda k,x: jvp(k,x,1))
        return sum(f(k,r)/jv(k,j)*(a[0]*np.cos(k*th)+a[1]*np.sin(k*th)) for k,a in amp.items())*J1
    Q=q(j,om)/J1; DQ=q(j,om,1)/J1
    Qp=sum(k*(-a[0]*np.sin(k*om)+a[1]*np.cos(k*om)) for k,a in amp.items())
    h=np.zeros(N)
    for _ in range(60):
        r=j+h; F=jv(0,r)+q(r,om); dF=-jv(1,r)+q(r,om,1); h=h-F/dF
    # support function by fine trigonometric interpolation
    c=np.fft.rfft(h); M=64*N; hf=np.fft.irfft(np.concatenate([c,np.zeros(M//2+1-len(c))]),M)*M/N
    th=2*np.pi*np.arange(M)/M; r=j+hf
    S=np.array([np.max(r*np.cos(th-w)) for w in om])
    W=S+np.roll(S,-N//2)
    odd=lambda u:(u-np.roll(u,N//2))/2
    Qo,DQo,Qpo=odd(Q),odd(DQ),odd(Qp); Qe=Q-Qo
    pred=2*Qe+Qo**2/j+2*Qo*DQo+Qpo**2/j
    print("scale %.0e: max|W-2j|=%.3e  max error=%.3e  ratio error/scale^3=%.2f"%(scale,np.abs(W-2*j).max(),np.abs(W-2*j-pred).max(),np.abs(W-2*j-pred).max()/scale**3))
k=np.arange(2,40); d=jvp(k,j)/jv(k,j)
print("d_k=J_k'(j)/J_k(j) > 0 for k=2..39:",bool((d>0).all())," k/j-d_k max:",(k/j-d).max())
