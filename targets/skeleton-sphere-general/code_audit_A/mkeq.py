# Curated by Paata Ivanisvili
# Audit: N equal points with an invariant circle and a loop saddle: a=1, L points 1-t*k (k=1..L) and their mirror images, J points beta_j and mirror images, optionally infinity.
import sys, numpy as np
from loopbase2 import base
rng=np.random.default_rng(5); mp=print
def best(m,J,extra,marg):
    N=m+2*J+extra; Lam=(m+2*J)*(1-(m+2*J)/(2*N)); b=None
    for bet in 10.**np.arange(-3,4,.05):
        r,be,I=base(m,J,bet)
        if r/4>Lam*(1+marg) and (b is None or I<b[2]): b=(bet,r,I,be)
    return N,Lam,b
for m,J,ex,t,eps,marg in ((5,4,0,.002,0,.004),(3,5,0,.002,0,.004),(1,6,0,0,0,.01),(1,6,0,0,.03,.01),(1,6,1,0,0,.001),(5,5,0,.004,.02,.01),(7,4,0,.004,.03,.01),(9,4,1,.004,.03,.01),(13,4,0,.004,.05,.02),(13,4,1,.004,.05,.02),(11,5,0,.004,.05,.02)):
    N,Lam,b=best(m,J,ex,marg)
    if b is None: print(f'# m={m} J={J} extra={ex}: no beta',file=sys.stderr); continue
    be=b[3]+eps*(rng.normal(size=J)+1j*rng.normal(size=J))*(1-abs(b[3])); L=(m-1)//2; row=1-t*np.arange(1,L+1); ins=np.concatenate([row,be]); z=np.concatenate([[1],ins,1/np.conj(ins)]); vs=np.sqrt(N/(m/2+J)-1)
    print(f'# N={N}: row of {m}, J={J}, infinity {ex}, t={t}, shift {eps}, F1/F={b[1]:.4g} > {4*Lam:.4g}, exponent {b[2]:.3g}',file=sys.stderr); print(N)
    for c in z: c=c/vs; print(repr(float(c.real)),repr(float(c.imag)),1)
    if ex: print('inf 0 1')
