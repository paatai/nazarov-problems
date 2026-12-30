# Curated by Paata Ivanisvili
# Flat cell problem: g odd, doubly periodic, m(u) one free odd number per rational direction.
# E_xi = sum_{z+e=xi} (z.u)(e.u) c_z c_e + 2 m(u) |xi| c_xi = 0 for all xi != 0,  u = xi/|xi|, g = sum c_xi sin(xi.y)-type (hat g = i c, c odd)
# minimise sum |xi|^{2 sigma} E_xi^2 / (mean |grad g|^2)^2 by Levenberg-Marquardt.
import numpy as np, sys
from math import gcd
def setup(N, k1, k2):
    R = np.array([k1, k2], float)
    half = []
    for a in range(-3*N, 3*N+1):
        for b in range(-3*N, 3*N+1):
            if (a, b) == (0, 0): continue
            if not (a > 0 or (a == 0 and b > 0)): continue
            v = a*R[0]+b*R[1]
            if v @ v <= N*N+1e-9: half.append((a, b))
    half2 = []
    for a in range(-6*N, 6*N+1):
        for b in range(-6*N, 6*N+1):
            if (a, b) == (0, 0): continue
            if not (a > 0 or (a == 0 and b > 0)): continue
            v = a*R[0]+b*R[1]
            if v @ v <= 4*N*N+1e-9: half2.append((a, b))
    return R, np.array(half), np.array(half2)
class Flat:
    def __init__(s, N, k1=(1, 0), k2=(0, 1), sigma=1.0):
        s.R, s.H, s.X = setup(N, k1, k2)
        s.N = N
        s.n = len(s.H); s.M = len(s.X)
        s.idx = {tuple(h): i for i, h in enumerate(s.H)}
        s.hv = s.H @ s.R; s.xv = s.X @ s.R
        s.hl = np.linalg.norm(s.hv, axis=1); s.xl = np.linalg.norm(s.xv, axis=1)
        s.u = s.xv/s.xl[:, None]
        s.w = s.xl**sigma
        # index tables for xi - z and xi + z
        def look(p):
            t = tuple(p)
            if t in s.idx: return s.idx[t], 1.0
            t = (-t[0], -t[1])
            if t in s.idx: return s.idx[t], -1.0
            return 0, 0.0
        im = np.zeros((s.M, s.n), int); sm = np.zeros((s.M, s.n)); ip = im.copy(); sp = sm.copy()
        for i, x in enumerate(s.X):
            for j, h in enumerate(s.H):
                im[i, j], sm[i, j] = look(x-h)
                ip[i, j], sp[i, j] = look(x+h)
        zu = s.hv @ s.u.T          # n x M
        s.zu = zu.T              # M x n : z.u
        dm = (s.xl[:, None]-s.zu); dp = (s.xl[:, None]+s.zu)
        s.Cm = s.zu*dm*sm; s.Cp = s.zu*dp*sp; s.im = im; s.ip = ip
        s.self = np.array([s.idx.get(tuple(x), -1) for x in s.X])
        prim = {}
        s.dirn = np.zeros(s.M, int)
        for i, x in enumerate(s.X):
            g = gcd(abs(x[0]), abs(x[1])); p = (x[0]//g, x[1]//g)
            s.dirn[i] = prim.setdefault(p, len(prim))
        s.nd = len(prim)
    def quad(s, c):
        A = s.Cm*c[s.im]+s.Cp*c[s.ip]     # dE/dc = 2A (quadratic part), E = A c
        return A
    def best_m(s, c, Eq):
        cx = np.where(s.self >= 0, c[s.self], 0.0)
        L = 2*s.xl*cx
        num = np.bincount(s.dirn, s.w**2*L*Eq, s.nd); den = np.bincount(s.dirn, s.w**2*L*L, s.nd)
        m = np.where(den > 1e-300, -num/np.maximum(den, 1e-300), 0)
        return m, L
    def resid(s, c, mfun=None):
        A = s.quad(c); Eq = A @ c
        if mfun is None: m, L = s.best_m(c, Eq); mm = m[s.dirn]
        else: mm = mfun; cx = np.where(s.self >= 0, c[s.self], 0.0); L = 2*s.xl*cx
        E = Eq+mm*L
        J = 2*A
        rows = np.nonzero(s.self >= 0)[0]
        J[rows, s.self[rows]] += 2*s.xl[rows]*mm[rows]
        # variation of m (Kaufman-type projection): remove component along L in each direction
        en = 2*np.sum(s.hl**2*c**2)*0.5*2   # mean |grad g|^2 = sum over full lattice |xi|^2 c^2 = 2 sum_half
        r = s.w*E
        if mfun is None:
            wl = s.w*L
            den = np.bincount(s.dirn, wl*wl, s.nd)
            WJ = s.w[:, None]*J
            G = np.zeros((s.nd, s.n)); np.add.at(G, s.dirn, wl[:, None]*WJ)
            WJ = WJ-wl[:, None]*(G/np.maximum(den, 1e-300)[:, None])[s.dirn]
        else: WJ = s.w[:, None]*J
        en = 2*np.sum(s.hl**2*c**2)
        den_grad = 4*s.hl**2*c
        rn = r/en
        Jn = WJ/en-np.outer(r, den_grad)/en**2
        return rn, Jn, mm, E, en
def LM(F, c, it=200, mfun=None, verbose=False):
    lam = 1e-2
    r, J, m, E, en = F.resid(c, mfun); f = r @ r
    for k in range(it):
        A = J.T @ J; g = J.T @ r
        D = np.diag(A).copy()+1e-12
        ok = False
        for t in range(12):
            d = np.linalg.solve(A+lam*np.diag(D+np.mean(D)*1e-3), -g)
            c2 = c+d
            r2, J2, m2, E2, en2 = F.resid(c2, mfun); f2 = r2 @ r2
            if f2 < f: ok = True; break
            lam *= 4
        if not ok: break
        rel = (f-f2)/f
        c, r, J, m, E, en, f = c2/np.sqrt(en2), r2, J2, m2, E2, en2, f2
        r, J, m, E, en = F.resid(c, mfun)
        lam = max(lam/5, 1e-12)
        if rel < 1e-7 or f < 1e-26: break
    return c, f, m, E
if __name__ == "__main__":
    N = int(sys.argv[1]); lat = sys.argv[2]; sigma = float(sys.argv[3]); seeds = int(sys.argv[4])
    k2 = (0, 1) if lat == 'sq' else (-0.5, np.sqrt(3)/2)
    F = Flat(N, (1, 0), k2, sigma)
    print("N", N, "unknowns", F.n, "equations", F.M, "directions", F.nd, flush=True)
    best = []
    for sd in range(seeds):
        rng = np.random.default_rng(sd)
        c = rng.normal(size=F.n)*np.exp(-F.hl/ (1+2*rng.random()))/F.hl
        c /= np.sqrt(2*np.sum(F.hl**2*c**2))
        c, f, m, E = LM(F, c)
        spec = [np.sqrt(2*np.sum((F.hl**2*c**2)[(F.hl > a) & (F.hl <= a+1)])) for a in range(0, N)]
        best.append((f, sd))
        print(sd, "f=%.4e" % f, "grad spectrum by shells:", " ".join("%.1e" % x for x in spec), flush=True)
    best.sort(); print(best[:5])
