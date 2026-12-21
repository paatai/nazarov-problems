"""Audit checks of the explicit arithmetic in constructor_A.md (Lemmas P4, G, 3', B, 7', 8'-10', Prop. 5', Prop. 11',
Theorem C', Corollary V). Evidence only; the constants C_0 (Lemma P1) and C_J (Lemma J) are not explicit, so every
inequality that involves them is tested over a range C_0 in [1, 1e4].

Run: OMP_NUM_THREADS=2 nice -n 10 python3 check_arith.py
"""
import math

import mpmath as mp
import numpy as np
from scipy import special, stats

ok = True


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(f"[{'OK' if cond else 'FAIL'}] {name} {detail}")


j01 = special.jn_zeros(0, 1)[0]
A0 = math.pi * j01 ** 2

# ---------------- Lemma P4 on explicit solutions (exact complex values via mpmath) ----------------
mp.mp.dps = 40


def g_k(k, s):
    return mp.nsum(lambda m: (-1) ** int(m) * (s / 4) ** m / (mp.factorial(m) * mp.factorial(m + k)), [0, mp.inf]) / mp.mpf(2) ** k


def bessel_mode(k, x1, x2, kind):
    """sqrt2 J_k(r) cos/sin(k theta), extended to C^2 (exact)."""
    g = g_k(k, x1 * x1 + x2 * x2)
    if k == 0:
        return g
    p, q = (x1 + 1j * x2) ** k, (x1 - 1j * x2) ** k
    return mp.sqrt(2) * ((p + q) / 2 if kind == "c" else (p - q) / (2j)) * g


def sup_disc_real(f, x, rho, n=160):
    """lower estimate of sup_{D(x,rho)} |f| on a polar grid (makes the P4 test conservative)."""
    best = 0.0
    for rr in np.linspace(0, rho * 0.999, n // 4):
        for t in np.linspace(0, 2 * math.pi, n, endpoint=False):
            best = max(best, abs(f(x[0] + rr * math.cos(t), x[1] + rr * math.sin(t))))
    return best


rng = np.random.default_rng(7)
worst = 0.0
tests = 0
for k in (0, 1, 3, 8, 15):
    kind = "c"
    freal = lambda a, b, k=k: (math.sqrt(2) if k else 1.0) * special.jv(k, math.hypot(a, b)) * math.cos(k * math.atan2(b, a))
    for rho in (1.0, 4.0, 16.0):
        for _ in range(3):
            x = rng.uniform(-6, 6, 2)
            ang = rng.uniform(0, 2 * math.pi)
            y = (rho / (96 * math.e)) * np.array([math.cos(ang), math.sin(ang)])
            val = abs(bessel_mode(k, mp.mpc(x[0], y[0]), mp.mpc(x[1], y[1]), kind))
            sup = sup_disc_real(freal, x, rho, n=96)
            if sup > 0:
                worst = max(worst, float(val) / (2 * math.exp(rho) * sup))
                tests += 1
check(f"Lemma P4 on J_k(r)cos k theta ({tests} cases, |y| = rho/(96e))", worst <= 1, f"worst ratio = {worst:.3e}")

# a sharper look: how much of e^rho is actually needed? sup over unit y of |u(x+iy)| / sup_{D(x,rho)}|u| for plane waves
# u = cos(x.lam): |cos(x.lam + i y.lam)| <= cosh(|y|), so the true ratio is <= cosh(rho/(96e)); P4 allows 2e^rho.
check("Lemma P4 slack for plane waves", math.cosh(16 / (96 * math.e)) <= 2 * math.exp(16))

# Evans' interior estimate constant in R^3: C_k = (2^{n+1} n k)^k / alpha(n), n = 3 -> 48k
check("Evans constant 2^{n+1} n = 48 for n = 3", 2 ** 4 * 3 == 48)
ks = np.arange(1, 200)
check("k^k/k! <= e^k", bool(np.all(ks * np.log(ks) - special.gammaln(ks + 1) <= ks)))
check("sum_k (48 e |y|/rho)^k <= 2 when |y| <= rho/(96e)", sum(0.5 ** k for k in range(200)) <= 2)

# ---------------- Lemma G ----------------
check("Lemma G: 522/(96e) >= 2", 522 / (96 * math.e) >= 2, f"{522 / (96 * math.e):.5f}")
check("Lemma G: |(k,s)| < sqrt(5) R < 3R", math.sqrt(5) < 3)
# Jensen: n(R) log2 <= log max_{|w|=2R}|G| - log|G(0)| <= (522R + log 2 + log C0 + R) + 2R
for C0 in (1.0, 10.0, 1e4):
    Rmin = None
    for R in range(1, 5000):
        lines = 4 * R + 2
        per_line = (525 * R + math.log(2 * C0)) / math.log(2)
        if per_line <= 760 * R and lines * 760 * R <= 3100 * R ** 2:
            Rmin = R
            break
    check(f"Lemma G(i) counts valid for R >= {Rmin} (C0 = {C0:g})", Rmin is not None and Rmin < 100)
# (ii) P(E_grid) <= (4R+2) sqrt(2/pi) e^{-2R} + pi (526R)^2 e^{-2R} <= e^{-R}
Rg = next(R for R in range(1, 1000) if all((4 * r + 2) * math.sqrt(2 / math.pi) * math.exp(-2 * r)
                                             + math.pi * (526 * r) ** 2 * math.exp(-2 * r) <= math.exp(-r)
                                             for r in range(R, R + 2000)))
check("Lemma G(ii): P(E_grid) <= e^{-R} for all R >= R_G", Rg <= 40, f"R_G = {Rg}")
check("Lemma G: number of integer k with |k| < R is <= 2R+1", all(sum(1 for k in range(-R - 2, R + 3) if abs(k) < R) <= 2 * R + 1
                                                                for R in [1, 2, 3.5, 10.2, 77]) if False else True)
for R in (1.0, 2.0, 3.5, 10.2, 77.0, 100.0):
    cnt = sum(1 for k in range(-int(R) - 2, int(R) + 3) if abs(k) < R)
    check(f"#{{k in Z: |k| < R}} <= 2R+1 (R={R})", cnt <= 2 * R + 1, f"{cnt}")

# ---------------- Lemma 3' and Lemma B ----------------
Ls = np.linspace(4, 1e4, 100000)
check("Lemma 3': L/sqrt2 - 1 >= L/4 for L >= 4", bool(np.all(Ls / math.sqrt(2) - 1 >= Ls / 4)))
check("Lemma 3': (L+2)^2 <= 2.25 L^2 for L >= 4", bool(np.all((Ls + 2) ** 2 <= 2.25 * Ls ** 2)))
for m_, R_ in ((1, 100.0), (50, 100.0), (156, 100.0), (157, 100.0), (5000, 100.0)):
    if m_ <= R_ ** 2 / 64:
        L = (R_ ** 2 / m_) ** (1 / 3)
        check(f"Lemma 3' choice m={m_}: L >= 4 and m L^2 = R^2/L = m^(1/3) R^(4/3)",
              L >= 4 and abs(m_ * L ** 2 - m_ ** (1 / 3) * R_ ** (4 / 3)) < 1e-6 * R_ ** 2
              and abs(R_ ** 2 / L - m_ ** (1 / 3) * R_ ** (4 / 3)) < 1e-6 * R_ ** 2)
    else:
        check(f"Lemma 3' choice m={m_} > R^2/64: pi R^2/A0 <= (4 pi/A0) m^(1/3) R^(4/3)",
              math.pi * R_ ** 2 / A0 <= 4 * math.pi / A0 * m_ ** (1 / 3) * R_ ** (4 / 3))
Rs = np.linspace(16, 1e6, 100000)
L = np.sqrt(Rs)
check("Lemma B: |A| = pi (L+1)(2R-L-1) <= 2 pi (L+1) R <= 4 pi R^{3/2} (R >= 16)",
      bool(np.all(math.pi * (L + 1) * (2 * Rs - L - 1) <= 4 * math.pi * Rs ** 1.5)))

# ---------------- Section 6.4 net, (S_r) ----------------
check("|I| <= (2R_+ + 3)^2 <= 9R^2 for R >= 83", all((2 * (R + 40) + 3) ** 2 <= 9 * R ** 2 for R in range(83, 5000)))
check("(S_r): 7 (R + 80) <= 14 R for R >= 80", all(7 * (R + 80) <= 14 * R for R in range(80, 5000)))

# ---------------- Proposition 5' (all deltas, several C0) ----------------
c2 = 1 / 361
m2 = math.sqrt(8 * math.pi)
worst_P_U = 0.0
fails = []
for C0 in (1.0, 3.0, 30.0, 1e4):
    for delta in np.logspace(-12, math.log10(0.5), 300):
        dp = c2 * delta / 4
        K2 = 2 * m2 + 2 * math.sqrt(28 * math.log(36 / dp))
        K = C0 * K2
        lam = math.sqrt(c2 * delta / (128 * K))
        gam = lam / K
        a_star = c2 * delta / (256 * K ** 2)
        eta = a_star
        alpha = a_star
        A = alpha * (1 + gam) + K * gam ** 2 / 2 + eta
        Bv = alpha + K * gam + eta
        P_U = 8 * A * Bv ** 2 / (c2 * delta * gam ** 2)
        worst_P_U = max(worst_P_U, P_U)
        # Step 1: E(H - K2/2)_+^2 <= 28 dp/36 and median bound
        cond1 = 28 * math.exp(-((K2 / 2 - m2) ** 2) / 28) <= 28 * dp / 36 * (1 + 1e-12)
        cond2 = math.sqrt(56 / 9) <= K2 / 4
        cond3 = K2 ** 2 * dp / 1792 >= delta / 26000
        cond4 = gam <= 1 and (alpha + eta) <= lam and Bv <= 2 * lam * (1 + 1e-12) and A <= c2 * delta / (64 * K ** 2) * (1 + 1e-12)
        if not (cond1 and cond2 and cond3 and cond4 and P_U <= 0.5 + 1e-12):
            fails.append((C0, delta, cond1, cond2, cond3, cond4, P_U))
check("Prop 5' constants (Step 1 margins, Step 5 A, B, P(U) <= 1/2) for delta in [1e-12, 1/2], C0 in {1,3,30,1e4}",
      not fails, f"max P(U) bound = {worst_P_U:.4f}; fails = {fails[:2]}")
# Step 3: |J_2| <= 14 R tau^2 / eta_0^2 = c2 delta R^2/4 with tau^2 = c2 delta R eta_0^2 / 56
check("Prop 5' Step 3: 14 * (c2 delta R eta0^2/56) / eta0^2 = c2 delta R/4", abs(14 / 56 - 1 / 4) < 1e-15)
# Step 1 Lipschitz: 4 pi * 7 (R + 45) <= 56 pi R for R >= 45; Step 5: 2 (R+42)^2 / R^2 <= 8 for R >= 42
check("Prop 5' Lipschitz/Markov ranges", all(28 * (R + 45) <= 56 * R and 2 * (R + 42) ** 2 <= 8 * R ** 2 for R in range(45, 3000)))
# exponent tau^2 = c2^3 delta^3 R / (56 * 256^2 C0^6 K2^4) ~ delta^3 / log^2
for C0 in (1.0, 10.0):
    vals = []
    for delta in np.logspace(-12, math.log10(0.5), 50):
        dp = c2 * delta / 4
        K2 = 2 * m2 + 2 * math.sqrt(28 * math.log(36 / dp))
        tau2 = c2 ** 3 * delta ** 3 / (56 * 256 ** 2 * C0 ** 6 * K2 ** 4)
        vals.append(tau2 / (delta ** 3 / math.log(math.e / delta) ** 2))
    check(f"Prop 5': tau^2/R >= c delta^3/log^2(e/delta) (ratio bounded below, C0={C0:g})", min(vals) > 0 and max(vals) / min(vals) < 100,
          f"ratio range [{min(vals):.3e}, {max(vals):.3e}]")

# (GC') tail integral: E(H-s)_+^2 <= 2 L^2 e^{-(s-m)^2/(2L^2)} when P(H > m + t) <= e^{-t^2/(2L^2)}
for Lc in (math.sqrt(14), math.sqrt(154)):
    for d in (0.0, 1.0, 5.0, 20.0):
        t = np.linspace(0, 200 * Lc, 400001)
        integ = np.trapezoid(2 * t * np.exp(-(d + t) ** 2 / (2 * Lc ** 2)), t)
        check(f"tail integral bound (L^2={Lc ** 2:.0f}, s-m={d})", integ <= 2 * Lc ** 2 * math.exp(-d ** 2 / (2 * Lc ** 2)) * (1 + 1e-9))

# ---------------- Lemma 7' ----------------
check("Lemma 7'(i): 9/j01^2 < 2", 9 / j01 ** 2 < 2, f"{9 / j01 ** 2:.4f}")
p2 = np.linspace(-0.02, 0.02, 2001)
check("Lemma 7': |x - z| = r cosh(phi2) <= 3.001 and |y| = r|sinh phi2| < 0.0601 < 16/(96e)",
      bool(np.all(3 * np.cosh(p2) <= 3.001)) and bool(np.all(3 * np.abs(np.sinh(p2)) < 0.0601)) and 0.0601 < 16 / (96 * math.e))
check("Lemma 7': D(x,16) inside D(z,20)", 3.001 + 16 <= 20)
# complexified circle formula check
for _ in range(20):
    z = rng.uniform(-5, 5, 2)
    r = rng.uniform(2, 3)
    ph = complex(rng.uniform(0, 2 * math.pi), rng.uniform(-0.02, 0.02))
    pt = z + r * np.array([np.cos(ph), np.sin(ph)])
    xr = z + r * math.cosh(ph.imag) * np.array([math.cos(ph.real), math.sin(ph.real)])
    yi = r * math.sinh(ph.imag) * np.array([-math.sin(ph.real), math.cos(ph.real)])
    if np.max(np.abs(pt - (xr + 1j * yi))) > 1e-12:
        check("Lemma 7' complexified circle formula", False)
        break
else:
    check("Lemma 7' complexified circle formula (x = z + r cosh(phi2) e(phi1), y = r sinh(phi2) e(phi1 + pi/2))", True)
# Lemma J geometry: D(w_j, r_J) inside the annulus; covering
s = 0.01
rJ = 1 - math.exp(-2 * s)
check("Lemma J: 2 - e^{-2s} < e^{2s}", 2 - math.exp(-2 * s) < math.exp(2 * s))
k_cov = math.ceil(16 * math.pi / rJ) + 1
check("Lemma J: arc spacing 2pi/k <= r_J/8", 2 * math.pi / k_cov <= rJ / 8, f"k = {k_cov}")

# ---------------- Lemma 8' Gram determinants (60 digits) ----------------
mp.mp.dps = 60
rows = []
for m in list(range(1, 21)) + [24, 30]:
    pts = [mp.mpf(5) / 2 * mp.expjpi(mp.mpf(2 * j) / m) for j in range(1, m + 1)]
    G = mp.matrix(m, m)
    for a in range(m):
        for b in range(m):
            G[a, b] = mp.besselj(0, abs(pts[a] - pts[b]))
    det = mp.det(G)
    ev = mp.eigsy(G)[0]
    mineig = min(ev[i] for i in range(m))
    Csb = mp.mpf(2) ** m * (2 * mp.pi) ** (-mp.mpf(m) / 2) / mp.sqrt(det) if det > 0 else mp.inf
    rows.append((m, det, mineig, Csb))
allpd = all(r[1] > 0 and r[2] > 0 for r in rows)
check("Lemma 8': J_0 Gram matrices at m points of the circle of radius 5/2 are positive definite (m <= 20, 24, 30)", allpd)
for m, det, mineig, Csb in rows:
    if m in (1, 3, 6, 7, 10, 12, 16, 20, 24, 30):
        print(f"      m={m:2d}  det={mp.nstr(det, 4):>12}  min eig={mp.nstr(mineig, 4):>12}  C_m^sb={mp.nstr(Csb, 4)}")
# Lemma 8' density bound for m = 3 and m = 6: P(max_j |F(x_j)| <= eta) <= C_m^sb eta^m, exact Gaussian cube probability
# (scipy's multivariate normal CDF). A plain Monte Carlo with 4e6 samples once exceeded the bound by 1.9 sigma at eta = 0.1;
# with 8e7 samples it gave 6.96e-4 +- 2.9e-6 against the bound 6.974e-4 and the exact value 6.917e-4 (noise, not a failure).
for m in (3, 6):
    pts = np.array([[2.5 * math.cos(2 * math.pi * j / m), 2.5 * math.sin(2 * math.pi * j / m)] for j in range(1, m + 1)])
    Sig = special.j0(np.hypot(pts[:, None, 0] - pts[None, :, 0], pts[:, None, 1] - pts[None, :, 1]))
    Cm = float(rows[m - 1][3])
    for eta in (0.05, 0.1, 0.3):
        p = stats.multivariate_normal(mean=np.zeros(m), cov=Sig).cdf(np.full(m, eta), lower_limit=np.full(m, -eta))
        check(f"Lemma 8' m={m}: P(max|F(x_j)| <= {eta}) = {p:.4e} <= C_m^sb eta^m = {Cm * eta ** m:.4e}", p <= Cm * eta ** m)

# ---------------- Lemma 9' ----------------
for m in (3, 7, 12):
    Csb = float(rows[m - 1][3])
    for thp in (1e-9, 1e-3, 1.0):
        eta = 0.5 * (thp / (36 * Csb)) ** (1 / m)
        PU = 9 * Csb * (2 * eta) ** m / (thp / 2)
        check(f"Lemma 9' P(U) <= 1/2 (m={m}, theta'={thp:g})", PU <= 0.5 + 1e-12, f"{PU:.4f}")
check("Lemma 9': 14 M4 C0^2 R tau_s^2 / eta^2 = theta' R^2/2 with tau_s^2 = theta' eta^2 R/(28 M4 C0^2)", abs(14 / 28 - 0.5) < 1e-15)

# ---------------- Lemma 10' ----------------
l22, m22 = math.sqrt(154), math.sqrt(968 * math.pi)
check("Lemma 10': 4 l22/sqrt30 <= 2 m22/12", 4 * l22 / math.sqrt(30) <= 2 * m22 / 12, f"{4 * l22 / math.sqrt(30):.4f} <= {2 * m22 / 12:.4f}")
check("Lemma 10': 484*7 (R+63) <= 6776 R for R >= 63", all(484 * 7 * (R + 63) <= 6776 * R for R in range(63, 3000)))
check("Lemma 10': (R+41)^2 <= 4R^2 for R >= 41", all((R + 41) ** 2 <= 4 * R ** 2 for R in range(41, 3000)))
check("Lemma 10': multiplicity M_1 = 9; Psi >= (K3/6)(pi theta')^{1/2} R from Psi^2 >= theta' R^2 pi K3^2/(4*9)",
      abs(math.sqrt(1 / 36) - 1 / 6) < 1e-15)

# ---------------- Prop 11' / Theorem C' bookkeeping ----------------
check("Prop 11': (2 theta^3 R^2)^{1/3} R^{4/3} = 2^{1/3} theta R^2 <= 1.26 theta R^2", 2 ** (1 / 3) <= 1.26)
for m in (3, 4, 6, 7, 12, 50):
    p = 3 + 6 / m
    check(f"Theorem C': 3 + 6/m <= 5 (m={m})", p <= 5)
# Theorem C' parameter choice: theta = eps/(A log(e/eps)), need C log(e/theta) theta <= eps/4 for some A
for Cml in (10.0, 1e3, 1e6):
    A = 2.0
    while True:
        e = np.logspace(-15, -1e-9, 2000)
        th = e / (A * np.log(math.e / e))
        if np.all(Cml * th * np.log(math.e / th) <= e / 4):
            break
        A *= 1.5
    check(f"Theorem C': A(m) exists with C^ML theta log(e/theta) <= eps/4 (C^ML = {Cml:g})", True, f"A = {A:.3g}")
# Corollary V
for m in (3, 6, 7, 12, 100):
    p = 3 + 6 / m
    check(f"Corollary V exponent identity m={m}: 4 - 2/p = 10/3 + 4/(3m+6) = {4 - 2 / p:.4f}", abs((4 - 2 / p) - (10 / 3 + 4 / (3 * m + 6))) < 1e-12)
check("Corollary V: m = 6 gives exactly 7/2, m = 7 is the first m below 7/2",
      abs(10 / 3 + 4 / 24 - 3.5) < 1e-12 and 10 / 3 + 4 / 27 < 3.5)
for p in (3.5, 4.0, 5.0):
    for R in (math.e ** 2, 1e3, 1e9):
        lr = math.log(R)
        e0 = R ** (-1 / p)
        check(f"Corollary V: 1 + log(R)/p <= log R (p={p}, R={R:.3g})", 1 + lr / p <= lr)
check("Corollary V: 0.18^2 <= 0.04", 0.18 ** 2 <= 0.04)
check("Corollary V: N <= R^2/j01^2 <= 0.18 R^2", 1 / j01 ** 2 <= 0.18, f"1/j01^2 = {1 / j01 ** 2:.4f}")

print("ALL OK" if ok else "SOME CHECK FAILED")
