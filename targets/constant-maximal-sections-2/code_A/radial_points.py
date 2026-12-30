# Curated by Paata Ivanisvili
# Singular points of the characteristic foliation on Sigma = {a=0} for random odd harmonic polynomials phi of degree <= L.
# a(theta,u) = <grad phi(theta),u> - m(u); X: theta->tau (u fixed), V: u->tau (theta fixed), H: theta->u, u->-theta.
import numpy as np, sys
from sphere_lm import legendre_all
def coeffs(L, rng, decay):
    c = {}
    for k in range(3, L+1, 2):
        for m in range(0, k+1):
            c[(k, m, 0)] = rng.normal()*decay**(k-3)/k
            if m: c[(k, m, 1)] = rng.normal()*decay**(k-3)/k
    return c
class Fun:
    # homogeneous harmonic polynomial sums evaluated through jets by finite differences of an accurate evaluator
    def __init__(s, c, L): s.c = c; s.L = L
    def val(s, q, mult=None):
        q = np.atleast_2d(q); r = np.linalg.norm(q, axis=1); q = q/r[:, None]
        P, sn = legendre_all(s.L, np.clip(q[:, 2], -1, 1)); b = np.arctan2(q[:, 1], q[:, 0]); out = np.zeros(len(q))
        for (k, m, t), v in s.c.items():
            w = v if mult is None else v*mult[k]
            out += w*P[(k, m)]*(np.cos(m*b) if t == 0 else np.sin(m*b))
        return out
def P0(n):
    from math import comb
    return 0.0 if n % 2 else (-1)**(n//2)*comb(n, n//2)/2.0**n
def run(L, seed, decay, nstart=400):
    rng = np.random.default_rng(seed); c = coeffs(L, rng, decay); F = Fun(c, L)
    mu = {k: k*P0(k-1) for k in range(1, L+1, 2)}
    h = 2e-3
    def frame(g, al, be, ga):
        # right multiplication: small rotations in the (theta,tau), (u,tau), (theta,u) planes
        th, u, ta = g
        def rot(p, q, x): return np.cos(x)*p+np.sin(x)*q, np.cos(x)*q-np.sin(x)*p
        th, ta = rot(th, ta, al); u, ta = rot(u, ta, be); th, u = rot(th, u, ga)
        return th, u, ta
    def a(gs):
        th = np.array([g[0] for g in gs]); u = np.array([g[1] for g in gs])
        d = 1e-3
        dp = (8*(F.val(th*np.cos(d)+u*np.sin(d))-F.val(th*np.cos(d)-u*np.sin(d)))-(F.val(th*np.cos(2*d)+u*np.sin(2*d))-F.val(th*np.cos(2*d)-u*np.sin(2*d))))/(12*d)
        return dp-F.val(u, mu)
    def derivs(g):
        pts = [(0, 0, 0)]; e = np.eye(3)
        for i in range(3): pts += [tuple(h*e[i]), tuple(-h*e[i])]
        for i, j in [(0, 1), (0, 2), (1, 2)]: pts += [tuple(h*(e[i]+e[j])), tuple(-h*(e[i]+e[j])), tuple(h*(e[i]-e[j])), tuple(h*(e[j]-e[i]))]
        v = a([frame(g, *p) for p in pts]); f0 = v[0]
        g1 = np.array([(v[1+2*i]-v[2+2*i])/(2*h) for i in range(3)])
        H = np.zeros((3, 3))
        for i in range(3): H[i, i] = (v[1+2*i]+v[2+2*i]-2*f0)/h**2
        for n, (i, j) in enumerate([(0, 1), (0, 2), (1, 2)]):
            q = v[7+4*n:11+4*n]; H[i, j] = H[j, i] = (q[0]+q[1]-q[2]-q[3])/(4*h*h)
        return f0, g1, H
    found = []
    for st in range(nstart):
        Q, _ = np.linalg.qr(rng.normal(size=(3, 3))); th, u = Q[0], Q[1]; g = (th, u, np.cross(th, u))
        ok = False
        for it in range(25):
            f0, g1, H = derivs(g)
            r = np.array([f0, g1[0], g1[1]]); J = np.array([g1, H[0], H[1]])
            if np.linalg.norm(r) < 1e-7: ok = True; break
            try: d = -np.linalg.solve(J, r)
            except Exception: break
            nd = np.linalg.norm(d)
            if nd > 0.3: d *= 0.3/nd
            g = frame(g, *d)
        if not ok: continue
        key = np.concatenate([np.outer(g[0], g[0]).ravel(), np.outer(g[1], g[1]).ravel()])
        if any(np.linalg.norm(key-k) < 1e-3 for k, _ in found): continue
        th, u, ta = g; d = 2e-3
        def sec(w): return (F.val(th*np.cos(d)+w*np.sin(d))[0]+F.val(th*np.cos(d)-w*np.sin(d))[0]-2*F.val(th)[0])/d**2
        phuu, phtt = sec(u), sec(ta)
        mth = (F.val(u*np.cos(d)+th*np.sin(d), mu)[0]-F.val(u*np.cos(d)-th*np.sin(d), mu)[0])/(2*d)
        mtt = (F.val(u*np.cos(d)+ta*np.sin(d), mu)[0]+F.val(u*np.cos(d)-ta*np.sin(d), mu)[0]-2*F.val(u, mu)[0])/d**2
        t1, t2 = phtt+mth, phuu+mth
        det = t1*(t2-t1)-(F.val(u, mu)[0]+mtt)*H[0, 0]
        found.append((key, (t1, t2, det)))
    return found
if __name__ == "__main__":
    L = int(sys.argv[1]); decay = float(sys.argv[2])
    for sd in range(int(sys.argv[3])):
        R = run(L, sd, decay, int(sys.argv[4]))
        ell = [r[1] for r in R if r[1][2] > 0]; hyp = [r for r in R if r[1][2] < 0]
        s = sorted([(t2-t1)/(2*t2) for t1, t2, d in ell])
        print("seed", sd, "elliptic (mod signs)", len(ell), "hyperbolic", len(hyp), "chi(Sigma)/4 =", len(ell)-len(hyp), "s*:", " ".join("%.2f" % x for x in s), flush=True)
