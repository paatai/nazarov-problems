# Curated by Paata Ivanisvili
"""Numerical test of the note "An exact symmetrization formula for Riesz kernels": (1.1), Corollary 1.2(a),(b),(c).  u=(1-cos p)/2, v=sin p/(2t), 0<p<pi, 0<t<1: d sigma=dp dt (parametrization of the auditor)."""
import numpy as np
from scipy.special import gamma
y1,w1=np.polynomial.legendre.leggauss(400); P=np.pi*(y1+1)/2; WP=np.pi*w1/2; yt,wt=np.polynomial.legendre.leggauss(400); Tt=((yt+1)/2)**4; WT=wt/2*4*((yt+1)/2)**3
pp,tt=np.meshgrid(P,Tt,indexing='ij'); W=np.outer(WP,WT); u=(1-np.cos(pp))/2; v=np.sin(pp)/(2*tt)
K=lambda z,s: z/np.linalg.norm(z)**(s+1); rng=np.random.default_rng(3); worst=0; q=[1e9,0]; me=0
for i in range(300):
    d=rng.integers(1,5); x,y=rng.normal(size=d),rng.normal(size=d); s=[rng.uniform(.05,1),1.0,rng.uniform(1,8)][i%3]
    if i%5==0: y=rng.uniform(-2,2)*x
    a,b,c=x @ x,x @ y,y @ y; A2=max(a*c-b*b,0); N=(a*u*u-2*b*u+c)/v+v*a; cs=gamma((s+1)/2)**2/(2*gamma(s+1)); L=max(np.linalg.norm(x),np.linalg.norm(y),np.linalg.norm(x-y))
    p=K(x,s) @ K(y,s)+K(x,s) @ K(x-y,s)+K(y,s) @ K(y-x,s); I=np.sum(W*N**(-s)); J=np.sum(W*N**(-s-2)); r=(4*(s+1)*A2*J-(s-1)*I)/(2*cs); scale=(abs(4*(s+1)*A2*J)+abs((s-1)*I))/(2*cs)
    worst=max(worst,abs(p-r)/(scale+L**(-2*s)))
    if s<1: assert (1-s)/(2*cs)*I<=p*(1+1e-6)+1e-12 and p<=I/cs*(1+1e-6); q=[min(q[0],p*L**(2*s)/(1-s)),max(q[1],p*L**(2*s))]
    if s==1.0: me=max(me,abs(np.sum(W*N**-3.)*4*(np.linalg.norm(x)*np.linalg.norm(y)*np.linalg.norm(x-y))**2-1))
    if s>1 and A2<1e-14: assert p<0
print('(1.1): largest relative error %.1e; (a): closed form for s=1, largest relative error %.1e; (b): p_s L^{2s}/(1-s) >= %.3f, p_s L^{2s} <= %.3f in all examples'%(worst,me,q[0],q[1]))
