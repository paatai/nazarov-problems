# Curated by Paata Ivanisvili
# N096, hostile audit: Lemma 1.3' (a): rank of P_q; P_x, d1P_x, d2P_x; P_x', d1P_x', d2P_x' in the harmonic polynomials of degree n, random and special triples.
# On the cone xi.xi=0 the elements are the binary forms Q_q^n, Q_x^{n-1}Q_v (v in R^3), Q_x'^{n-1}Q_v (v in R^3): rank of the 7 coefficient vectors of degree 2n.
import numpy as np
from numpy.polynomial import polynomial as pol
Q=lambda v: np.array([-v[0]+1j*v[1],2*v[2],v[0]+1j*v[1]])        # coefficients of t^2, st, s^2 of xi(s,t).v, xi=(s^2-t^2, i(s^2+t^2), 2st)
def power(a,k):
    r=np.array([1+0j])
    for _ in range(k): r=pol.polymul(r,a)
    return r
def smin(n,q,x,y):
    rows=[power(Q(q),n)]+[pol.polymul(power(Q(z),n-1),Q(e)) for z in (x,y) for e in np.eye(3)]; M=np.zeros((7,2*n+1),complex)
    for i,r in enumerate(rows): M[i,:len(r)]=r/np.linalg.norm(r)
    return np.linalg.svd(M,compute_uv=False)[-1]
rng=np.random.default_rng(0); u=lambda: (lambda v:v/np.linalg.norm(v))(rng.normal(size=3)); c=lambda a:np.array([np.cos(a),np.sin(a),0.])
for n in range(3,9):
    r=min(smin(n,u(),u(),u()) for _ in range(3000)); sp=[smin(n,c(0),c(np.pi/3),c(2*np.pi/3)),smin(n,*np.eye(3)),smin(n,c(0),c(np.pi/2),c(np.pi/4)),min(smin(n,c(0),c(a),c(b)) for a in np.arange(1,18)*np.pi/18 for b in np.arange(1,18)*np.pi/18 if a!=b)]
    print("n=%d (dimension %d): smallest singular value, random triples %.1e; three points at 60 degrees %.1e, orthogonal %.1e, 0-90-45 degrees %.1e, all multiples of 10 degrees on a great circle %.1e"%(n,2*n+1,r,*sp))
