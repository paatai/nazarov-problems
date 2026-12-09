"""Hostile audit B: independent checks of the elementary ingredients of constructor_B.md.

  (1) constants C_B, C_C, C_D (mpmath, at the stated parameters and by a grid search), Theorem A constant;
  (2) Lemma 2.6: J(K, d) <= min{1/((K+1)d), log(1+1/((K+1)d)) + 0.56} on a grid (mpmath quadrature);
  (3) the J-sums of Theorem B(c) and Theorem D (run rank offset l), in the form actually bounded in the proof:
      S(a, l, eps) = sum_{i=1}^a J(a-i, eps^2/(l+i))/(l+i)  <=  1/eps^2 + 2 log(1/eps) + 2.47;
  (4) the discrete Hilbert sum of Theorem C(c): (1/pi) sum_s 1/(a+s) sum_{k<a} 1/(s+k) <= (H_a/a + pi^2/6)/pi <= 0.8420;
  (5) E_1(1/2), Li_2(1), max_t [t log(1+1/t) + log(1+t)] on (0, 1/2], ||v_d - 1||_2^2 = d/(2+d);
  (6) Bessel constant 2 (Lemma 2.2): largest eigenvalue of the Gram matrix sinc(mu_k - mu_l) for 1-separated mu;
  (7) Lemma R for non-polynomial H^infty functions (mpmath, 30 digits).
Usage: nice -n 10 python3 checks_elementary.py > checks_elementary.txt
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
out = []


def log(s=""):
    print(s, flush=True)


kappa = 1 / (1 - mp.mpf(2) ** -0.5)


def E(eta):
    return 1 / (1 - mp.e ** (-eta))


def Lup(eps):
    return (1 / eps ** 2 + 2 * mp.log(1 / eps) + mp.mpf("2.47")) / mp.pi


LT0 = (1 + mp.pi ** 2 / 6) / mp.pi


def CB(eta, eps):
    r = 4 * kappa * eta + 2 * mp.sqrt(2) * eps
    return mp.inf if r >= 1 else (E(eta) + 2 * Lup(eps)) / (1 - r)


def CC(eta):
    r = 4 * kappa * eta
    return mp.inf if r >= 1 else (E(eta) + 2 * (mp.mpf("0.8420") + 2 * kappa ** 2 * eta)) / (1 - r)


def CD(eta, eps):
    r = 4 * kappa * eta + 2 * mp.sqrt(2) * eps
    L = Lup(eps) + mp.mpf("0.842") + 2 * kappa ** 2 * eta + mp.sqrt(2) * kappa * eps
    return mp.inf if r >= 1 else (E(eta) + 2 * L) / (1 - r)


log("(1) constants")
log(f"  kappa = {mp.nstr(kappa, 10)}, 4kappa = {mp.nstr(4*kappa, 8)}, 2kappa^2 = {mp.nstr(2*kappa**2, 8)}, "
    f"sqrt2 kappa = {mp.nstr(mp.sqrt(2)*kappa, 8)}, (1+pi^2/6)/pi = {mp.nstr(LT0, 10)}")
log(f"  at stated parameters: C_B(0.0171, 0.122) = {mp.nstr(CB(mp.mpf('0.0171'), mp.mpf('0.122')), 8)}, "
    f"C_C(0.0335) = {mp.nstr(CC(mp.mpf('0.0335')), 8)}, C_D(0.0167, 0.1201) = {mp.nstr(CD(mp.mpf('0.0167'), mp.mpf('0.1201')), 8)}")
best = {}
kf = float(kappa)
eta_g, eps_g = np.meshgrid(np.linspace(0.005, 0.07, 1301), np.linspace(0.05, 0.25, 2001), indexing="ij")
Ef = 1 / (1 - np.exp(-eta_g))
Lupf = (1 / eps_g ** 2 + 2 * np.log(1 / eps_g) + 2.47) / np.pi
rB = 4 * kf * eta_g + 2 * np.sqrt(2) * eps_g
with np.errstate(divide="ignore", invalid="ignore"):
    gB = np.where(rB < 1, (Ef + 2 * Lupf) / (1 - rB), np.inf)
    gD = np.where(rB < 1, (Ef + 2 * (Lupf + 0.842 + 2 * kf ** 2 * eta_g + np.sqrt(2) * kf * eps_g)) / (1 - rB), np.inf)
    eta1 = np.linspace(0.005, 0.07, 130001)
    rC = 4 * kf * eta1
    gC = np.where(rC < 1, (1 / (1 - np.exp(-eta1)) + 2 * (0.8420 + 2 * kf ** 2 * eta1)) / (1 - rC), np.inf)
for name, g, F in (("C_B", gB, CB), ("C_D", gD, CD)):
    i = np.unravel_index(np.argmin(g), g.shape)
    p = (eta_g[i], eps_g[i])
    best[name] = F(mp.mpf(p[0]), mp.mpf(p[1]))
    log(f"  grid minimum {name} = {mp.nstr(best[name], 8)} at (eta, eps) = ({p[0]:.5f}, {p[1]:.5f})")
i = np.argmin(gC)
best["C_C"] = CC(mp.mpf(eta1[i]))
log(f"  grid minimum C_C = {mp.nstr(best['C_C'], 8)} at eta = {eta1[i]:.5f}")
log(f"  Theorem A: C_B + C_C = {mp.nstr(best['C_B'] + best['C_C'], 8)}")

log("\n(2) Lemma 2.6 on a grid")


def J(K, d):
    f = lambda x: (1 - x) ** K / (x + d)
    pts = [0, min(mp.mpf(1), d), min(mp.mpf(1), 1 / mp.mpf(K + 1)), 1]
    pts = sorted(set(pts))
    return mp.quad(f, pts)


worst = (mp.inf, None)
for K in [0, 1, 2, 3, 5, 10, 30, 100, 1000, 10 ** 4, 10 ** 5]:
    for d in [1e-6, 1e-4, 1e-3, 1e-2, 0.05, 0.1, 0.3, 1.0, 3.0]:
        d = mp.mpf(d)
        j = J(K, d)
        b = min(1 / ((K + 1) * d), mp.log(1 + 1 / ((K + 1) * d)) + mp.mpf("0.56"))
        if b - j < worst[0]:
            worst = (b - j, (K, float(d), float(j), float(b)))
log(f"  min over grid of (bound - J) = {mp.nstr(worst[0], 6)} at (K, d, J, bound) = {worst[1]}")
log(f"  E_1(1/2) = {mp.nstr(mp.e1(0.5), 10)}")

log("\n(3) J-sums with delta = eps^2/(l+i) (the quantity bounded in Thm B(c), Thm D)")


def Jfast(K, d):
    # J(K,d) = int_0^1 r^K/(1-r+d) dr, via scipy for speed
    from scipy.integrate import quad
    return quad(lambda x: (1 - x) ** K / (x + d), 0, 1, limit=400,
                points=sorted({min(1.0, d), min(1.0, 1.0 / (K + 1))}))[0]


for eps in (0.05, 0.12, 0.2, 0.5, 0.9):
    bnd = 1 / eps ** 2 + 2 * np.log(1 / eps) + 2.47
    worst_ratio = 0
    rows = []
    for a in (1, 2, 3, 5, 10, 50, 200, 1000, 4000):
        for l in (0, 1, 3, 10, 100, 1000, 10 ** 4, 10 ** 6):
            S = sum(Jfast(a - i, eps ** 2 / (l + i)) / (l + i) for i in range(1, a + 1))
            worst_ratio = max(worst_ratio, S / bnd)
            if l in (0, 10 ** 4):
                rows.append((a, l, round(S, 4)))
    log(f"  eps={eps}: bound={bnd:.4f}; max S/bound over a<=4000, l<=1e6: {worst_ratio:.4f}; samples (a,l,S): {rows[-6:]}")

log("\n(4) Hilbert sum of Theorem C(c)")
from scipy.special import digamma
for a in (1, 2, 3, 10, 100, 1000, 10 ** 4, 10 ** 5):
    s = np.arange(1, 2 * 10 ** 7 + 1, dtype=float)
    inner = digamma(s + a) - digamma(s)
    tot = np.sum(inner / (a + s)) / np.pi
    # tail s > smax: inner <= a/s, so tail <= a/(pi smax)
    tail = a / (np.pi * s[-1])
    Ha = np.sum(1.0 / np.arange(1, a + 1))
    log(f"  a={a:6d}: sum = {tot:.6f} (+ tail <= {tail:.1e}); bound (H_a/a + pi^2/6)/pi = {(Ha / a + np.pi ** 2 / 6) / np.pi:.6f}")

log("\n(5) misc")
log(f"  Li2(1) = {mp.nstr(mp.polylog(2, 1), 12)}, pi^2/6 = {mp.nstr(mp.pi**2/6, 12)}")
t = np.linspace(1e-9, 0.5, 200001)
g = t * np.log1p(1 / t) + np.log1p(t)
log(f"  max_(0,1/2] t log(1+1/t)+log(1+t) = {g.max():.6f} at t={t[g.argmax()]:.4f} (claimed <= 0.955)")
for d in (0.01, 0.1, 1.0):
    th = np.linspace(-0.5, 0.5, 2 ** 20, endpoint=False)
    z = np.exp(2j * np.pi * th)
    v = (1 + z) / (1 + z + d)
    log(f"  ||v_d - 1||_2^2 numeric = {np.mean(np.abs(v - 1) ** 2):.10f}, d/(2+d) = {d / (2 + d):.10f}; max|v_d| on T = {np.abs(v).max():.6f}")

log("\n(6) Bessel constant (Lemma 2.2): max eigenvalue of [sinc(mu_k - mu_l)]")
rng = np.random.default_rng(11)
worst = 0
for trial in range(300):
    m = int(rng.integers(5, 400))
    kind = trial % 3
    if kind == 0:
        gaps = 1 + rng.exponential(0.05, size=m - 1)
    elif kind == 1:
        gaps = np.ones(m - 1); gaps[rng.integers(0, m - 1, size=max(1, m // 20))] += rng.random()
    else:
        gaps = 1 + rng.random(m - 1) * 0.01
    mu = np.r_[0.0, np.cumsum(gaps)]
    G = np.sinc(mu[:, None] - mu[None, :])
    ev = np.linalg.eigvalsh(G)
    worst = max(worst, ev[-1])
log(f"  max eigenvalue over 300 random 1-separated sets (m <= 400): {worst:.6f} (Selberg bound 2)")
for M in (50, 200, 800):
    mu = np.r_[np.arange(M), M - 1 + 1.5 + np.arange(M)]  # two blocks, shift 1/2
    ev = np.linalg.eigvalsh(np.sinc(mu[:, None] - mu[None, :]))
    log(f"  two blocks Z-run + (Z+1/2)-run, M={M}: eigenvalues in [{ev[0]:.4f}, {ev[-1]:.4f}]")

log("\n(7) Lemma R for non-polynomial h in H^infty (mpmath)")
tests = [
    ("exp(-0.3(1+z)/(1-z)) (singular inner)", lambda z: mp.e ** (-mp.mpf("0.3") * (1 + z) / (1 - z))),
    ("(1+z)/(1+z+0.01) * exp(-0.5 z)", lambda z: (1 + z) / (1 + z + mp.mpf("0.01")) * mp.e ** (-z / 2)),
    ("1/(2-z) + log((3+z)/2)", lambda z: 1 / (2 - z) + mp.log((3 + z) / 2)),
]
def lhs_singular(s, c=mp.mpf("0.3")):
    # boundary values exp(-c i cot(pi t)); substitute u = cot(pi t) on (0, 1/2] and use symmetry t -> -t
    f = lambda u: (mp.e ** (2j * s * mp.acot(u)) * mp.e ** (-1j * c * u)
                   + mp.e ** (-2j * s * mp.acot(u)) * mp.e ** (1j * c * u)) / (mp.pi * (1 + u ** 2))
    return mp.quadosc(f, [0, mp.inf], omega=c)


for k, (name, h) in enumerate(tests):
    for s in (mp.mpf("0.37"), mp.mpf("1.5"), mp.mpf("2.9"), mp.mpf(3), mp.mpf("7.25")):
        if k == 0:
            lhs = lhs_singular(s)
        else:
            lhs = mp.quad(lambda t: mp.e ** (2j * mp.pi * s * t) * h(mp.e ** (2j * mp.pi * t)), [-0.5, -0.25, 0, 0.25, 0.5])
        rhs = mp.sin(mp.pi * s) / mp.pi * mp.quad(lambda r: r ** (s - 1) * h(-r), [0, 0.5, 0.9, 0.99, 1])
        log(f"  {name:40s} s={mp.nstr(s, 4):5s}: |lhs-rhs| = {mp.nstr(abs(lhs - rhs), 3)}, |lhs| = {mp.nstr(abs(lhs), 6)}")
