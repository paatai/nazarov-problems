# Curated by Paata Ivanisvili
"""Evidence only: the ratio of Theorem 1 for functions of TWO Gaussian variables, f = c_0 + sum_{i<=4} c_i tanh(a_i x + b_i y + d_i),
minimised over the 17 parameters from 8 random starts, without using the rearrangement (sign-changing functions, non-zero mean)."""
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(3)
x=np.linspace(-6,6,241); h=x[1]-x[0]; w=np.exp(-x*x/2); w/=w.sum(); X,Y=np.meshgrid(x,x,indexing="ij"); W=np.outer(w,w)
def R(f,fx,fy,p):
    g=np.sqrt(fx**2+fy**2); return (W*g**p).sum()/((W*abs(f)**p).sum()-abs((W*f).sum())**p)
def fam(z):
    # two-layer family: sum c_i tanh(a_i x+b_i y+d_i)+c0
    c=z[:4]; a=z[4:8]; b=z[8:12]; d=z[12:16]; f=z[16]*1.0+0*X; fx=0*X; fy=0*X
    for i in range(4):
        t=np.tanh(a[i]*X+b[i]*Y+d[i]); f=f+c[i]*t; s=c[i]*(1-t*t); fx=fx+a[i]*s; fy=fy+b[i]*s
    return f,fx,fy
print("Curated by Paata Ivanisvili\nOutput of gauss_two_variables.py")
for p in (1.10,1.12,8/7):
    best=9
    for s in range(8):
        z=np.concatenate([rng.standard_normal(4),rng.standard_normal(12)*0.7,[0.2*rng.standard_normal()]])
        o=minimize(lambda z:R(*fam(z),p),z,method="L-BFGS-B",options=dict(maxiter=40)); best=min(best,o.fun)
    print(f"two Gaussian variables, p={p:.4f}: smallest ratio found {best:.5f}",flush=True)
