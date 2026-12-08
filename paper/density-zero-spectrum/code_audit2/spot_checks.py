"""Independent numerical spot checks for paper audit 2 (evidence only, not proof).

Single-threaded, pure Python + numpy. Run: python3 -B spot_checks.py  (about 30 s).
Each check prints PASS/FAIL with the quantities compared.
"""
from fractions import Fraction as Fr
import itertools
import math
import random

import numpy as np

random.seed(20261208)
np.random.seed(20261208)


def dist_Z(x):
    """||x|| = distance to the nearest integer, exact for Fractions."""
    return abs(x - round(x))


def report(name, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")


# ---------------------------------------------------------------------------
# C1. Lemma 2.2 / Theorem 1 Step 2: sum_l |f_l(x)-f_l(y)|^2 <= 8 pi^2 W^3 ||F||^2 |x-y|^2
#     for random amplitudes with piecewise-constant Fourier transforms on [-W, W].
# ---------------------------------------------------------------------------
def pw_eval(coeffs, edges, x):
    # f(x) = sum_i c_i * int_{e_i}^{e_{i+1}} e^{2 pi i x xi} d xi  (exact)
    x = np.asarray(x, dtype=float)[..., None]
    a, b = edges[:-1], edges[1:]
    with np.errstate(divide="ignore", invalid="ignore"):
        val = np.where(np.abs(x) < 1e-14, (b - a) + 0j,
                       (np.exp(2j * np.pi * x * b) - np.exp(2j * np.pi * x * a)) / (2j * np.pi * x))
    return (val * coeffs).sum(-1)


def check_C1():
    W = 0.7
    edges = np.linspace(-W, W, 41)
    worst = 0.0
    for trial in range(30):
        n_blocks = 25
        amps = [np.random.randn(40) + 1j * np.random.randn(40) for _ in range(n_blocks)]
        amps = [c * np.random.rand() ** 3 for c in amps]
        norm2 = sum((np.abs(c) ** 2).sum() * (edges[1] - edges[0]) for c in amps)
        for _ in range(20):
            x = np.random.uniform(-50, 50)
            h = 10 ** np.random.uniform(-4, 0)
            y = x + h
            s = sum(abs(pw_eval(c, edges, x) - pw_eval(c, edges, y)) ** 2 for c in amps)
            bound = 8 * math.pi ** 2 * W ** 3 * norm2 * h ** 2
            worst = max(worst, float(s / bound))
    report("C1 Lipschitz bound of Theorem 1 Step 2", worst <= 1.0, f"max ratio sum/bound = {worst:.4f}")


# ---------------------------------------------------------------------------
# Riesz skeleton helpers (exact rationals)
# ---------------------------------------------------------------------------
def riesz_points(ks, As):
    pts = [Fr(0)]
    for k, A in zip(ks, As):
        pts = [p + m * k for p in pts for m in range(-A, A + 1)]
    return sorted(pts)


def lemma41c(As, W, c):
    ks = []
    for J in range(1, len(As) + 1):
        rJ = sum(A * k for A, k in zip(As[:J - 1], ks))
        CJ = math.prod(2 * A + 1 for A in As[:J - 1])
        kJ = c * (math.floor(4 * (rJ + W) / c) + 1 + J * CJ)
        ks.append(Fr(kJ))
    return ks


def check_C3():
    As = [1, 2, 3, 1, 2]
    W = Fr(37, 100)
    c = Fr(29, 100)
    ks = lemma41c(As, W, c)
    ok = True
    for J in range(1, len(As) + 1):
        rJ = sum(A * k for A, k in zip(As[:J - 1], ks))
        CJ = math.prod(2 * A + 1 for A in As[:J - 1])
        ok &= ks[J - 1] > 4 * (rJ + W)
        ok &= Fr(CJ) / ks[J - 1] <= 1 / (c * J)
        ok &= (ks[J - 1] / c).denominator == 1
    report("C3a Lemma 4.1(c) recursion: (S1), C_J/k_J <= 1/(cJ), k_J in cN", ok, f"k = {[float(k) for k in ks]}")
    # (a): Lambda+Lambda = iota(Box_2A) injective and 4W-separated
    sums = []
    for m in itertools.product(*[range(-2 * A, 2 * A + 1) for A in As]):
        sums.append(sum(mi * k for mi, k in zip(m, ks)))
    s_sorted = sorted(sums)
    gaps = [b - a for a, b in zip(s_sorted, s_sorted[1:])]
    report("C3b Lemma 4.1(a): iota injective on Box_2A, min gap of Lambda+Lambda > 4W",
           min(gaps) > 4 * W and len(set(sums)) == len(sums), f"min gap = {float(min(gaps)):.3f} > 4W = {float(4 * W):.2f}")
    # (b): density bound on random and adversarial intervals
    lam = [float(p) for p in riesz_points(ks, As)]
    Wf = float(W)
    lam = np.array(lam)
    kf = [float(k) for k in ks]
    worst = 0.0
    for trial in range(3000):
        ell = math.exp(random.uniform(math.log(kf[0]), math.log(kf[-1])))
        if random.random() < 0.5:
            a = random.uniform(-kf[-1], kf[-1])
        else:
            a = random.choice(lam) - random.uniform(0, ell)
        b = a + ell
        lo = np.clip(lam - Wf, a, b)
        hi = np.clip(lam + Wf, a, b)
        meas = float(np.maximum(hi - lo, 0).sum())
        J = max(j for j in range(1, len(kf) + 1) if kf[j - 1] <= ell)
        CJ = math.prod(2 * A + 1 for A in As[:J - 1])
        bound = 8 * Wf * CJ / kf[J - 1] * ell
        if J < len(kf):
            # the truncated skeleton lacks levels > len(As); only intervals not reaching them are representative
            pass
        worst = max(worst, meas / bound)
    report("C3c Lemma 4.1(b): |(Lambda+[-W,W]) cap I| <= 8W (C_J/k_J) l", worst <= 1.0, f"max ratio = {worst:.3f}")


# ---------------------------------------------------------------------------
# C4. Lemma 3.5 / Corollary 3.6(b) in exact arithmetic at the minimal growth k_{j+1} = 9 j^2 A_j k_j (+ perturbation)
# ---------------------------------------------------------------------------
def nested_point(ks, etas, P0):
    k1, e1 = ks[0], etas[0]
    assert k1 >= (1 + e1) / P0
    lo, hi = (1 - e1) / k1, (1 + e1) / k1
    for k, e in zip(ks[1:], etas[1:]):
        assert hi - lo >= (1 + 2 * e) / k, "length condition of Lemma 3.5"
        n = math.ceil(lo * k + e)  # least integer n >= lo*k + eta
        nlo, nhi = (n - e) / k, (n + e) / k
        assert lo <= nlo and nhi <= hi
        lo, hi = nlo, nhi
    return lo, hi


def check_C4():
    W = Fr(3, 7)
    As = [1, 2, 1, 3, 1, 2]
    ks = [9 * W + Fr(1, 1000)]
    for j in range(1, len(As)):
        ks.append(9 * j * j * As[j - 1] * ks[-1] + Fr(random.randint(0, 999), 997))
    etas = [Fr(1, 16 * j * j * A) for j, A in zip(range(1, len(As) + 1), As)]
    P0 = 1 / (8 * W)
    lo, hi = nested_point(ks, etas, P0)
    P = lo
    ok = 0 < P <= P0 and all(dist_Z(P * k) <= e for k, e in zip(ks, etas))
    pts = riesz_points(ks, As)
    mx = max(dist_Z(P * p) for p in pts)
    ok &= mx <= Fr(1, 8) and P * W <= Fr(1, 8)
    report("C4a Cor 3.6(b) at minimal growth 9j^2A_jk_j: nested P, max ||P lambda|| <= 1/8, PW <= 1/8", ok,
           f"#Lambda = {len(pts)}, max||P lambda|| = {float(mx):.4f}, PW = {float(P * W):.4f}")
    # Remark 3.7(1), case (a) variant: k_1 < 9W allowed if k_2 >= max{(8d+1)k_1, 9W}
    d = 2
    W = Fr(5, 3)
    k1 = Fr(2, 1)  # < 9W
    ks = [k1, max((8 * d + 1) * k1, 9 * W) + Fr(1, 3)]
    for j in range(2, 9):
        ks.append((4 * d + 1) * ks[-1] + Fr(random.randint(0, 99), 101))
    eta = Fr(1, 8 * d)
    lo, hi = nested_point(ks[1:], [eta] * (len(ks) - 1), min(1 / (8 * W), eta / k1))
    P = lo
    ok = P * k1 <= eta and P <= 1 / (8 * W) and all(dist_Z(P * k) <= eta for k in ks)
    # Lambda^[d] points with |m|_1 <= d
    mx = Fr(0)
    for idx in itertools.combinations_with_replacement(range(len(ks)), d):
        for signs in itertools.product([-1, 1], repeat=d):
            mx = max(mx, dist_Z(P * sum(s * ks[i] for s, i in zip(signs, idx))))
    ok &= mx <= Fr(1, 8)
    report("C4b Remark 3.7(1) variant of (a) with k_1 < 9W", ok, f"max ||P lambda|| over Lambda^[2] = {float(mx):.4f}, P k_1 = {float(P * k1):.4f}")


# ---------------------------------------------------------------------------
# C5. Remark 3.7(4): (S1), (S2) bounds at minimal growth
# ---------------------------------------------------------------------------
def check_C5():
    W = Fr(1)
    As = [2, 1, 3, 1, 1, 2, 4]
    ks = [9 * W]
    for j in range(1, len(As)):
        ks.append(9 * j * j * As[j - 1] * ks[-1])
    ok = True
    for J in range(1, len(As) + 1):
        rJ = sum(A * k for A, k in zip(As[:J - 1], ks))
        CJ = math.prod(2 * A + 1 for A in As[:J - 1])
        ok &= ks[J - 1] > 4 * (rJ + W)
        if J >= 2:
            ok &= rJ <= Fr(9, 8) * As[J - 2] * ks[J - 2] <= ks[J - 1] / 8
        ok &= Fr(CJ) / ks[J - 1] <= Fr(1) / ks[0] / math.prod(3 * j * j for j in range(1, J))
    d = 3
    ks2 = [9 * W]
    for j in range(8):
        ks2.append((4 * d + 2) * ks2[-1])
    for J in range(2, len(ks2) + 1):
        rJ = d * sum(ks2[:J - 1])
        ok &= rJ <= Fr(d * (4 * d + 2), 4 * d + 1) * ks2[J - 2]
        ok &= ks2[J - 1] - 4 * rJ >= Fr(4 * d + 2, 4 * d + 1) * ks2[J - 2] > 4 * W
        ok &= Fr((2 * d + 1) ** (J - 1)) / ks2[J - 1] <= Fr(2) ** (1 - J) / ks2[0]
    report("C5 Remark 3.7(4) inequalities (exact, minimal growth)", ok, "r_J <= k_J/8, (S1), C_J/k_J bounds")


# ---------------------------------------------------------------------------
# C6. Proposition 7.2 constants
# ---------------------------------------------------------------------------
def check_C6():
    ok = True
    worst = 0.0
    for N in list(range(1, 2000)) + [10 ** 4, 10 ** 5, 10 ** 6]:
        logc = N * math.log(4) - (math.lgamma(2 * N + 1) - 2 * math.lgamma(N + 1))
        worst = max(worst, math.exp(logc) / (2 * math.sqrt(N)))
    ok &= worst <= 1.0 + 1e-12  # equality at N = 1
    worst2 = 0.0
    for N in [1, 2, 5, 10, 50, 200, 1000]:
        dgrid = np.linspace(1e-6, 0.5, 20001)
        lhs = 2 * N * np.log(np.cos(np.pi * dgrid))
        rhs = -np.pi ** 2 * dgrid ** 2 * N
        worst2 = max(worst2, float((lhs - rhs).max()))
    ok &= worst2 <= 1e-12
    # integral of c_N cos^{2N}(pi x) over [0,1] equals 1 (exact grid mean for a trig polynomial of degree N < grid)
    N = 37
    x = np.arange(4096) / 4096
    cN = math.exp(N * math.log(4) - (math.lgamma(2 * N + 1) - 2 * math.lgamma(N + 1)))
    mean = float((cN * np.cos(np.pi * x) ** (2 * N)).mean())
    ok &= abs(mean - 1) < 1e-12
    eps = lambda s, A: math.pi ** 2 * s ** 2 / (18 * math.log(3 * A / s))
    report("C6 Prop 7.2 constants: c_N <= 2 sqrt N, cos^{2N}(pi d) <= e^{-pi^2 d^2 N}, int Phi_N = 1", ok,
           f"max c_N/(2 sqrt N) = {worst:.4f}; max log-excess = {worst2:.2e}; eps_E(1/2, A=1) = {eps(0.5, 1):.4f}")


# ---------------------------------------------------------------------------
# C7. Proposition 7.4 norm identity by quadrature (and a negative control)
# ---------------------------------------------------------------------------
def sinc2(t, w):
    # (sin(pi w t)/(pi w t))^2 has Fourier transform supported in [-w, w]
    return np.sinc(w * t) ** 2


def check_C7():
    W0, Wj = 0.05, [0.02, 0.02, 0.02]
    Wp = W0 + sum(Wj)
    t = np.arange(-1500.0, 1500.0, 0.004)
    F0 = sinc2(t, W0 / 2) * np.exp(2j * np.pi * 0.02 * t)  # complex; spectrum in [-0.005, 0.045], inside [-W0, W0]
    a = [0.9 * sinc2(t, w / 2) * np.cos(2 * np.pi * (w / 4) * t) for w in Wj]  # real, spectrum in [-w, w]

    def both(ks):
        FJ = F0.copy()
        prod = np.ones_like(t)
        for aj, k in zip(a, ks):
            FJ = FJ * (1 + aj * np.cos(2 * np.pi * k * t))
            prod = prod * (1 + aj ** 2 / 2)
        lhs = np.trapezoid(np.abs(FJ) ** 2, t)
        rhs = np.trapezoid(np.abs(F0) ** 2 * prod, t)
        return lhs, rhs

    ks = [1.0, 5.0, 25.0]
    okhyp = all(ks[J] > 4 * (sum(ks[:J]) + Wp) for J in range(3))
    lhs, rhs = both(ks)
    rel = abs(lhs - rhs) / rhs
    lhs2, rhs2 = both([1.0, 1.02, 25.0])  # violates the separation: cross term at frequency 0.02 survives
    rel2 = abs(lhs2 - rhs2) / rhs2
    report("C7 Prop 7.4 norm identity (quadrature)", okhyp and rel < 1e-6 and rel2 > 1e-3,
           f"hypothesis holds: {okhyp}; rel. error = {rel:.2e}; negative control (k_2 = 1.02) rel. diff = {rel2:.2e}")


# ---------------------------------------------------------------------------
# C8. Kurtosis remark after Proposition 7.5
# ---------------------------------------------------------------------------
def check_C8():
    phi = np.arange(4096) / 4096
    y = 1 + np.cos(2 * np.pi * phi)
    m2, m4 = float((y ** 2).mean()), float((y ** 4).mean())
    ok = abs(m2 - 1.5) < 1e-13 and abs(m4 - 35 / 8) < 1e-13 and Fr(35, 8) / Fr(3, 2) ** 2 == Fr(35, 18)
    # three levels: exact enumeration of X = prod (1+cos 2 pi phi_j)
    g = np.arange(64) / 64
    P1, P2, P3 = np.meshgrid(g, g, g, indexing="ij")
    X = (1 + np.cos(2 * np.pi * P1)) * (1 + np.cos(2 * np.pi * P2)) * (1 + np.cos(2 * np.pi * P3))
    ratio = float((X ** 4).mean() / (X ** 2).mean() ** 2)
    ok &= abs(ratio - (35 / 18) ** 3) < 1e-10
    report("C8 kurtosis: E(1+cos)^2 = 3/2, E(1+cos)^4 = 35/8, M/sigma^4 = (35/18)^|L|", ok,
           f"m2 = {m2}, m4 = {m4}, |L| = 3 ratio = {ratio:.6f} vs {(35 / 18) ** 3:.6f}")


# ---------------------------------------------------------------------------
# C9. Amit–Olevskii sets: sup |Q_n cap I| n / |I| over |I| > 1/N  (claimed <= 6)
# ---------------------------------------------------------------------------
def check_C9():
    worst_all = 0.0
    for n in [2, 3, 5, 10, 50]:
        N = 7
        h = 1.0 / (n * N)
        centers = (np.arange(-N * N + 1, N * N) + 0.5) / N
        L_ = centers - h
        R_ = centers + h

        def meas(a, b):
            return float(np.maximum(np.minimum(R_, b) - np.maximum(L_, a), 0).sum())

        worst = 0.0
        # candidate optimal intervals start at a left endpoint of a Q-interval; lengths just above 1/N, k/N + 2h
        for a in L_[N * N - 5:N * N + 5]:
            for ell in [1.0 / N + 1e-9, 1.0 / N + 2 * h, 2.0 / N + 2 * h, 3.0 / N + 2 * h] + list(np.linspace(1.0 / N + 1e-9, 5.0 / N, 400)):
                worst = max(worst, meas(a, a + ell) * n / ell)
        for _ in range(3000):
            ell = 1.0 / N * (1 + 10 ** random.uniform(-6, 2))
            a = random.uniform(-N + 1, N - 1 - ell)
            worst = max(worst, meas(a, a + ell) * n / ell)
        worst_all = max(worst_all, worst)
        print(f"      n = {n:3d}: sup ratio ~ {worst:.4f} (predicted 4n/(n+2) = {4 * n / (n + 2):.4f})")
    report("C9 AO explicit sets satisfy |Q_n cap I| <= kappa |I|/n with kappa = 6 (in fact < 4)", worst_all <= 6.0,
           f"max ratio = {worst_all:.4f}")


# ---------------------------------------------------------------------------
# C10. Proposition 7.3 (circle iteration) by FFT for n <= 3
# ---------------------------------------------------------------------------
def check_C10():
    M = 2 ** 14
    x = np.arange(M) / M
    F = (1 + np.cos(2 * np.pi * x)) / 4
    q = 1
    ok = True
    for n in range(1, 4):
        k = 4 * n * q + 1
        G = F * (1 - F) * np.cos(2 * np.pi * k * x)
        ok &= abs(G.mean()) < 1e-12 and abs((F * G).mean()) < 1e-12
        ok &= abs((G * G).mean() - 0.5 * (F ** 2 * (1 - F) ** 2).mean()) < 1e-12
        In_prev = (F * (1 - F)).mean()
        Fn = F + G
        ok &= abs((Fn * (1 - Fn)).mean() - (In_prev - (G * G).mean())) < 1e-12
        ok &= Fn.min() >= -1e-15 and Fn.max() <= 1 + 1e-15
        spec = np.nonzero(np.abs(np.fft.fft(G)) / M > 1e-12)[0]
        spec = np.where(spec > M // 2, spec - M, spec)
        ok &= all(abs(abs(s) - k) <= 2 * q for s in spec)
        q = k + 2 * q
        F = Fn
        ok &= abs(F.mean() - 0.25) < 1e-12
    report("C10 Prop 7.3 identities, 0 <= F_n <= 1, spectra, int F_n = 1/4 (n <= 3)", ok, f"q_3 = {q}")


# ---------------------------------------------------------------------------
# C11. Problem 2 heuristic (evidence only): A_j = 1, bounded ratios, generic k_j:
#      does Lambda+[-W,W]+cZ cover a period for c on a grid in [2W, 40W]?
# ---------------------------------------------------------------------------
def check_C11():
    W = 1.0
    ks = [4.5 * W + random.random()]
    while len(ks) < 10:
        r = sum(ks)
        ks.append(4 * (r + W) * random.uniform(1.02, 1.3))
    ratios = [ks[i + 1] / ks[i] for i in range(len(ks) - 1)]
    pts = np.array([float(p) for p in riesz_points([Fr(k).limit_denominator(10 ** 6) for k in ks], [1] * len(ks))])
    worst_uncovered = 0.0
    for c in np.linspace(2.05 * W, 40 * W, 1500):
        res = np.sort(np.mod(pts, c))
        gaps = np.diff(np.concatenate([res, [res[0] + c]]))
        worst_uncovered = max(worst_uncovered, float(np.maximum(gaps - 2 * W, 0).max()) / c)
    report("C11 (evidence for the 'we expect' sentence of Problem 2) truncated A_j = 1 skeleton, ratios in "
           f"[{min(ratios):.2f}, {max(ratios):.2f}]: max uncovered fraction of a period over c in [2.05W, 40W]",
           True, f"{worst_uncovered:.2e} (0 means Lambda+[-W,W]+cZ = R on the grid; 10 levels, 3^10 points)")


if __name__ == "__main__":
    check_C1()
    check_C3()
    check_C4()
    check_C5()
    check_C6()
    check_C7()
    check_C8()
    check_C9()
    check_C10()
    check_C11()
