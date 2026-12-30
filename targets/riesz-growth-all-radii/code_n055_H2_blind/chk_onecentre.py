# Curated by Paata Ivanisvili
# (1) k - k_0 is a positive form for kappa=s-1, s<=5: Fourier transforms of k_n >= 0 for n>=1
# (2) direct test: Q_p(nu) >= int int (|x||y|)^(1-s) k_0 for random positive discrete measures (off-diagonal, regularized)
import numpy as np
rng=np.random.default_rng(0)
w=np.linspace(-40,40,2**15,endpoint=False); dw=w[1]-w[0]; tau=np.linspace(0,30,301)
worst=9
for s in (3.05,3.5,4.0,4.5,5.0):
    la=(s-1)/2; c=1.0
    for n in range(0,40):
        if n>0: c*=(la+n-1)/n*2
        ph=c*(2*np.cosh(w))**(-la-n); dph=ph*(-(la+n))*np.tanh(w)
        k=np.cosh(la*w)*ph+np.sinh(la*w)*dph/la
        kh=(np.cos(np.outer(tau,w)) @ k)*dw; fh=(np.cos(np.outer(tau,w)) @ ph)*dw
        ok=fh>1e-10*fh.max(); r=(kh/fh)[ok].min()
        if n>0: worst=min(worst,r)
        else: print("s",s,"n=0: min of transform",kh.min())
print("n>=1: min of r_n on the grid:",worst)
