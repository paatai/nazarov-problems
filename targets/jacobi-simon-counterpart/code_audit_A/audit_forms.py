# Curated by Paata Ivanisvili
"""Independent check of the cubic symbol (Lemma 4.2) and of the quartic lower bounds (Prop. 7.1, Lemma 9.1, Prop. 11.1).

Method: multilinear extraction in the algebra C[xi_1..xi_d]/(xi_l^2) (basis = subsets of {1..d}, product of disjoint subsets).
x_j = sum_l xi_l e^{i phi_l j}; the density of H_A at site n=0 is expanded; coefficient of xi_1...xi_d = d! c^_d(phi).
Nothing from the constructor's scripts is used."""
import numpy as np, itertools, math, sys

class Alg:
    def __init__(s, d):
        s.d = d; s.N = 1 << d
        s.pairs = [(a, b) for a in range(s.N) for b in range(s.N) if a & b == 0]
        s.ia = np.array([p[0] for p in s.pairs]); s.ib = np.array([p[1] for p in s.pairs]); s.ic = s.ia | s.ib
    def mul(s, x, y):
        out = np.zeros(s.N, complex)
        np.add.at(out, s.ic, x[s.ia] * y[s.ib])
        return out
    def one(s):
        o = np.zeros(s.N, complex); o[0] = 1; return o

def svec(coefA):
    """4 sin^2 f * A(2cos f) = sum s_k cos kf"""
    m = len(coefA) - 1; K = m + 2; M = 4 * K + 8
    f = 2 * np.pi * np.arange(M) / M
    v = 4 * np.sin(f) ** 2 * np.polyval(coefA[::-1], 2 * np.cos(f))
    c = np.fft.fft(v).real / M
    s = np.zeros(K + 1); s[0] = c[0]; s[1:] = 2 * c[1:K + 1]
    return s

def sym(coefA, phis):
    """returns c^_d(phi_1..phi_d) (density at n=0: -s0 log p_0 - 1/2 sum s_k/k <T_k(J)e_0,e_0>)"""
    d = len(phis); alg = Alg(d); s = svec(coefA); K = len(s) - 1
    def x(j):
        o = np.zeros(alg.N, complex)
        for l in range(d): o[1 << l] = np.exp(1j * phis[l] * j)
        return o
    W = K + 1
    p = {n: alg.one() + x(2 * n) / 2 for n in range(-W, W + 2)}
    q = {n: x(2 * n + 1) for n in range(-W, W + 2)}
    def J(v):
        out = {}
        for n, c in v.items():
            for m, co in ((n - 1, p[n]), (n, q[n]), (n + 1, p[n + 1])) if -W < n < W else ():
                out[m] = out.get(m, 0) + alg.mul(co, c)
        return out
    e0 = {0: alg.one()}
    T0 = {0: 2 * alg.one()}; T1 = J(e0)
    dens = np.zeros(alg.N, complex)
    # log p_0
    t = p[0].copy(); t[0] = 0; pw = t.copy(); lg = np.zeros(alg.N, complex)
    for k in range(1, d + 1):
        lg += (-1) ** (k + 1) / k * pw
        pw = alg.mul(pw, t)
    dens -= s[0] * lg
    a, b = T0, T1
    dens -= 0.5 * s[1] * b.get(0, 0)
    for k in range(2, K + 1):
        c = J(b)
        for n, v in a.items(): c[n] = c.get(n, 0) - v
        a, b = b, c
        dens -= 0.5 * s[k] / k * b.get(0, 0)
    return dens[alg.N - 1] / math.factorial(d)

def afun(coefA, f): return np.polyval(coefA[::-1], 2 * np.cos(f))
def kap(sig, f): return 1 / np.tan(f / 2) if sig == 0 else np.tan(f / 2)
def inpi(x, tol=1e-9): return abs((x / np.pi) - round(x / np.pi)) < tol
def mod2pi(x):
    x = x % (2 * np.pi)
    return 0.0 if abs(x - 2 * np.pi) < 1e-9 else x

def poly_from_zeros(zs, extra=None):
    c = np.array([1.0])
    for z, m in zs:
        for _ in range(m): c = np.convolve(c, [-z, 1.0])
    if extra is not None: c = np.convolve(c, extra)
    return c

class Form:
    """F(zeta,[U,W]) for the angles th (interior) and optional 0, pi"""
    def __init__(self, coefA, th, ends=()):
        self.A = coefA; self.th = list(th); self.ends = list(ends)
        self.om = [t for t in th] + [-t for t in th] + list(ends)
        n = len(self.om); self.nI = 2 * len(th)
        self.res = []
        for w in itertools.combinations_with_replacement(range(n), 4):
            if inpi(sum(self.om[i] for i in w)):
                cnt = math.factorial(4)
                for i in set(w): cnt //= math.factorial(w.count(i))
                self.res.append((w, cnt * sym(coefA, [self.om[i] for i in w])))
        self.b = {}
        for i in range(self.nI):
            for j in range(self.nI):
                for sig in (0, 1):
                    w = mod2pi(self.om[i] + self.om[j] + sig * np.pi)
                    key = round(w, 7)
                    self.b.setdefault(key, []).append((i, j, kap(sig, self.om[i]) * kap(sig, self.om[j])))
    def zvec(self, z, ends=()):
        return np.concatenate([z, np.conj(z), np.array(ends, complex)])
    def L4(self, z, ends=()):
        v = self.zvec(np.asarray(z, complex), ends)
        return sum(c * v[w[0]] * v[w[1]] * v[w[2]] * v[w[3]] for w, c in self.res)
    def bsum(self, z, ends=()):
        v = self.zvec(np.asarray(z, complex), ends); r = 0
        for w, L in self.b.items():
            bb = -sum(k * v[i] * v[j] for i, j, k in L) / 8
            r += afun(self.A, w) * abs(bb) ** 2
        return r
    def F(self, z, ends=()):
        return 0.5 * self.L4(z, ends) - 0.5 * self.bsum(z, ends)

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    print("== Lemma 4.2: 12*c3 + sum a prod kappa (should be 0)")
    worst = 0
    for t in range(40):
        A = rng.normal(size=rng.integers(1, 7))
        f1, f2 = rng.uniform(-3, 3, 2)
        for sig in (0, 1):
            f = [f1, f2, sig * np.pi - f1 - f2]
            c3 = sym(A, f)
            rhs = -sum(afun(A, f[i]) * np.prod([kap(sig, f[l]) for l in range(3) if l != i]) for i in range(3)) / 12
            worst = max(worst, abs(c3 - rhs) / (1 + abs(rhs)))
        c2 = sym(A, [f1, -f1]) - afun(A, f1); c2p = sym(A, [f1, np.pi - f1])
        worst = max(worst, abs(c2), abs(c2p))
    print("max relative error", worst)

    print("== Lemma 9.1: F = A''(x0)/2 |zeta|^4 for a single frequency, special and generic angles")
    for th in (np.pi / 3, np.pi / 4, np.pi / 2, 2 * np.pi / 3, 3 * np.pi / 4, 0.7, 1.9, np.pi / 5, np.pi / 6):
        for mult in (2, 4, 6):
            x0 = 2 * np.cos(th)
            A = poly_from_zeros([(x0, mult)], extra=np.convolve([1.3, 0.4, 0.2], [2.0, -0.3, 0.5]))
            Fm = Form(A, [th]); A2 = 2 * (np.polyval(np.polyder(np.polyder(A[::-1])), x0)) / 2
            vals = [Fm.F([np.exp(1j * t)]) for t in rng.uniform(0, 6.28, 4)]
            L = [Fm.L4([np.exp(1j * t)]).real for t in rng.uniform(0, 6.28, 2)]
            print("th/pi=%.4f mult=%d  A''/2=%.6f  F=" % (th / np.pi, mult, A2 / 2), np.round(np.real(vals), 6), " |Im|<%.1e" % max(abs(np.imag(vals))), " L4", np.round(L, 4))

    print("== Prop 7.1: F - sum D|z|^4/(4 sin^2) for several frequencies (min over random zeta), normalized by |z|^4")
    sets = [[0.7, 1.9], [np.pi / 3, 2 * np.pi / 3], [np.pi / 4, 3 * np.pi / 4], [0.6, 1.2], [0.6, np.pi - 0.6], [np.pi / 2, np.pi / 4],
            [0.5, 1.5], [np.pi / 5, 2 * np.pi / 5, 3 * np.pi / 5], [np.pi / 4, np.pi / 2, 3 * np.pi / 4], [0.4, 0.8, 1.2], [0.5, 1.1, 2.3], [np.pi/7, 3*np.pi/7, 5*np.pi/7]]
    for ths in sets:
        for extra in (None, [1.5, 0.7, 0.4]):
            A = poly_from_zeros([(2 * np.cos(t), 2) for t in ths], extra=None if extra is None else np.array(extra))
            Fm = Form(A, ths)
            D = [2 * np.sin(t) ** 2 * np.polyval(np.polyder(np.polyder(A[::-1])), 2 * np.cos(t)) for t in ths]
            low = 1e9; im = 0; rel = 1e9
            for _ in range(3000):
                z = rng.normal(size=len(ths)) + 1j * rng.normal(size=len(ths))
                z *= rng.random(len(ths)) ** 2; z /= np.linalg.norm(z)
                f = Fm.F(z); lb = sum(d * abs(zz) ** 4 / (4 * np.sin(t) ** 2) for d, zz, t in zip(D, z, ths))
                low = min(low, f.real - lb); im = max(im, abs(f.imag)); rel = min(rel, f.real / lb)
            print("angles/pi", np.round(np.array(ths) / np.pi, 4), "extra", extra is not None, " min(F-lower bound)=%.3e  min ratio=%.6f |Im F|<%.1e" % (low, rel, im))
