"""Curated by Paata Ivanisvili
Theorem 1(a).  (1) value of |g-o|/diam for the limit body (delta -> 0) of the example, against the claimed lower bound;
(2) the two consequences for 3 <= d <= 400;  (3) c_d by bisection, against (d-2)/(d-1);
(4) direct Monte Carlo for one body K_delta: centroid, diameter, containment in the unit ball.  Evidence only."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
rng = np.random.default_rng(11)
def bound(d, k): return np.sqrt((k-1)/(2*(k+1)))*(d-k+1)/(d-k+2)
def simplex(k):                                    # k unit vectors in R^{k-1} with scalar products -1/(k-1)
    A = np.eye(k)-1/k; U = np.linalg.svd(A)[0][:, :k-1]; Y = A@U
    return Y/np.linalg.norm(Y, axis=1)[:, None]
def limit_value(d, k, N=400000):
    lam = rng.dirichlet(np.ones(k), N); y2 = (k*(lam**2).sum(1)-1)/(k-1); r = np.sqrt(1-y2); p = d-k+1
    w = r**p; m = np.mean(w*r)/np.mean(w)
    return np.sqrt((k-1)/(2*k))*p/(p+1)*m
print("(1)  d  k   example(limit)   bound")
for d, k in ((3,2),(4,2),(4,3),(5,3),(8,5),(15,8),(40,20),(100,51)): print(f"   {d:3d} {k:3d}   {limit_value(d,k):.6f}      {bound(d,k):.6f}")
ok1 = all(max(bound(d,k) for k in range(2,d)) > (d-1)/(d+3)/np.sqrt(2) for d in range(3,401))
ok1b = all(bound(d,(d+1)//2 if d % 2 else d//2+1) > (d-1)/(d+3)/np.sqrt(2) for d in range(3,401))
ok2 = all(abs(bound(d,3)-(d-2)/(2*(d-1))) < 1e-12 for d in range(4,401))
print("(2) bound > (d-1)/(sqrt2 (d+3)):", ok1, " with the k of the proof:", ok1b, "  k=3 gives (d-2)/(2(d-1)):", ok2)
def diff(g, d):
    eta = (d+1)*g/d
    v = quad(lambda u: (np.cos(u)-g)*np.cos(u)**(d-2)*np.sin(u)**2, 0, np.arccos(eta), epsabs=1e-16, epsrel=1e-12)[0]
    return v*(d-1)*d*(d+1)-eta**d
print("(3)  d     c_d      (d-2)/(d-1)   scaled difference at (d-2)/(d-1)")
for d in (2,3,4,5,6,7,8,10,20,50): 
    c = brentq(diff, 1e-3, d/(d+1)-1e-12, args=(d,)); print(f"   {d:3d}  {c:.6f}   {(d-2)/(d-1):.6f}   {diff((d-2)/(d-1),d):+.5f}")
def body(d, k, delta, N):
    Y = simplex(k); out = []
    while sum(map(len, out)) < N:
        M = 400000; y = rng.dirichlet(np.ones(k), M)@Y; t = rng.random(M)**(1/(d-k+1)); m = d-k
        z = rng.normal(size=(M, m)); z *= (rng.random(M)**(1/m)/np.linalg.norm(z, axis=1))[:, None]; z *= (delta*t)[:, None]
        P = np.column_stack([t, y, z]); out.append(P[(P**2).sum(1) <= 1])
    return np.concatenate(out)[:N], Y
d, k, delta = 5, 3, 0.05; P, Y = body(d, k, delta, 300000); g = P.mean(0); D = np.sqrt(2*k/(k-1))
V = np.zeros((k, d)); V[:, 1:k] = Y; A = np.vstack([V, P[np.argsort(-(P**2).sum(1))[:3000]]])
dm = np.sqrt(((A[:, None, :]-A[None, :, :])**2).sum(-1)).max()
print(f"(4) d=5 k=3 delta=0.05: |g|/D = {np.linalg.norm(g)/D:.5f} (bound {bound(d,k):.5f}), sampled diameter {dm:.6f} <= {D:.6f}, g = {np.round(g,4)}")
