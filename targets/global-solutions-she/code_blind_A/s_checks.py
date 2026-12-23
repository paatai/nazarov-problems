# Curated by Paata Ivanisvili
"""Checks of explicit formulas in the audit of S1-S4 (evidence only): the two-point-mass formulas and inequality (c)
of S3, Step 1; inequality (i) of S4; the Mahalanobis distance used in Lemma A.4 of blind_reconstruction_A.md."""
import numpy as np
rng=np.random.default_rng(0)
d=3
def p(t,x): return (2*np.pi*t)**(-d/2)*np.exp(-np.sum(x*x,-1)/(2*t))
# S3 step 1: <F>_c for F = delta_0 + exp(alpha+|z|^2/2) delta_z and the prefactor exp(-y.v)
err=0
for _ in range(2000):
    y,v,z,c=[rng.normal(size=d) for _ in range(4)]; al=rng.normal()
    F=lambda c: p(1,-c)+np.exp(al+z@z/2)*p(1,z-c)
    err=max(err,abs(F(c)/((2*np.pi)**(-d/2)*np.exp(-c@c/2)*(1+np.exp(al+z@c)))-1))
    A,B=z@y,-z@v
    lhs=F(y-v)*F(0*y)/(F(-v)*F(y)); rhs=np.exp(y@v)*(1+np.exp(al+A+B))*(1+np.exp(al))/((1+np.exp(al+B))*(1+np.exp(al+A)))
    err=max(err,abs(lhs/rhs-1))
print("S3 step1 formulas, max rel err",err)
# (c) with alpha=-(A+B)/2 : ratio >= exp(min(A,B))/4
bad=0
for _ in range(20000):
    A,B=rng.uniform(0,30,2); al=-(A+B)/2
    r=(1+np.exp(al+A+B))*(1+np.exp(al))/((1+np.exp(al+B))*(1+np.exp(al+A)))
    bad+= r < np.exp(min(A,B))/4*(1-1e-12)
print("S3 (c) violations",bad)
# v=cy case: substitution alpha'=alpha-A'
e=0
for _ in range(2000):
    al,Ap,B=rng.normal(size=3)*3; Ap,B=abs(Ap),abs(B); A=-Ap; ap=al-Ap
    l=(1+np.exp(al+B))*(1+np.exp(al+A)); r=(1+np.exp(al+A+B))*(1+np.exp(al))
    l2=(1+np.exp(ap+Ap+B))*(1+np.exp(ap)); r2=(1+np.exp(ap+B))*(1+np.exp(ap+Ap))
    e=max(e,abs(l/l2-1),abs(r/r2-1))
print("S3 v=cy substitution err",e)
# S4 (i): p_{t-1}(x-zeta) <= 3^{d/2} e^{|x|^2/4} p_{t+1}(zeta)
worst=0
for _ in range(200000):
    t=2+rng.exponential(5); x=rng.normal(size=d)*rng.uniform(0,6); ze=rng.normal(size=d)*rng.uniform(0,4*np.sqrt(t))
    worst=max(worst,p(t-1,x-ze)/(3**(d/2)*np.exp(x@x/4)*p(t+1,ze)))
print("S4 (i) max ratio (must be <=1)",worst)
# own Lemma A.4: Mahalanobis distance^2 for bridge shift r_j*alpha equals |alpha|^2 r_n/(1-r_n)
m=0
for _ in range(300):
    n=rng.integers(1,6); r=np.sort(rng.uniform(0.01,0.99,n)); C=np.minimum.outer(r,r)-np.outer(r,r)
    m=max(m,abs(r@np.linalg.solve(C,r)/(r[-1]/(1-r[-1]))-1))
print("Lemma A.4 Mahalanobis formula err",m)
