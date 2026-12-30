# Curated by Paata Ivanisvili
# Test of Lemma 5.3: value and gradient of a spherical harmonic of degree n at m <= 4 points (no two equal or antipodal) are independent.
# Smallest singular value of the 3m x (2n+1) matrix in the orthonormal basis (rows: value/sqrt(var), two gradient components/sqrt(var)).
import numpy as np
from math import factorial,pi
def legendre_all(n,x):                      # normalized associated Legendre functions Pbar_n^m(x), m=0..n (stable recursion in m fixed)
    s=np.sqrt(1-x*x); P=np.zeros(n+1)
    for m in range(n+1):
        pmm=np.sqrt((2*m+1)/(4*pi)*np.prod([(2*k-1)/(2*k) for k in range(1,m+1)]))*s**m
        if m==n: P[m]=pmm; continue
        a,b=pmm,x*np.sqrt(2*m+3)*pmm
        for l in range(m+2,n+1): a,b=b,np.sqrt((4*l*l-1)/(l*l-m*m))*(x*b-np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1))*a)
        P[m]=b
    return P
def Y(n,p):
    x=p/np.linalg.norm(p); P=legendre_all(n,x[2]); ph=np.arctan2(x[1],x[0]); m=np.arange(1,n+1)
    return np.concatenate([[P[0]],np.sqrt(2)*P[1:]*np.cos(m*ph),np.sqrt(2)*P[1:]*np.sin(m*ph)])
def rows(n,p,h=1e-5):
    p=p/np.linalg.norm(p); u=np.cross(p,[.3,.5,.81]); u/=np.linalg.norm(u); v=np.cross(p,u)
    d=lambda w:(Y(n,p+h*w)-Y(n,p-h*w))/(2*h); c=np.sqrt((2*n+1)/(4*pi))
    return np.array([Y(n,p)/c,d(u)/(c*np.sqrt(n*(n+1)/2)),d(v)/(c*np.sqrt(n*(n+1)/2))])
rng=np.random.default_rng(2)
for n in (6,7,8,9,10,11,13):
    best=9; arg=None
    for it in range(1500):
        k=it%3; m=4
        if k==0: pts=rng.normal(size=(m,3))
        elif k==1: t=np.sort(rng.uniform(0,pi,m)); pts=np.stack([np.cos(t),np.sin(t),0*t+1e-9],1) @ np.linalg.qr(rng.normal(size=(3,3)))[0]     # on one great circle
        else: z=rng.uniform(-1,1); t=rng.uniform(0,2*pi,m); pts=np.stack([np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t),0*t+z],1) @ np.linalg.qr(rng.normal(size=(3,3)))[0]
        q=pts/np.linalg.norm(pts,axis=1)[:,None]; g=abs(q @ q.T)-np.eye(m)*2
        if g.max()>np.cos(1.0/n*2.0): continue      # keep d* >= 2/n
        s=np.linalg.svd(np.vstack([rows(n,x) for x in q]),compute_uv=False)[-1]
        if s<best: best,arg=s,k
    print('n =',n,' smallest singular value for d* >= 2/n:',round(best,5),' configuration type',arg)
