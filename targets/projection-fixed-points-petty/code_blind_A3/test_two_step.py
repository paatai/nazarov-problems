# Two-step map Phi^2 (nu -> law of the wedge of d-1 vectors, twice) near a direct sum R^m + R^n; exact enumeration in small cases (floating point tests, not part of the proofs).
import itertools, math, numpy as np
from test_E2_E3 import Hf
rng = np.random.default_rng(3); det = np.linalg.det
def cross(V):                                       # V: (..., d-1, d) -> functional y -> det(y, V)
    d = V.shape[-1]; return np.stack([(-1)**j*det(np.delete(V, j, -1)) if d > 2 else (-1)**j*np.delete(V, j, -1)[..., 0, 0] for j in range(d)], -1)
def Phi(X, a):
    d = X.shape[1]; T = np.array(list(itertools.product(range(len(X)), repeat=d-1))); v = cross(X[T]); w = np.prod(a[T], 1); k = np.abs(v).max(1) > 1e-13; return merge(v[k], w[k])
def merge(X, a):                                    # homogeneous of degree one, even: keep unit vectors up to sign with weights
    r = np.linalg.norm(X, axis=1); Y = X/r[:, None]; s = np.where(np.abs(Y) > 1e-9, np.sign(Y), 0); f = s[np.arange(len(Y)), np.argmax(np.abs(s) > 0, 1)]; Y = Y*f[:, None]
    key, inv = np.unique(np.round(Y, 9)+0., axis=0, return_inverse=True); return key, np.bincount(inv.ravel(), weights=a*r, minlength=len(key))
def Zdet(U, a): return a@Hf(U, a, U)
def lam_of(U, a):                                   # Phi_m^2(nu)=lambda nu, tested
    if U.shape[1] == 1: return 1/a.sum()
    X, b = Phi(*Phi(U, a)); r = [b[np.argmin(np.minimum(np.abs(X-u).sum(1), np.abs(X+u).sum(1)))]/c for u, c in zip(U, a)]; assert np.ptp(r) < 1e-9 and len(X) == len(U); return r[0]
def D(X, a, m, U1, a1, U2, a2): return a@np.minimum(Hf(U1, a1, X[:, :m])/Zdet(U1, a1), Hf(U2, a2, X[:, m:])/Zdet(U2, a2))
def polygon(N, eps=0.):                             # generating measure of a symmetric 2N-gon (always a solution in R^2)
    t = np.sort(rng.uniform(0, np.pi, N)) if eps else np.pi*np.arange(N)/N; return np.stack([np.cos(t), np.sin(t)], 1), (rng.uniform(.5, 1.5, N) if eps else np.ones(N))
def check(name, U1, a1, U2, a2, nb=6):
    m, n = U1.shape[1], U2.shape[1]; d = m+n; X = np.vstack([np.hstack([U1, np.zeros((len(U1), n))]), np.hstack([np.zeros((len(U2), m)), U2])]); a = np.concatenate([a1, a2]); Z1, Z2 = Zdet(U1, a1), Zdet(U2, a2)
    c, c1 = math.comb(d-1, n), math.comb(d-1, m); Lam = c**m*c1**n*Z1**n*Z2**m*lam_of(U1, a1)*lam_of(U2, a2); Y, b = Phi(*Phi(X, a)); tot = b.sum()/a.sum(); out = []
    for k in range(nb):                              # derivative of D(Phi^2(nu_L+eps delta_b)) at eps=0 by a small exact perturbation (D is linear in eps up to O(eps^2))
        p = np.concatenate([rng.normal(size=m), rng.normal(size=n)*np.exp(2*rng.normal())]) if k > 1 else np.concatenate([U1[0], (.01 if k else 1.)*U2[0]]); e = 1e-6
        Xb = np.vstack([X, p[None]]); ab = np.append(a, e); Fb = D(p[None], np.ones(1), m, U1, a1, U2, a2); out.append(D(*Phi(*Phi(Xb, ab)), m, U1, a1, U2, a2)/(e*Lam*Fb))
    print("%s: Phi^2(nu_L)=Lambda nu_L: %.10f (formula/enumeration); one bad point: D(Phi^2)/(Lambda D) = %s" % (name, Lam/tot, " ".join("%.4f" % o for o in out)), flush=True)
def deviations(name, U1, a1, U2, a2, dl):            # linear regime: every point of nu_L is split into two points with deviations +-delta t (means 0)
    m, n = U1.shape[1], U2.shape[1]; pts, w = [], []
    for u, c in zip(U1, a1):
        t = rng.normal(size=n)
        for s in (1, -1): pts.append(np.concatenate([u, s*dl*t])); w.append(c/2)
    for u, c in zip(U2, a2):
        t = rng.normal(size=m)
        for s in (1, -1): pts.append(np.concatenate([s*dl*t, u])); w.append(c/2)
    X, a = np.array(pts), np.array(w); Y, b = Phi(*Phi(X, a)); print("%s: symmetric small deviations %g: D(Phi^2 nu)/(lambda D(nu)) = %.4f" % (name, dl, D(Y, b, m, U1, a1, U2, a2)/D(X, a, m, U1, a1, U2, a2)*a.sum()/b.sum()), flush=True)
if __name__ == "__main__":
    seg = (np.ones((1, 1)), np.ones(1)); h, q = polygon(3), polygon(4, 1)
    check("hexagon + segment", *h, *seg); check("octagon (random) + segment", *q, *seg); check("square + segment (excluded case)", *polygon(2), *seg)
    for k in range(3): deviations("hexagon + segment", *h, *seg, 1e-4)
    deviations("octagon (random) + segment", *q, *seg, 1e-4)
    check("hexagon + square (R^4)", *h, *polygon(2), nb=4); check("hexagon + hexagon (R^4)", *h, *h, nb=4)
