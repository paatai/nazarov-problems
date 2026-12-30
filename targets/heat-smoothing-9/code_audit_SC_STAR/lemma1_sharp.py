# Curated by Paata Ivanisvili
# STAR Lemma 1 with the best constant: K_p = sup G_p(u,v) / ( (1/4)<u*-v*,u-v> ), vectors in R^2. Claim of the audit: K_p = p/2 for p>=3 (the file has p).
import numpy as np, sympy as sp
rng=np.random.default_rng(0); N=10**6
for p in (2.,2.2,2.5,2.8,3.,3.5,4.,6.,10.,50.):
    B=np.where(rng.random(N)<.5,rng.random(N),1-10.**-rng.uniform(1,4,size=N)); c=np.where(rng.random(N)<.4,1.,np.where(rng.random(N)<.3,-1.,rng.uniform(-1,1,size=N)))
    G=.5+.5*B**p-((1+B*B+2*B*c)/4)**(p/2); L=(1+B**p-c*(B**(p-1)+B))/4; ok=L>1e-7; r=(G/L)[ok]; i=np.argmax(r)
    print(f"p={p}: sup {r.max():.5f} at |v|/|u|={B[ok][i]:.4f}, cos={c[ok][i]:.3f};  p/2={p/2:.5f}, 2-2^(2-p)={2-2**(2-p):.5f}")
t,m=sp.symbols('t m'); f=(1+t**2)**m
print("4th derivative of (1+t^2)^m / (4m(m-1)(1+t^2)^(m-4)) =",sp.factor(sp.simplify(sp.diff(f,t,4)/(4*m*(m-1)*(1+t**2)**(m-4)))), " ; claimed 3+(12m-18)t^2+(2m-1)(2m-3)t^4:",sp.simplify(sp.simplify(sp.diff(f,t,4)/(4*m*(m-1)*(1+t**2)**(m-4)))-(3+(12*m-18)*t**2+(2*m-1)*(2*m-3)*t**4)))
