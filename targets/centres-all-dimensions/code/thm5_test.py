# Curated by Paata Ivanisvili
"""Numerical test of the inequalities (5.3) and (5.7) for random polytopes in R^4 (no part of the proof)."""
import numpy as np
from math import *
from scipy.spatial import ConvexHull, HalfspaceIntersection
from scipy.optimize import linprog, minimize
from thm5_explore import ER, cm
rng=np.random.default_rng(3); d=4; m=3
def circ(P):
    f=lambda c:np.sqrt(((P-c)**2).sum(1)).max(); c=P.mean(0)
    for k in range(1,4000):
        j=np.argmax(((P-c)**2).sum(1)); c=c+(P[j]-c)/(k+1)
    return c,f(c)
def body(n):
    # polytope with contact normals nu_k (0 in the convex hull) at distance r, cut by random half spaces
    while True:
        N=rng.integers(2,d+2); 
        if N==2: v=rng.normal(size=d); v/=np.linalg.norm(v); nu=np.array([v,-v]); mu=np.array([.5,.5])
        else:
            A=rng.normal(size=(N-1,d)); A/=np.linalg.norm(A,axis=1)[:,None]; w=rng.exponential(size=N-1); l=-(w[:,None]*A).sum(0); nl=np.linalg.norm(l); nu=np.vstack([A,l/nl]); mu=np.append(w,nl); mu/=mu.sum()
        r=rng.choice([.05,.15,.3]); H=[np.append(v,-r) for v in nu]
        for _ in range(n):
            v=rng.normal(size=d); v/=np.linalg.norm(v); H.append(np.append(v,-rng.uniform(r,1.2)))
        for i in range(d):
            for s in (1,-1): v=np.zeros(d+1); v[i]=s; v[-1]=-1.5; H.append(v)
        P=HalfspaceIntersection(np.array(H),np.zeros(d)).intersections
        return P,nu,mu,r
G=rng.normal(size=(200000,d)); G=np.vstack([G,-G]); worst=9; worst2=9
for tr in range(60):
    P,nu,mu,r=body(rng.integers(0,12)); c,R=circ(P); P=P/R; r/=R; o=c/R
    y=P[np.argmax(G @ P.T,axis=1)]; s=y.mean(0); D=np.linalg.norm(s); sh=s/D
    for k in range(len(nu)):
        ck=sh @ nu[k]
        if abs(ck)>.999: continue
        pk=sqrt(1-ck*ck); e=(sh-ck*nu[k])/pk; g=G @ nu[k]; Y=G @ e; Gp=G-g[:,None]*nu[k]; hp=(Gp @ P.T).max(1); sk=(hp[:,None]*Gp).mean(0) @ e
        rhs=sk+(np.maximum(Y,0)*g*(y @ nu[k])).mean(); worst=min(worst,rhs-D*pk)
        # approach 2: tau_0 from V=G-Ye, alpha' and bound with E_m(alpha')-r
        V=G-Y[:,None]*e; yv=P[np.argmax(V @ P.T,axis=1)]; Z=V-g[:,None]*nu[k]; Zn=np.linalg.norm(Z,axis=1)
        # weights for the law P^w: (1+xi^2)^{-1} relative to the |Z|-weighted law
        xi=g/Zn; w=Zn/(1+xi**2); w/=w.sum(); q=(w*((yv-o)*(Z/Zn[:,None])).sum(1)).sum(); t0=(w*xi*(yv @ nu[k])).sum(); 
        al=asin(min(1,max(q,0))); Gn=np.linalg.norm(Gp,axis=1); cth=Y/Gn; sth=np.sqrt(1-cth**2); 
        chi=np.where(cth>cos(al),1,np.minimum(1,(1-sth)+cth*tan(min(al,1.5)))); B=(np.maximum(Y,0)*chi*g*(y @ nu[k])).mean()
        Mp=m*cm(m)/(m-1); rhs2=ER(m,al)-r+t0*Mp*cos(al/2)**(m-1)+B; worst2=min(worst2,rhs2-D*pk)
print('smallest slack of (5.3): %.4f; of (5.7): %.4f (Monte Carlo error about 0.003)'%(worst,worst2))
