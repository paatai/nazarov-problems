# Hostile audit, N077: independent checks (evidence only) of the elementary constants in constructor_A.md,
# an adversarial search against Lemma 7, and an exact evaluation of the cross-block integral of Lemma 6.
# Single-threaded; run: OMP_NUM_THREADS=1 python3 check_lemmas.py
import math
import numpy as np
import mpmath as mp
from scipy.special import erf

mp.mp.dps = 30
rng = np.random.default_rng(20261208)


def lemma1():
    print("== Lemma 1 (X ~ Exp(1))")
    worst = {"a": 0, "b": 0, "c": 0}
    for e in [0.5, 0.4, 0.3, 0.2, 0.1, 0.05, 1e-2, 1e-3, 1e-4, 1e-6]:
        e = mp.mpf(e)
        Ea = mp.quad(lambda x: mp.log(1 + e**2 / x) * mp.e**(-x), [0, e**2, 1, mp.inf])
        Eb = mp.quad(lambda x: mp.log(1 + e**2 / x)**2 * mp.e**(-x), [0, e**2, 1, mp.inf])
        ba = e**2 * (2 * mp.log(1 / e) + 2)
        worst["a"] = max(worst["a"], float(Ea / ba))
        worst["b"] = max(worst["b"], float(Eb / (5 * e**2)))
        print("  eps=%-8s c_eps=%.4e bound(a)=%.4e ratio=%.3f | E rho^2=%.4e 5eps^2=%.4e ratio=%.3f"
              % (mp.nstr(e, 3), Ea, ba, Ea / ba, Eb, 5 * e**2, Eb / (5 * e**2)))
    for a in [0.25, 0.2, 0.1, 0.03, 1e-2, 1e-3, 1e-4, 1e-6, 1e-9]:
        a = mp.mpf(a)
        v = mp.log(mp.quad(lambda x: mp.sqrt(1 + a / x) * mp.e**(-x), [0, a, 1, mp.inf]))
        b = a * (mp.log(1 / a) / 2 + 2.07)
        worst["c"] = max(worst["c"], float(v / b))
        print("  a=%-8s log E(1+a/X)^(1/2)=%.5e bound(c)=%.5e ratio=%.3f" % (mp.nstr(a, 3), v, b, v / b))
    # (d): sup_x |x_1|/(|x|^2+eps^2) = 1/(2 eps), attained at x=(eps,0)
    e = 0.01
    xs = np.linspace(0, 0.1, 200001)
    print("  (d) eps=0.01: max x/(x^2+eps^2) =", xs[np.argmax(xs / (xs**2 + e**2))], "->", (xs / (xs**2 + e**2)).max(), " 1/(2eps) =", 1 / (2 * e))
    print("  worst ratios (must be <=1):", worst)


def f5_f10_schur():
    print("== (F5) eps_l, (F10) phi, Schur integral")
    for l in [3, 3.5, 4, 5, 6, 8, 10]:
        a = mp.mpf(l)**2 / 2
        th = mp.nsum(lambda j: mp.e**(-a * j * j), [-mp.inf, mp.inf])
        epsl = th**2 - 1
        print("  l=%-4s eps_l=%.6e  eps_l*e^{l^2/2}=%.5f" % (l, epsl, epsl * mp.e**a))
    xs = [mp.mpf(k) / 1000 for k in range(-500, 501) if k != 0]
    r = max((mp.loggamma(1 + x) + mp.euler * x) / (mp.zeta(2) * x * x) for x in xs)
    rmin = min((mp.loggamma(1 + x) + mp.euler * x) for x in xs)
    print("  max phi(x)/(zeta(2)x^2) on |x|<=1/2: %.4f ; min phi = %.3e (>=0)" % (r, rmin))
    for eta in [0.3, 0.1, 0.01]:
        eta = mp.mpf(eta)
        S = mp.pi * eta**2 + 2 * mp.pi * (1 + eta * mp.sqrt(mp.pi / 2))
        print("  Schur integral eta=%s: %.4f (<=9)" % (eta, S))
    print("  Lemma 7 constant 8(4/e)^3/6 = %.4f (<=4.3)" % (8 * (4 / mp.e)**3 / 6))
    # (F3): int k dm = pi zeta(3)/4 and k(y) <= (pi^2/24) e^{-|y|^2}
    I = mp.pi * mp.quad(lambda s: mp.polylog(2, mp.e**(-s)), [0, mp.inf]) / 4
    print("  int k dm = %.12f ; pi zeta(3)/4 = %.12f" % (I, mp.pi * mp.zeta(3) / 4))
    worst = max(mp.polylog(2, mp.mpf(x) / 1000) / (mp.mpf(x) / 1000 * mp.zeta(2)) for x in range(1, 1001))
    print("  max Li2(x)/(x Li2(1)) on (0,1]: %.6f (<=1)" % worst)


def lemma7_adversarial(ntrials=20000):
    """Search for Y and mu violating |Lambda(mu)-mu EY-mu^2 VarY/2| <= 4.3 c^{5/4} (|mu|/a)^3, c=E e^{a|Y|}, |mu|<=a/4."""
    print("== Lemma 7 adversarial search (%d random discrete laws)" % ntrials)
    best = 0.0
    arg = None
    for t in range(ntrials):
        k = rng.integers(2, 6)
        scale = 10 ** rng.uniform(-1, 2)
        y = rng.standard_normal(k) * scale
        if rng.random() < 0.5:
            y = np.abs(y) * rng.choice([-1, 1])
        w = rng.dirichlet(np.ones(k) * 10 ** rng.uniform(-2, 1))
        a = 10 ** rng.uniform(-2, 1)
        logc = np.log(np.sum(w * np.exp(a * np.abs(y) - (a * np.abs(y)).max()))) + (a * np.abs(y)).max()
        m = np.sum(w * y)
        v = np.sum(w * (y - m) ** 2)
        for frac in [0.25, 0.2, 0.1, 0.05]:
            for sgn in [1, -1]:
                mu = sgn * frac * a
                z = mu * y
                lam = np.log(np.sum(w * np.exp(z - z.max()))) + z.max()
                err = abs(lam - mu * m - 0.5 * mu * mu * v)
                if err <= 0:
                    continue
                logratio = math.log(err) - (math.log(4.3) + 1.25 * logc + 3 * math.log(abs(mu) / a))
                if logratio > math.log(best + 1e-300):
                    best = math.exp(logratio)
                    arg = (y.round(3).tolist(), w.round(3).tolist(), a, mu)
    print("  max err/bound = %.4f (must be <= 1); arg: %s" % (best, arg))
    # a sharpness-type family: two-point law {0, x} with small weight, the regime where c is moderate
    best2 = 0.0
    for x in np.logspace(-1, 3, 400):
        for pw in np.logspace(-8, -0.3, 200):
            a = 1.0
            logc = np.logaddexp(np.log1p(-pw), np.log(pw) + a * x)
            mu = a / 4
            lam = np.logaddexp(np.log1p(-pw), np.log(pw) + mu * x)
            m = pw * x
            v = pw * (1 - pw) * x * x
            err = abs(lam - mu * m - 0.5 * mu * mu * v)
            if err > 0:
                best2 = max(best2, math.exp(math.log(err) - (math.log(4.3 / 64) + 1.25 * logc)))
    print("  two-point family {0,x}: max err/bound = %.4f" % best2)


def lemma6_exact():
    """Exact cross-block integral sum_{k != k'} int_{Q'_k} int_{Q'_k'} e^{-|z-w|^2/2}, using factorization over coordinates."""
    print("== Lemma 6 exact cross-block integrals vs |B| 8 pi L e^{-w^2/2}/w")

    def I1(a1, b1, a2, b2):
        # int_{a1}^{b1} int_{a2}^{b2} exp(-(x-y)^2/2) dy dx in closed form
        def G(u):  # antiderivative twice: int int e^{-u^2/2}
            return u * math.sqrt(math.pi / 2) * erf(u / math.sqrt(2)) + math.exp(-u * u / 2)
        return G(b1 - a2) - G(b1 - b2) - G(a1 - a2) + G(a1 - b2)

    for (L, w, nb) in [(4.0, 2.0, 5), (8.0, 3.0, 5), (10.0, 4.0, 6), (6.0, 1.0, 4), (20.0, 6.0, 4)]:
        ks = [(i, j) for i in range(nb) for j in range(nb)]
        iv = {i: (L * i + w / 2, L * i + L - w / 2) for i in range(nb)}
        tot = 0.0
        for k in ks:
            for kp in ks:
                if k == kp:
                    continue
                tot += I1(*iv[k[0]], *iv[kp[0]]) * I1(*iv[k[1]], *iv[kp[1]])
        bound = len(ks) * 8 * math.pi * L * math.exp(-w * w / 2) / w
        print("  L=%5.1f w=%4.1f |B|=%3d : cross integral=%.4e  bound=%.4e  ratio=%.3f" % (L, w, len(ks), tot, bound, tot / bound))
    # lattice counts of Lemma 6 (general 0<w<L, ell<=L); N_ell is a sup over translates, the count is ell-periodic in y
    worst = 0.0
    for _ in range(400):
        L = rng.uniform(1, 40)
        w = rng.uniform(0, L)
        ell = rng.uniform(0.3, L)
        n = int(L / ell) + 3
        ii, jj = np.meshgrid(np.arange(-n, n + 1), np.arange(-n, n + 1))
        for y0 in np.linspace(0, ell, 13, endpoint=False):
            for y1 in np.linspace(0, ell, 13, endpoint=False):
                gx = y0 + ell * ii.ravel()
                gy = y1 + ell * jj.ravel()
                inQ = (gx >= 0) & (gx < L) & (gy >= 0) & (gy < L)
                inQp = (gx >= w / 2) & (gx <= L - w / 2) & (gy >= w / 2) & (gy <= L - w / 2)
                frame = np.sum(inQ & ~inQp)
                worst = max(worst, frame / (4 * L * (w + 2 * ell) / ell**2), np.sum(inQp) / (4 * L * L / ell**2))
    print("  lattice counts: max count/bound over 400 random (L, w, ell) x 169 translates = %.3f (<=1)" % worst)


if __name__ == "__main__":
    lemma1()
    f5_f10_schur()
    lemma7_adversarial()
    lemma6_exact()
