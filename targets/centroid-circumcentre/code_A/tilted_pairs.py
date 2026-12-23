# Curated by Paata Ivanisvili
# [numerical evidence for the conjecture of Section 11] exact maximal value of the tilted two-point problem, relative size, for several d and tilts phi
# U'(phi)/c^N : exact maximal value of J_v for the tilted two-point problem (s<=gamma)
import numpy as np
from scipy.optimize import brentq
def gl(a,b,n=200):
    g,w=np.polynomial.legendre.leggauss(n); return (g+1)/2*(b-a)+a, w/2*(b-a)
def deff(d,gam):
    h=(d+1)*gam/d
    if h>=1: return -1
    # substitution t = sin: integrate (t-gam) t^(d-2) sqrt(1-t^2) dt  t=cos x
    x,w=gl(0,np.arccos(h)); t=np.cos(x)
    return (w*np.sin(x)**2*(t-gam)*(t/h)**(d-2)).sum()-gam*h/(d*d*(d-1))
def cd(d):
    return brentq(lambda g:deff(d,g),(d-1)/(d+1),d/(d+1)-1e-13,xtol=1e-15)
def Uratio(d,phi,gam):
    h=(d+1)*gam/d; s=np.sin(phi); c=np.cos(phi); tau=s/c; N=d-2; e=s/d
    def part(lo,sg):
        if lo>=1: return 0.0
        x,w=gl(0,np.arccos(lo)); z=np.cos(x); tot=0
        for xi,wi,zi in zip(x,w,z):
            R=np.sin(xi); y,wy=gl(0,R,60); q=np.maximum(zi+sg*y*tau,0)/h
            tot+=wi*np.sin(xi)*(zi-gam)*(wy*q**N).sum()
        return tot
    L=part(h-e,-1)+part(h+e,+1)
    Rr=c*(( (h-e)/h)**d+((h+e)/h)**d)*h*h/((d-1)*d*(d+1))
    return L/Rr-1
for d in [2,3,5,10,15,20,30,50,70,100,200,400]:
    g=cd(d); print(d,"c_d=%.9f h=%.9f"%(g,(d+1)*g/d)," U'/RHS-1 at phi=",[ "%.2g:%+.3e"%(p,Uratio(d,p,g)) for p in (0.01,0.05,0.1,0.2,0.4,0.6)],flush=True)
