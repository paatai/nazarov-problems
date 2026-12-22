# Curated by Paata Ivanisvili
# check of the asymptotic formula for <e_i^x, e_i'^y> on the sphere (Step 2 of (c)), and of the constant b_4^2 via the nodal length
import numpy as np
from scipy.special import lpmv, gammaln, jv
def lam(k,n,r):
    nu=np.sqrt(n*(n+1)); th=r/nu
    return np.exp(.5*(gammaln(n-k+1)-gammaln(n+k+1)))*(-1)**k*lpmv(k,n,np.cos(th))
def inner(n,k,k2,D,Nphi=720):
    # <e_(k,c)^x, e_(k2,c)^y>, x at colatitude 0 of its frame, y at distance D along the first axis; parallel frames
    nu=np.sqrt(n*(n+1)); ph=(np.arange(Nphi)+.5)*2*np.pi/Nphi; a=1/nu; T=D/nu
    z=np.array([np.sin(a)*np.cos(ph),np.sin(a)*np.sin(ph),np.cos(a)*np.ones(Nphi)])   # points at distance 1 from x=(0,0,1)
    y=np.array([np.sin(T),0,np.cos(T)]); e1=np.array([np.cos(T),0,-np.sin(T)]); e2=np.array([0,1,0])
    d=np.arccos(np.clip(y@z,-1,1)); f=np.arctan2(e2@z,e1@z)
    c=lambda k:np.sqrt(2) if k else 1.
    v=c(k2)*lam(k2,n,d*nu)*np.cos(k2*f)
    return np.mean(v*np.cos(k*ph))*(2 if k else 1)/(c(k)*lam(k,n,1.0))
for n in (400,1600):
    nu=np.sqrt(n*(n+1)); N=n+.5; worst=0
    for k in range(5):
        for k2 in range(5):
            for D in (60.3,151.7,nu*np.pi/2*.9):
                if D>nu*np.pi/2: continue
                th=D/nu; e=lambda k:(np.sqrt(2) if k else 1.)*(1j)**k
                asy=(2*np.pi*nu*np.sin(th))**-.5*2*(e(k)*np.conj(e(k2))*np.exp(-1j*(N*th-np.pi/4))).real
                worst=max(worst,abs(inner(n,k,k2,D)-asy)*D**1.5)
    print(f"n={n}: max over k,k'<=4 and three distances of |exact-asymptotic|*D^1.5 = {worst:.2f}")
