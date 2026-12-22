# Curated by Paata Ivanisvili
"""Hostile test of Theorem 1: quotient ||F^||_{L^q(S)} / (A_{n,k} ||F||_{L^p(S)}), p = n/(n-k), q = n/k (it must be <= 1).

Independent of the proof: F^ is computed from the multipliers of the Fourier transform on spherical harmonics,
  (|x|^{-n+k} Y_l(x/|x|))^ = gamma_l |xi|^{-k} Y_l(xi/|xi|),  gamma_l = (-i)^l pi^{n/2-k} Gamma((k+l)/2)/Gamma((n-k+l)/2).
(1) zonal functions (Gegenbauer polynomials, all degrees, complex coefficients);
(2) functions invariant under O(a) x O(b), a+b=n (Jacobi polynomials, even degrees): non-convex bodies with spikes or dents;
(3) n=3, k=1 (and real k): functions without any symmetry, full spherical harmonics.
In (1), (2) also a maximization by the fixed point iteration F -> |F^|^{q-2} conj-type step (power method for the dual pair)."""
import numpy as np
from scipy.special import gammaln, eval_jacobi, roots_jacobi, sph_harm_y
rng = np.random.default_rng(20261222)

def gam(l, n, k):
    return (-1j)**(l % 4)*np.exp((n/2-k)*np.log(np.pi)+gammaln((k+l)/2)-gammaln((n-k+l)/2))

def omega(n): return 2*np.pi**(n/2)/np.exp(gammaln(n/2))
def Aconst(n, k): return np.exp((n/2-k)*np.log(np.pi)+gammaln(k/2)-gammaln((n-k)/2))*omega(n)**(2*k/n-1)

class Zonal:
    """basis of zonal harmonics (type 'z') or O(a)xO(b)-invariant harmonics (type (a,b)); weights: probability measure"""
    def __init__(s, n, typ, L, M=None):
        s.n = n; M = M or 4*L+40
        if typ == 'z':
            al = be = (n-3)/2; s.deg = np.arange(L+1)
        else:
            a, b = typ; al, be = b/2-1, a/2-1; s.deg = 2*np.arange(L+1)      # t = |y|^2 - |z|^2, y in R^a, z in R^b
        t, w = roots_jacobi(M, al, be); s.t = t; s.w = w/w.sum()
        P = np.array([eval_jacobi(j, al, be, t) for j in range(L+1)])
        s.P = P/np.sqrt((P**2*s.w).sum(1))[:, None]
    def norm(s, f, r): return (omega(s.n)*(np.abs(f)**r*s.w).sum())**(1/r)
    def ft(s, f, k): return ((s.P*s.w)@f*gam(s.deg, s.n, k))@s.P
    def quot(s, f, k): return s.norm(s.ft(f, k), s.n/k)/(Aconst(s.n, k)*s.norm(f, s.n/(s.n-k)))

def test(n, k, typ, L=60, trials=400, its=60):
    Z = Zonal(n, typ, L); best = 0; besti = 0; p, q = n/(n-k), n/k
    for j in range(trials):
        kind = j % 4
        if kind == 0:   # random complex trigonometric-type function
            c = (rng.normal(size=L+1)+1j*rng.normal(size=L+1))*np.exp(-rng.uniform(.05, 1)*np.arange(L+1)); f = c@Z.P
        elif kind == 1: # positive star body with smooth bumps or dents
            f = np.ones_like(Z.t)
            for _ in range(rng.integers(1, 4)):
                f = f+rng.uniform(-.9, 6)*np.exp(-(Z.t-rng.uniform(-1, 1))**2*rng.uniform(2, 60))
            f = np.abs(f)**(n-k)+0j
        elif kind == 2: # sign changing or complex phase times a positive function
            f = np.exp(rng.normal()*Z.t+rng.normal()*Z.t**2)*np.exp(1j*rng.normal()*2*Z.t)
        else:           # near the extremals: powers of affine functions of t (t**2 for zonal: ellipsoids), perturbed
            e = rng.uniform(-.9, 3); base = 1+e*(Z.t**2 if typ == 'z' else (1+Z.t)/2)
            f = base**(-(n-k)/2)*(1+.1*rng.normal()*Z.t+.1j*rng.normal()*Z.t**2)
        f = (Z.P*Z.w)@f@Z.P                     # projection to degree <= L: quadrature is then exact for the pairing
        best = max(best, Z.quot(f, k))
        g = f
        for _ in range(its):                    # g -> projection of |g^|^{q-2} g^ , transformed back by the adjoint: monotone ascent
            h = Z.ft(g, k); h = np.abs(h)**(q-2)*h; m = ((Z.P*Z.w)@h*np.conj(gam(Z.deg, n, k)))@Z.P
            g = np.abs(m)**(q-2)*m
            g = (Z.P*Z.w)@g@Z.P; g = g/np.abs(g).max()
        besti = max(besti, Z.quot(g, k))
    e = [(1+c*(Z.t**2 if typ == 'z' else (1+Z.t)/2))**(-(n-k)/2)+0j for c in (-.5, .7, 2)]
    print('n=%d k=%-4g %-7s random: max quotient %.6f; after ascent %.9f; ellipsoids %s' % (n, k, typ, best, besti, ' '.join('%.9f' % Z.quot(f, k) for f in e)), flush=True)

if __name__ == '__main__':
    import sys          # optional argument 'last': only the last case, n = 3, k = 0.6 without symmetry
    for n, k in () if 'last' in sys.argv else ((5, 2), (7, 3), (3, 1), (7, 2), (9, 4), (3, 1.3), (4, 1.9), (2, .7)):
        if n > 2: test(n, k, 'z')
        for a in range(1, n//2+1):
            if n > 2: test(n, k, (a, n-a), L=40, trials=200)
    # (3) n = 3 without symmetry
    Lm = 24; x, w = np.polynomial.legendre.leggauss(60); ph = np.arange(120)*2*np.pi/120; TH, PH = np.meshgrid(np.arccos(x), ph, indexing='ij'); W = (np.repeat(w[:, None], 120, 1)*2*np.pi/120).ravel()
    idx = [(l, m) for l in range(Lm+1) for m in range(-l, l+1)]; Y = np.array([sph_harm_y(l, m, TH, PH).ravel() for l, m in idx]); dg = np.array([l for l, m in idx])
    X = np.array([np.sin(TH)*np.cos(PH), np.sin(TH)*np.sin(PH), np.cos(TH)]).reshape(3, -1)
    for k in (.6,) if 'last' in sys.argv else (1, 1.3, .6):
        n = 3; p, q = n/(n-k), n/k; best = besti = 0; G = gam(dg, n, k)
        nrm = lambda f, r: (np.abs(f)**r*W).sum()**(1/r)
        quo = lambda f: nrm(((np.conj(Y)*W)@f*G)@Y, q)/(Aconst(n, k)*nrm(f, p))
        for j in range(40 if 'last' in sys.argv else 120):
            if j % 2:
                f = sum(rng.normal()*np.exp(rng.uniform(1, 12)*(X.T@(v/np.linalg.norm(v))-1)) for v in rng.normal(size=(5, 3)))+.3*rng.normal()+1j*rng.normal()*X[0]
            else:
                f = (np.abs(1+sum(rng.uniform(-.5, 3)*np.exp(-8*(1-(X.T@(v/np.linalg.norm(v)))**2)) for v in rng.normal(size=(4, 3)))))**(n-k)+0j
            f = ((np.conj(Y)*W)@f)@Y; best = max(best, quo(f)); g = f
            for _ in range(25):
                h = ((np.conj(Y)*W)@g*G)@Y; h = np.abs(h)**(q-2)*h; m = ((np.conj(Y)*W)@h*np.conj(G))@Y; g = np.abs(m)**(q-2)*m; g = ((np.conj(Y)*W)@g)@Y; g /= np.abs(g).max()
            besti = max(besti, quo(g))
        M = np.diag([1, 1.7, .6]); e = ((X*(M@X)).sum(0))**(-(n-k)/2)+0j
        print('n=3 k=%g no symmetry: random max quotient %.6f; after ascent %.8f; an ellipsoid with three different axes %.8f' % (k, best, besti, quo(e)), flush=True)
