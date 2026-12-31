# Curated by Paata Ivanisvili
# Exterior of one disc: univalent f = chain of radial slit maps + Joukowski map; c must stay in the disc of slitdisc.py.
import numpy as np, sys
from scipy.optimize import minimize
from slitdisc import disc
def jmul(a,b): return (a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0])
def jinv(a):
    i=1/a[0]; b=-a[1]*i*i; return (i,b,-(a[1]*b+a[2]*i)*i)
def jsqrt(a,s0): # s0 = chosen root
    b=a[1]/(2*s0); return (s0,b,(a[2]-b*b)/(2*s0))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(a,k): return tuple(k*x for x in a)
def psi(u): # u in C\[-2,2] -> |zeta|>1
    q=add(jmul(u,u),(-4,0,0)); s=np.sqrt(q[0]+0j)
    if abs(u[0]+s)<abs(u[0]-s): s=-s
    return sc(add(u,jsqrt(q,s)),.5)
def slitmap(z,al,h):
    e=np.exp(1j*al); z=sc(z,1/e); u=add(z,jinv(z)); s=h*h/(1+h)
    v=add(sc(add(u,(2,0,0)),(4+s)/4),(-2,0,0)); return sc(psi(v),e)
def cval(par,z0,r,n):
    z=(-z0/r,1/r,0)
    for k in range(n): z=slitmap(z,par[2*k],abs(par[2*k+1]))
    b=np.tanh(abs(par[2*n]))*np.exp(1j*par[2*n+1])
    F=add(z,sc(jinv(z),b)); return F[2]/F[1]
