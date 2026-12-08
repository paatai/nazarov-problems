"""Independent numerical checks for the hostile audit of constructor_A.md (evidence only).

Single-threaded; run:  OMP_NUM_THREADS=1 python3 audit_checks.py > audit_checks_out.txt
Sections:
  1  kappa = int rho log rho (Section 8.2) and the ratio 35/18 (Remark L.1)
  2  sharp fourth-moment constant of the Theorem L random model (Step 2 claims <= 56)
  3  degree-d hypercontractive ratio on a small torus versus the bound 9^d (Cor L_d)
  4  Prop F (circle Nazarov-Olevskii construction): exact grid computation and block counts
  5  Amit-Olevskii Q_n: |Q_n cap I| <= 6|I|/n for |I| > 1/N (Prop D remark)
  6  Lemma S with A_j = 2: separation of Lambda^(2) and the density bound
  7  torus concentration (Section 8.2) by Monte Carlo
  8  Theorem L Step 3 identities with J = 2 (three levels), trapezoid rule exact for band-limited integrands
  9  Nazarov's dyadic condition D(Sigma) for {0,+-k_j} (bounded) and for Lambda^[2] (unbounded)
 10  periodic gaps by nested intervals (Hadamard, degree 2, fast Riesz skeleton), exact rationals
"""
import itertools
import math
from fractions import Fraction

import mpmath as mp
import numpy as np

rng = np.random.default_rng(20261208)


def sec(title):
    print()
    print("=" * 100)
    print(title)
    print("=" * 100)


# ---------------------------------------------------------------- 1
sec("1. kappa and 35/18")
mp.mp.dps = 30
rho = lambda t: mp.mpf(2) / 3 * (1 + mp.cos(2 * mp.pi * t)) ** 2
kappa = mp.quad(lambda t: rho(t) * mp.log(rho(t)) if rho(t) > 0 else mp.mpf(0), [0, 0.25, 0.5, 0.75, 1])
print("kappa = int_0^1 rho log rho =", mp.nstr(kappa, 12), "(constructor: 0.5416, code_A: 0.541574)")
print("int rho =", mp.nstr(mp.quad(rho, [0, 0.5, 1]), 15))
# exact moments of (1+cos) by averaging over 9 equispaced points (exact for degree <= 8)
c = [math.cos(2 * math.pi * k / 9) for k in range(9)]
m2 = sum((1 + x) ** 2 for x in c) / 9
m4 = sum((1 + x) ** 4 for x in c) / 9
print("E(1+cos)^2 = %.15f (3/2), E(1+cos)^4 = %.15f (35/8), ratio = %.15f, 35/18 = %.15f" % (m2, m4, m4 / m2 ** 2, 35 / 18))


# ---------------------------------------------------------------- 2
sec("2. Fourth-moment ratio E|X|^4/(E|X|^2)^2, X = B + sum_j (b_j e^{i phi_j} + c_j e^{-i phi_j})")


def ratio_model(B, b, c):
    """Exact E|X|^4/(E|X|^2)^2 by averaging over 9 equispaced phases per coordinate (|X|^4 has degree <= 4)."""
    n = len(b)
    ph = 2 * np.pi * np.arange(9) / 9
    grids = np.meshgrid(*([ph] * n), indexing="ij")
    X = np.full(grids[0].shape, B, dtype=complex)
    for j in range(n):
        X = X + b[j] * np.exp(1j * grids[j]) + c[j] * np.exp(-1j * grids[j])
    a2 = np.mean(np.abs(X) ** 2)
    a4 = np.mean(np.abs(X) ** 4)
    return a4 / a2 ** 2


def cplx(size):
    return rng.normal(size=size) + 1j * rng.normal(size=size)


for n in (1, 2, 3, 4):
    best = 0.0
    bestpar = None
    for trial in range(400 if n < 4 else 150):
        B = cplx(1)[0] * rng.choice([0.0, 0.1, 1.0])
        b, c = cplx(n), cplx(n)
        r = ratio_model(B, b, c)
        # crude local improvement
        step = 0.3
        for it in range(25 if n < 4 else 10):
            B2 = B + step * cplx(1)[0] * (B != 0)
            b2, c2 = b + step * cplx(n), c + step * cplx(n)
            r2 = ratio_model(B2, b2, c2)
            if r2 > r:
                B, b, c, r = B2, b2, c2, r2
            else:
                step *= 0.85
        if r > best:
            best, bestpar = r, (B, b, c)
    print("n=%d independent levels: max ratio found %.6f   (real equal-cosine value 3-1.5/n = %.6f; Step 2 bound 56)"
          % (n, best, 3 - 1.5 / n))
print("equal real cosines, large n (closed form 3-1.5/n):", [round(3 - 1.5 / n, 4) for n in (10, 100, 1000)])
print("=> sharp constant in Step 2 is 3 (supremum, real-Gaussian limit); 56 is valid but wasteful.")


# ---------------------------------------------------------------- 3
sec("3. Degree-d hypercontractive ratio on T^n: max ||f||_4^4/||f||_2^4 over Fourier support |m|_1 <= d")


def lattice_ball(n, d):
    return [m for m in itertools.product(range(-d, d + 1), repeat=n) if sum(abs(x) for x in m) <= d]


for d, n in ((1, 3), (2, 3), (3, 2)):
    M = lattice_ball(n, d)
    P = 4 * d * 2 + 1  # grid points per coordinate: exact for degree <= 4d per coordinate
    th = 2 * np.pi * np.arange(P) / P
    grids = np.meshgrid(*([th] * n), indexing="ij")
    E = np.array([np.exp(1j * sum(m[i] * grids[i] for i in range(n))) for m in M])  # (|M|, P,...,P)
    E = E.reshape(len(M), -1)

    def ratio(coef):
        f = coef @ E
        a2 = np.mean(np.abs(f) ** 2)
        return np.mean(np.abs(f) ** 4) / a2 ** 2

    best = 0.0
    for trial in range(60):
        coef = cplx(len(M))
        r = ratio(coef)
        step = 0.5
        for it in range(60):
            c2 = coef + step * cplx(len(M))
            r2 = ratio(c2)
            if r2 > r:
                coef, r = c2, r2
            else:
                step *= 0.93
        best = max(best, r)
    # explicit extremal-type test: (sum_j cos)^d normalised, and products of (1+cos)
    f_sum = (sum(np.cos(grids[i]) for i in range(n)) ** d).reshape(-1)
    r_sum = np.mean(f_sum ** 4) / np.mean(f_sum ** 2) ** 2
    print("d=%d, n=%d: |M|=%d, max ratio found %.4f, (sum cos)^d ratio %.4f, bound 9^d = %d"
          % (d, n, len(M), best, r_sum, 9 ** d))
print("Gaussian chaos benchmarks (n->infinity): g^d ratio (4d-1)!!/((2d-1)!!)^2 =",
      [round(math.prod(range(4 * d - 1, 0, -2)) / math.prod(range(2 * d - 1, 0, -2)) ** 2, 3) for d in (1, 2, 3)],
      "; all below 9^d.")


# ---------------------------------------------------------------- 4
sec("4. Prop F: circle NO construction, exact on a 2^16 grid (degrees < grid size)")
Mgrid = 2 ** 16
x = np.arange(Mgrid) / Mgrid
F = (1 + np.cos(2 * np.pi * x)) / 4
q = [1]
ks = []
I_prev = np.mean(F * (1 - F))
print("I_0 = %.10f" % I_prev)
for n in range(1, 5):
    k = 4 * n * q[-1] + 1
    G = F * (1 - F) * np.cos(2 * np.pi * k * x)
    Fn = F + G
    qn = k + 2 * q[-1]
    In = np.mean(Fn * (1 - Fn))
    print("n=%d k_n=%d q_n=%d  min F_n=%.3e max F_n=%.6f  int G=%.2e  int F_{n-1}G=%.2e  "
          "I_n=%.10f  I_{n-1}-int G^2=%.10f  int G^2 - 0.5 int F^2(1-F)^2 = %.2e"
          % (n, k, qn, Fn.min(), Fn.max(), np.mean(G), np.mean(F * G), In, I_prev - np.mean(G ** 2),
             np.mean(G ** 2) - 0.5 * np.mean(F ** 2 * (1 - F) ** 2)))
    F, I_prev = Fn, In
    q.append(qn)
    ks.append(k)
coef = np.fft.fft(F) / Mgrid
freqs = np.fft.fftfreq(Mgrid, d=1.0 / Mgrid).astype(int)
supp = set(freqs[np.abs(coef) > 1e-13].tolist())
allowed = set(range(-1, 2))
for n, k in enumerate(ks, start=1):
    for s in (1, -1):
        allowed |= set(range(s * k - 2 * q[n - 1], s * k + 2 * q[n - 1] + 1))
print("spectrum of F_4 inside the predicted pieces:", supp <= allowed, "; #spec =", len(supp), "; int F_4 =", np.mean(F))


def block_count(R, X, nmax=40):
    """#{j: |j|<=X, K cap [jR,(j+1)R) nonempty} using K subset [-1,1] u pieces (upper bound used in the proof)."""
    qq, kk = [1], []
    for n in range(1, nmax):
        kn = 4 * n * qq[-1] + 1
        kk.append(kn)
        qq.append(kn + 2 * qq[-1])
    count = 0
    lo, hi = -X * R, (X + 1) * R
    for a, b in [(-1, 1)] + [(s * kk[n - 1] - 2 * qq[n - 1], s * kk[n - 1] + 2 * qq[n - 1]) for n in range(1, nmax)
                             for s in (1, -1)]:
        a2, b2 = max(a, lo), min(b, hi - 1)
        if a2 <= b2:
            count += b2 // R - a2 // R + 1  # blocks met by this integer piece (pieces are far apart)
    return count, kk, qq


for R in (1, 2, 10):
    print("R=%2d: block fraction count/(2X+1) for X=10^2..10^7:" % R,
          ["%.4f" % (block_count(R, X)[0] / (2 * X + 1)) for X in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7)])
_, kk_, qq_ = block_count(1, 1)
peaks = []
for n in range(2, 16):
    Xn = kk_[n - 1] + 2 * qq_[n - 1]  # window just containing the n-th piece: local maximum of the fraction
    peaks.append("%d:%.4f" % (n, block_count(1, Xn)[0] / (2 * Xn + 1)))
print("R=1: fraction at the local maxima X_n = k_n + 2q_{n-1} (n: value):", peaks)
print("     compare 1/n; the decay is O(1/n(X)) = O(loglog X / log X), not monotone, but -> 0 as the proof says.")
print("R=1: blocks met by the piece [-1,1] =", len({math.floor(t) for t in (-1, 0, 1)}), "(the proof's constant says 2)")


# ---------------------------------------------------------------- 5
sec("5. Amit-Olevskii explicit Q_n: sup over random I (|I|>1/N) of |Q_n cap I| * n/|I| (claimed <= 6)")
for n in (3, 5, 10, 40):
    N = 50
    worst = 0.0
    half = 1.0 / (n * N)
    for trial in range(20000):
        L = (1.0 / N) * (1 + 10 ** rng.uniform(-6, 2))
        a = rng.uniform(-2, 2)
        b = a + L
        j0, j1 = math.floor(a * N - 1), math.ceil(b * N + 1)
        meas = 0.0
        for j in range(j0, j1 + 1):
            cen = (j + 0.5) / N
            meas += max(0.0, min(b, cen + half) - max(a, cen - half))
        worst = max(worst, meas * n / L)
    print("n=%3d N=%d: max n|Q_n cap I|/|I| = %.4f" % (n, N, worst))


# ---------------------------------------------------------------- 6
sec("6. Lemma S with A_j = 2, W = 0.25, k_j = 63^j")
A, W, b = 2, 0.25, 63
kk = [b ** j for j in range(1, 6)]
r = [sum(A * kk[i] for i in range(J)) for J in range(len(kk))]
print("(S1) k_J > 4(r_J+W):", all(kk[J] > 4 * (r[J] + W) for J in range(len(kk))))
lam2 = sorted({sum(m[i] * kk[i] for i in range(4)) for m in itertools.product(range(-2 * A, 2 * A + 1), repeat=4)})
gaps = np.diff(np.array(lam2, dtype=float))
print("Lambda^(2) on 4 levels: #points", len(lam2), " distinct reps:", len(lam2) == (4 * A + 1) ** 4,
      " min gap %.3f > 4W = %.2f:" % (gaps.min(), 4 * W), gaps.min() > 4 * W)
lam = np.array(sorted({sum(m[i] * kk[i] for i in range(5)) for m in itertools.product(range(-A, A + 1), repeat=5)}),
               dtype=float)
worst = 0.0
for trial in range(3000):
    ell = 10 ** rng.uniform(math.log10(kk[0]), math.log10(kk[3]))
    J = max(j for j in range(1, 6) if kk[j - 1] <= ell)
    CJ = (2 * A + 1) ** (J - 1)
    a0 = rng.uniform(-kk[3], kk[3])
    lo, hi = a0, a0 + ell
    sel = lam[(lam + W > lo) & (lam - W < hi)]
    meas = np.sum(np.minimum(sel + W, hi) - np.maximum(sel - W, lo))
    bound = 8 * W * CJ / kk[J - 1] * ell
    worst = max(worst, meas / bound)
print("max over random intervals of measure / (8W C_J ell/k_J) = %.4f (Lemma S(b) claims <= 1)" % worst)


# ---------------------------------------------------------------- 7
sec("7. Torus concentration (Section 8.2): mass fraction of prod(1+cos) on {sum log rho >= kappa J/2}")
kap = float(kappa)


def sample_rho(size):
    out = np.empty(0)
    while out.size < size:
        t = rng.uniform(0, 1, size=2 * size)
        u = rng.uniform(0, 8 / 3, size=2 * size)
        acc = t[u <= (2 / 3) * (1 + np.cos(2 * np.pi * t)) ** 2]
        out = np.concatenate([out, acc])
    return out[:size]


for J in (25, 50, 100, 200, 400):
    S = 4000
    th = sample_rho(S * J).reshape(S, J)
    with np.errstate(divide="ignore"):
        logr = np.log((2 / 3) * (1 + np.cos(2 * np.pi * th)) ** 2).sum(axis=1)
    frac = np.mean(logr >= kap * J / 2)
    print("J=%3d: mass fraction ~ %.4f on a set of Haar measure <= exp(-kappa J/2) = %.3e" % (J, frac, math.exp(-kap * J / 2)))


# ---------------------------------------------------------------- 8
sec("8. Theorem L Step 3 with J = 2: k = (32, 1056, 34848), W = 1, w = k_2/4")
Wb = 1.0
k1, k2, k3 = 32, 1056, 34848
assert k2 >= 32 * (k1 + Wb) and k3 >= 32 * (k1 + k2 + Wb)
w = k2 / 4.0


def sinc(u):
    return np.sinc(u)


def piece(t, params):
    """Element of PW_W: sum of c * sinc^2((W/2)(t-tau)) e^{2 pi i a t}, |a| <= W/2."""
    out = np.zeros_like(t, dtype=complex)
    for (cc, tau, a) in params:
        out += cc * sinc(0.5 * Wb * (t - tau)) ** 2 * np.exp(2j * np.pi * a * t)
    return out


def rand_params(m=3):
    return [(complex(rng.normal(), rng.normal()), rng.uniform(-3, 3), rng.uniform(-0.5, 0.5) * Wb) for _ in range(m)]


low_idx = [0, k1, -k1]
high = {k2: rand_params(), -k2: rand_params(), k3: rand_params(), -k3: rand_params()}
low = {x: rand_params() for x in low_idx}
bandwidth = 4 * (k3 + Wb) + w
h = 1.0 / (1.05 * bandwidth)
print("trapezoid step h = %.3e (exact for band < %.0f > %.0f)" % (h, 1 / h, bandwidth))
maxrel = [0.0, 0.0]
for x0 in (0.0, 0.37, -1.9, 2.6):
    Aw = 2.5
    t = x0 + np.arange(-Aw / h, Aw / h + 1) * h
    Bt = sum(piece(t, low[x]) * np.exp(2j * np.pi * x * t) for x in low_idx)
    hp = {x: piece(t, p) for x, p in high.items()}
    Ft = Bt + sum(hp[x] * np.exp(2j * np.pi * x * t) for x in hp)
    sig2 = np.abs(Bt) ** 2 + sum(np.abs(hp[x]) ** 2 for x in hp)
    # E|X|^4 by exact phase averaging: two independent phases, 9 points each
    EX4 = np.zeros_like(t)
    ph = 2 * np.pi * np.arange(9) / 9
    for p2 in ph:
        for p3 in ph:
            X = Bt + hp[k2] * np.exp(1j * p2) + hp[-k2] * np.exp(-1j * p2) + hp[k3] * np.exp(1j * p3) + hp[-k3] * np.exp(-1j * p3)
            EX4 += np.abs(X) ** 4
    EX4 /= 81
    K = w * 0.75 * sinc(0.5 * w * (t - x0)) ** 4  # K_1(u) = (3/4) sinc^4(u/2): even, int 1, FT in [-1,1]
    lhs_a, rhs_a = h * np.sum(K * np.abs(Ft) ** 2), h * np.sum(K * sig2)
    lhs_b, rhs_b = h * np.sum(K * np.abs(Ft) ** 4), h * np.sum(K * EX4)
    ratio_pt = np.max(EX4 / sig2 ** 2)
    maxrel[0] = max(maxrel[0], abs(lhs_a - rhs_a) / rhs_a)
    maxrel[1] = max(maxrel[1], abs(lhs_b - rhs_b) / rhs_b)
    print("x=%5.2f: int psi|F|^2=%.10f int psi sigma^2=%.10f | int psi|F|^4=%.10f int psi E|X|^4=%.10f | max_t E|X|^4/sigma^4=%.3f"
          % (x0, lhs_a, rhs_a, lhs_b, rhs_b, ratio_pt))
print("max relative discrepancies: (a) %.2e  (b) %.2e  (window truncation only)" % tuple(maxrel))


# ---------------------------------------------------------------- 9
sec("9. Nazarov's dyadic condition D(Sigma) = sup_k |Sigma cap I_k|")


def dyadic_profile(points, Wd, kmax):
    pts = np.array(sorted(points), dtype=float)
    prof = []
    for k in range(1, kmax + 1):
        lo, hi = 2.0 ** (k - 1), 2.0 ** k
        sel = pts[(pts + Wd > lo) & (pts - Wd < hi)]
        prof.append(np.sum(np.minimum(sel + Wd, hi) - np.maximum(sel - Wd, lo)))
    return prof


kd = [64 ** j for j in range(1, 7)]
lam1 = {0} | {s * k for k in kd for s in (1, -1)}
p1 = dyadic_profile(lam1, 1.0, 36)
print("{0,+-64^j}+[-1,1]: max_k |Sigma cap I_k| over k<=36 = %.3f (bounded, as (3.3) requires)" % max(p1))
kd2 = [1]
for j in range(1, 9):
    kd2.append(int(32 * 2 * (sum(kd2) + 1)) + 1)
kd2 = kd2[1:]
lam2d = {0}
base = [0] + [s * k for k in kd2 for s in (1, -1)]
for a_ in base:
    for b_ in base:
        lam2d.add(a_ + b_)
prof2 = dyadic_profile(lam2d, 1.0, int(math.log2(kd2[-1])) + 2)
peaks = []
for j, kj in enumerate(kd2, start=1):
    kb = int(math.floor(math.log2(kj))) + 1
    peaks.append(round(float(max(prof2[kb - 2:kb + 1])), 1))
print("Lambda^[2] (d=2, k_{j+1} >= 64(sum k_i + 1)), W=1: max |Sigma cap I_k| near k_J for J=1..8:", peaks,
      "(grows like 2(2J-1)W: (3.3) fails)")


# ---------------------------------------------------------------- 10
sec("10. Periodic gaps by nested intervals (exact rational arithmetic): P with PW + sup_Lambda ||P lambda|| <= 1/4")


def dist_z(x):
    return abs(x - round(x))


def nested_P(ks, eps, W):
    """Closed intervals [(m-e)/k, (m+e)/k] nested inside (0, 1/(8W)]; returns P (left end) or None."""
    lo, hi = Fraction(0), Fraction(1, 8) / W
    for k, e in zip(ks, eps):
        m = math.ceil(lo * k + e)
        if (m + e) / k > hi:
            return None
        lo, hi = (m - e) / k, (m + e) / k
    return lo


def generic_seq(J, ratio_fn, k1, den=997):
    ks = [k1]
    for j in range(1, J):
        ks.append(ratio_fn(j) * ks[-1] + Fraction(int(rng.integers(1, den)), den))
    return ks


W = Fraction(1)
cases = []
ks = generic_seq(40, lambda j: 5, Fraction(9) + Fraction(1, 3))
P = nested_P(ks, [Fraction(1, 8)] * len(ks), W)
lam = [0] + [s * k for k in ks for s in (1, -1)]
cases.append(("{0,+-k_j}, ratio 5, k_1=9.33, J=40", P, max(dist_z(P * x) for x in lam)))
ks = generic_seq(20, lambda j: 9, Fraction(9) + Fraction(1, 7))
P = nested_P(ks, [Fraction(1, 16)] * len(ks), W)
base = [0] + [s * k for k in ks for s in (1, -1)]
lam = {a_ + b_ for a_ in base for b_ in base}
cases.append(("Lambda^[2], ratio 9, k_1=9.14, J=20", P, max(dist_z(P * x) for x in lam)))
ks = generic_seq(9, lambda j: 2 ** (j + 2) + 1, Fraction(9) + Fraction(1, 11))
eps = [Fraction(1, 2 ** (j + 3)) for j in range(1, 10)]
P = nested_P(ks, eps, W)
lam = [sum(m * k for m, k in zip(ms, ks)) for ms in itertools.product((-1, 0, 1), repeat=len(ks))]
cases.append(("Riesz A_j=1, k_{j+1}=(2^{j+2}+1)k_j+r_j, J=9 (3^9 points)", P, max(dist_z(P * x) for x in lam)))
for name, P, mx in cases:
    print("%-58s P=%.6g  PW=%.4f  max||P lambda||=%.4f  -> sup_Q ||Pq|| <= %.4f < 1/2" % (
        name, float(P), float(P * W), float(mx), float(mx + P * W)))
print("k_j=64^j, W<=1: Lambda in 64Z, Q in 64Z+[-1,1]; Cor A.3 applies with c=64, b=1 directly")
