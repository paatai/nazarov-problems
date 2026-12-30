# Curated by Paata Ivanisvili
# polynomial analogue: sum phi(w_k) - sum phi(w'_j) <= 1 ?  w_k zeros of P (any complex), w'_j zeros of P', phi(w)=Re 1/(1+|v|-iu)
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); best=-9
phi=lambda w:(1/(1+np.abs(w.imag)-1j*w.real)).real
def D(w):
    P=np.poly(w); d=np.roots(np.polyder(P)); return phi(w).sum()-phi(d).sum()
while time.time()-t0<float(sys.argv[2]):
    N=int(rng.integers(2,9)); sc=rng.choice([.3,1,3,10]); z0=rng.normal(size=2*N)*sc
    f=lambda z:-D(z[:N]+1j*z[N:])
    r=minimize(f,z0,method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000)); v=-r.fun
    if v>best: best=v; print(round(v,5),N,np.round(r.x[:N]+1j*r.x[N:],3),flush=True)
