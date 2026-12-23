# Curated by Paata Ivanisvili
# invariant bodies of constant brightness with density S = 1+w, |w|<=1 arbitrary (bang-bang): boundary arc in the chamber by normals theta in (0,pi/3):
# dx/dtheta = r0 e_theta,  r0 = S sin^m(3 theta)/pi(x)^m,  pi(x)=Im(w^3).  Discretize theta, treat S as given on cells, solve for rho0=|x(0)| by shooting.
import numpy as np, sys
from scipy.optimize import brentq
def arc(m,S,rho0,N):
    # S array on N cells; exact-ish integration: use variable pi^(m+1)/(m+1): implicit midpoint with substeps
    th=np.linspace(0,np.pi/3,N+1); x=rho0+0j; X=[x]; P=0.0
    for k in range(N):
        t0,t1=th[k],th[k+1]; dt=t1-t0
        if S[k]>0:
            tm=(t0+t1)/2; e=1j*np.exp(1j*tm)
            src=S[k]*np.sin(3*tm)**m*dt           # int pi^m ds = src over the cell, ds along e
            # solve int_0^L Im((x+l e)^3)^m dl = src for L
            f=lambda L: L*sum(w*max(((x+L*g*e)**3).imag,0)**m for g,w in zip(G,WG))-src
            hi=1e-3
            while f(hi)<0: hi*=2
            L=brentq(f,0,hi,xtol=1e-15); x=x+L*e
        X.append(x)
    return th,np.array(X)
g,w=np.polynomial.legendre.leggauss(6); G,WG=(g+1)/2,w/2
def solve(m,S,N):
    f=lambda r: (arc(m,S,r,N)[1][-1]*np.exp(-1j*np.pi/3)).imag
    lo,hi=0.6,1.8
    r=brentq(f,lo,hi,xtol=1e-12); return arc(m,S,r,N)
N=240; th=(np.arange(N)+.5)/N*np.pi/3; m=1
for name,om in (('w = -sgn F',np.where(th<np.pi/6,-1.0,1.0)),('w = sgn cos(9 theta)',np.sign(np.cos(9*th)))):
    t,X=solve(m,1+om,N); print('m=%d %-22s |x| between %.4f and %.4f'%(m,name,np.abs(X).min(),np.abs(X).max()))
