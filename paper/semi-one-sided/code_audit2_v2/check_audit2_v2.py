"""Paper audit 2 (version 2), semi-one-sided: numerical spot-checks of Section 9.

Evidence only, not proof. Single-threaded; runs in well under a minute.
Usage: python3 check_audit2_v2.py > check_audit2_v2_output.txt
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import math
import random

import numpy as np
from scipy import integrate, optimize

random.seed(20261208)
np.random.seed(20261208)
TWO_PI = 2 * math.pi
FAILS = []


def report(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------------------
# 1. Lemma 9.1 (annihilating measure)
# ---------------------------------------------------------------------------
def annihilating_measure(ms, N, ell):
    n = len(ms)
    atoms = np.array([0.0])
    coef = np.array([1.0 + 0j])
    for m in ms:
        kj = N - m
        eps = min(1.0 / (2 * m), ell / (2 * n))
        atoms = np.concatenate([atoms, atoms + eps])
        coef = np.concatenate([0.5 * coef, -0.5 * np.exp(-2j * math.pi * kj * eps) * coef])
    return atoms, coef


def mu_hat(atoms, coef, k):
    return np.sum(coef * np.exp(2j * math.pi * k * atoms))


def check_lemma91():
    worst_ratio = math.inf
    worst_zero = 0.0
    ok_atoms = True
    ok_norm = True
    for trial in range(400):
        n = random.randint(1, 12)
        ell = random.choice([1.0, 0.5, 0.25, 0.1, 0.01])
        pattern = random.choice(["dense", "lacunary", "random"])
        if pattern == "dense":
            ms = list(range(1, n + 1))
        elif pattern == "lacunary":
            ms = [2 ** j for j in range(1, n + 1)]
        else:
            ms = random.sample(range(1, 400), n)
        N = max(ms) + random.randint(0, 50)
        atoms, coef = annihilating_measure(ms, N, ell)
        ok_atoms &= bool(atoms.min() >= -1e-15 and atoms.max() <= ell / 2 + 1e-12)
        ok_norm &= bool(np.sum(np.abs(coef)) <= 1 + 1e-12)
        for m in ms:
            worst_zero = max(worst_zero, abs(mu_hat(atoms, coef, N - m)))
        val = abs(mu_hat(atoms, coef, N))
        worst_ratio = min(worst_ratio, val / (ell / math.e) ** n)
    report("Lemma 9.1: atoms in [0, l/2]", ok_atoms)
    report("Lemma 9.1: ||mu|| <= 1", ok_norm)
    report("Lemma 9.1: mu_hat(k_j) = 0", worst_zero < 1e-10, "max |mu_hat(k_j)| = %.2e" % worst_zero)
    report("Lemma 9.1: |mu_hat(N)| >= (l/e)^n", worst_ratio >= 1 - 1e-9,
           "min ratio |mu_hat(N)|/(l/e)^n over 400 trials = %.4f" % worst_ratio)
    # dense head is the worst pattern for this construction; ratio grows like sqrt(n)-ish
    rows = []
    for ell in (1.0, 0.25):
        for n in (1, 2, 4, 8, 16, 32):
            val = math.prod(math.sin(math.pi * j * min(1 / (2 * j), ell / (2 * n))) for j in range(1, n + 1))
            rows.append("l=%.2f n=%2d ratio=%.3f" % (ell, n, val / (ell / math.e) ** n))
    print("  dense head m_j=1..n, ratio |mu_hat(N)|/(l/e)^n: " + "; ".join(rows))


# ---------------------------------------------------------------------------
# 2. Theorem E: extremal values of |h^(N)| for polynomial h (lower bounds for the true sup)
# ---------------------------------------------------------------------------
import mpmath as mp

mp.mp.dps = 60


def g_arc_mp(d, x1, ell):
    """int over the arc {x1 < x < x1 + ell} of e^{2 pi i d x} dx (normalized measure)."""
    if d == 0:
        return mp.mpc(ell)
    d = mp.mpf(d)
    return (mp.expjpi(2 * d * (x1 + ell)) - mp.expjpi(2 * d * x1)) / (2j * mp.pi * d)


def g_comb_mp(d, M, alpha):
    """same over A_{M,alpha}; vanishes unless M | d, then equals the integral over A_{1,alpha} = {|y-alpha| < 1/4}."""
    if d % M != 0:
        return mp.mpc(0)
    return g_arc_mp(d // M, alpha - mp.mpf(1) / 4, mp.mpf(1) / 2)


def gram_mp(positions, gfun):
    P = len(positions)
    H = mp.matrix(P, P)
    for a in range(P):
        for b in range(P):
            H[b, a] = gfun(positions[a] - positions[b])
    return H


def sup_coefficient(positions, target_index, H, rhos):
    """For each rho: max |c_N| over c with c*c <= 1, c* H c <= rho^2 (polynomial h), in 60-digit arithmetic.

    With H = U diag(lam) U*, V(t) = sum_i |U*e|_i^2 / (t + (1-t) lam_i / rho^2) >= max|c_N|^2 for every t in (0,1]
    (upper bound for the finite-dimensional problem); the candidate c = A_t^{-1} e / sqrt(V(t)) at the minimizing t
    is rescaled to be feasible (checked directly against H), so |c_N| is a rigorous lower bound up to rounding
    at the 1e-50 level.  Returns a list of (lower, upper).
    """
    lam, U = mp.eighe(H)
    P = len(positions)
    lam = [max(mp.re(lam[i]), mp.mpf(0)) for i in range(P)]
    u = [mp.conj(U[target_index, i]) for i in range(P)]   # (U* e)_i
    w = [abs(x) ** 2 for x in u]
    out = []
    for rho in rhos:
        r2 = mp.mpf(rho) ** 2

        def V(s):
            t = 1 / (1 + mp.exp(-s))
            return mp.fsum(w[i] / (t + (1 - t) * lam[i] / r2) for i in range(P))

        best = optimize.minimize_scalar(lambda s: float(V(mp.mpf(s))), bounds=(-120, 60), method="bounded",
                                        options={"xatol": 1e-9})
        s = mp.mpf(best.x)
        t = 1 / (1 + mp.exp(-s))
        Vt = V(s)
        y = [u[i] / (t + (1 - t) * lam[i] / r2) for i in range(P)]       # diag^{-1} U* e
        c = [mp.fsum(U[a, i] * y[i] for i in range(P)) / mp.sqrt(Vt) for a in range(P)]
        nrm = mp.fsum(abs(x) ** 2 for x in c)
        Hc = [mp.fsum(H[b, a] * c[a] for a in range(P)) for b in range(P)]
        fsm = mp.re(mp.fsum(mp.conj(c[b]) * Hc[b] for b in range(P))) / r2
        scale = mp.sqrt(max(mp.mpf(1), nrm, fsm))
        lower = abs(c[target_index]) / scale
        upper = mp.sqrt(min(Vt, mp.mpf(1)))
        out.append((float(lower), float(upper)))
    return out


def check_theorem_E():
    T = 36
    rhos = (1e-1, 1e-3, 1e-6, 1e-10)
    # sanity check of the optimizer: n = 0, exact sup = (rho^2/l)^(l/2) ((1-rho^2)/(1-l))^((1-l)/2) (outer function)
    ell = mp.mpf(1) / 2
    positions = list(range(0, T))
    H = gram_mp(positions, lambda d: g_arc_mp(d, mp.mpf(0), ell))
    res = sup_coefficient(positions, 0, H, rhos)
    line = []
    ok = True
    for rho, (lo, up) in zip(rhos, res):
        ex = (rho ** 2 / 0.5) ** 0.25 * ((1 - rho ** 2) / 0.5) ** 0.25
        ok &= lo <= ex * (1 + 1e-9)
        line.append("rho=%.0e L=%.4e exact=%.4e" % (rho, lo, ex))
    report("optimizer sanity (n=0, half circle): L <= exact two-constants extremal", ok, "; ".join(line))

    print("Theorem E(i), arcs: lower bound L for sup|h^(N)| (polynomial h, tail length %d) vs bound B=sqrt2 (e/l)^n rho^(l/2)" % T)
    worst = 0.0
    for ellf in (0.5, 0.25):
        ell = mp.mpf(ellf)
        for pattern in ("lacunary", "dense"):
            for n in (0, 1, 2, 3, 4):
                ms = [2 ** j for j in range(1, n + 1)] if pattern == "lacunary" else list(range(1, n + 1))
                N = (max(ms) if ms else 0)
                positions = sorted(N - m for m in ms) + list(range(N, N + T))
                tgt = positions.index(N)
                H = gram_mp(positions, lambda d: g_arc_mp(d, mp.mpf(0), ell))
                res = sup_coefficient(positions, tgt, H, rhos)
                line = []
                for rho, (lo, up) in zip(rhos, res):
                    B = math.sqrt(2) * (math.e / ellf) ** n * rho ** (ellf / 2)
                    worst = max(worst, lo / B)
                    line.append("rho=%.0e L=%.2e B=%.2e" % (rho, lo, B))
                print("  l=%.2f %-8s n=%d: " % (ellf, pattern, n) + "; ".join(line))
    report("Theorem E(i): numerical lower bounds never exceed the bound", worst <= 1.0,
           "max L/B = %.3e" % worst)

    print("Theorem E(ii), combs A_{M,alpha}: lower bound L vs B=sqrt2 (2e)^n rho^(1/4), lacunary head N-2^j, rho=1e-4")
    worst = 0.0
    alpha = mp.mpf("0.137")
    for n in (1, 2, 3):
        ms = [2 ** j for j in range(1, n + 1)]
        N = max(ms) + 3
        line = []
        for M in (1, 2, 3, 5):
            positions = sorted(N - m for m in ms) + list(range(N, N + 30))
            tgt = positions.index(N)
            H = gram_mp(positions, lambda d: g_comb_mp(d, M, alpha))
            (lo, up), = sup_coefficient(positions, tgt, H, (1e-4,))
            B = math.sqrt(2) * (2 * math.e) ** n * 1e-4 ** 0.25
            worst = max(worst, lo / B)
            line.append("M=%d L=%.3e" % (M, lo))
        print("  n=%d B=%.3e: " % (n, B) + "; ".join(line))
    report("Theorem E(ii): numerical lower bounds never exceed the bound", worst <= 1.0, "max L/B = %.3e" % worst)


# ---------------------------------------------------------------------------
# 3. Theorem F: the arc in the complement of the image of omega*E (E = union of <= q intervals)
# ---------------------------------------------------------------------------
def largest_gap(arcs):
    """arcs: list of (start, length) on R/Z, lengths < 1; returns the largest gap of the complement."""
    pts = []
    for s, L in arcs:
        s = s % 1.0
        if s + L <= 1.0:
            pts.append((s, s + L))
        else:
            pts.append((s, 1.0))
            pts.append((0.0, s + L - 1.0))
    pts.sort()
    merged = []
    for a, b in pts:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    if not merged:
        return 1.0
    gaps = [merged[i + 1][0] - merged[i][1] for i in range(len(merged) - 1)]
    gaps.append(1.0 - merged[-1][1] + merged[0][0])
    return max(gaps)


def check_theorem_F_arc():
    worst = math.inf
    for trial in range(20000):
        q = random.randint(1, 8)
        a = random.uniform(1.0, 200.0)
        cuts = sorted(random.random() for _ in range(q - 1))
        lengths = [y - x for x, y in zip([0.0] + cuts, cuts + [1.0])]
        lengths = [a * L * random.uniform(0.0, 1.0) ** 0.1 for L in lengths]
        starts = [random.uniform(-1e4, 1e4) for _ in range(q)]
        omega = random.uniform(1 / (4 * a), 1 / (2 * a))
        gap = largest_gap([(omega * s, omega * L) for s, L in zip(starts, lengths)])
        worst = min(worst, gap * 2 * q)
    report("Theorem F: complement of image of omega*E contains an arc of length >= 1/(2q)", worst >= 1 - 1e-12,
           "min over 20000 trials of (largest gap)*(2q) = %.6f" % worst)


# ---------------------------------------------------------------------------
# 4. Proposition 9.5: kernel K, its integrals, and the inequality for a modulated bump
# ---------------------------------------------------------------------------
def K_closed(s):
    if s == 0:
        return 2 / math.pi ** 2
    if abs(s) == 1:
        return 0.0  # integrable log singularity; a single point has measure zero
    return math.log(abs((1 + s) / (1 - s))) / (math.pi ** 2 * s)


def K_cdf(x):
    """int_{-inf}^x K, using evenness: 1/2 + sign(x) int_0^{|x|} K."""
    y = abs(x)
    part = integrate.quad(K_closed, 0, min(y, 1.0), limit=400)[0]
    if y > 1:
        part += integrate.quad(K_closed, 1.0, y, limit=400)[0]
    return 0.5 + math.copysign(part, x)


def K_def(s):
    f = lambda t: abs(math.sin(t)) / (math.pi * ((s - math.cos(t)) ** 2 + math.sin(t) ** 2))
    pts = [math.pi / 2, math.pi, 3 * math.pi / 2]
    return integrate.quad(f, 0, TWO_PI, points=pts, limit=400)[0] / TWO_PI


def check_kernel():
    errs = [abs(K_closed(s) - K_def(s)) for s in (0.0, 0.1, 0.5, 0.9, 0.99, 1.01, 1.5, 3.0, 10.0, -0.7, -2.0)]
    report("Prop 9.5: closed form of K equals its definition", max(errs) < 1e-8, "max err %.1e" % max(errs))
    tot = 2 * (integrate.quad(K_closed, 0, 1, limit=400)[0] + integrate.quad(K_closed, 1, np.inf, limit=400)[0])
    report("Prop 9.5: int K = 1", abs(tot - 1) < 1e-7, "int K = %.10f" % tot)
    sq = lambda s: K_closed(s) ** 2
    n2 = 2 * (integrate.quad(sq, 0, 1, limit=400)[0] + integrate.quad(sq, 1, np.inf, limit=400)[0])
    report("Prop 9.5: ||K||_2^2 = 2/pi^2", abs(n2 - 2 / math.pi ** 2) < 1e-7, "%.10f vs %.10f" % (n2, 2 / math.pi ** 2))
    i1 = integrate.quad(lambda x: x * x / math.sinh(x) ** 2 if x > 0 else 1.0, 0, 60)[0]
    i2 = integrate.quad(lambda x: x * x / math.cosh(x) ** 2, 0, 60)[0]
    report("Prop 9.5: int x^2/sinh^2 = pi^2/6, int x^2/cosh^2 = pi^2/12",
           abs(i1 - math.pi ** 2 / 6) < 1e-9 and abs(i2 - math.pi ** 2 / 12) < 1e-9, "%.10f %.10f" % (i1, i2))
    m1 = integrate.quad(lambda t: abs(math.sin(t)), 0, TWO_PI, points=[math.pi])[0] / TWO_PI
    m2 = integrate.quad(lambda t: math.log(abs(math.sin(t))), 0, TWO_PI, points=[math.pi], limit=200)[0] / TWO_PI
    report("Prop 9.5: circle averages 2/pi and -log 2", abs(m1 - 2 / math.pi) < 1e-10 and abs(m2 + math.log(2)) < 1e-8)
    # optimal choice of R in the consequence (R = c b): C > 4c / (1/2 - sqrt(2)/(pi sqrt c))
    g = lambda c: 4 * c / (0.5 - math.sqrt(2) / (math.pi * math.sqrt(c)))
    c_paper = 32 / math.pi ** 2
    res = optimize.minimize_scalar(g, bounds=(1.0, 20.0), method="bounded")
    print("  constant of the consequence with R=c*b: c=32/pi^2 gives %.4f (=512/pi^2=%.4f); optimal c=%.4f (18/pi^2=%.4f) gives %.4f (432/pi^2=%.4f)"
          % (g(c_paper), 512 / math.pi ** 2, res.x, 18 / math.pi ** 2, res.fun, 432 / math.pi ** 2))


def bump_hat_factory(a, shift, npts=4001):
    """phi = Fourier transform of x -> e^{2 pi i shift x} psi(x), psi a C^infty bump on [-a/2, a/2], ||phi||_2 = 1."""
    xs = np.linspace(-a / 2, a / 2, npts)
    with np.errstate(divide="ignore", over="ignore"):
        u = 2 * xs / a
        psi = np.where(np.abs(u) < 1, np.exp(-1.0 / np.maximum(1e-300, 1 - u ** 2)), 0.0)
    dx = xs[1] - xs[0]
    norm = math.sqrt(np.sum(psi ** 2) * dx)
    psi = psi / norm

    def phi(xi):
        xi = np.atleast_1d(np.asarray(xi, dtype=complex))
        out = np.empty(xi.shape, dtype=complex)
        for i0 in range(0, xi.size, 2000):
            ph = np.exp(-2j * math.pi * np.outer(xi[i0:i0 + 2000] - shift, xs))
            out[i0:i0 + 2000] = (ph @ psi) * dx
        return out

    return phi


def check_prop95_inequality():
    worst_margin = math.inf
    count = 0
    deltas = []
    for a in (1.0, 2.0):
        for shift in (1.0, 3.0, 6.0):
            phi = bump_hat_factory(a, shift)
            grid = np.linspace(-200, 0, 80001)
            vals = np.abs(phi(grid)) ** 2
            dxg = grid[1] - grid[0]
            for b in (0.5, 1.0, 2.0):
                # Sigma = superlevel set of |phi|^2 on (-200,0) of measure about b (tail beyond -200 is negligible)
                order = np.argsort(-vals)
                k = int(round(b / dxg))
                mask = np.zeros_like(vals, dtype=bool)
                mask[order[:k]] = True
                delta = min(max(float(np.sum(vals[~mask]) * dxg), 1e-300), 1.0)
                deltas.append(delta)
                for lam in (-2.0, -0.5, 0.0, 0.7):
                    for R in (0.5, 1.0, 3.0, 8.0):
                        # w as in the statement (uses only |Sigma| <= b):
                        Kint = K_cdf(-lam / R)
                        w = max(0.0, Kint - (1 / math.pi) * math.sqrt(2 * b / R))
                        rhs = 2 * a * R + math.log(2 / math.sqrt(math.pi * R)) + 0.5 * w * math.log(delta)
                        lhs = math.log(abs(phi(lam)[0]) + 1e-300)
                        worst_margin = min(worst_margin, rhs - lhs)
                        count += 1
    report("Prop 9.5: inequality holds for modulated bumps (%d cases)" % count, worst_margin >= 0,
           "min(rhs - lhs) = %.3f; delta range [%.1e, %.1e]" % (worst_margin, min(deltas), max(deltas)))


# ---------------------------------------------------------------------------
# 5. Weight facts used before Proposition 9.6
# ---------------------------------------------------------------------------
def check_weights():
    t = np.linspace(0, TWO_PI, 200001)
    lhs = np.real((1 + np.exp(1j * t)) ** 2)
    rhs = 2 * np.cos(t) * (1 + np.cos(t))
    report("weights: Re(1+e^{it})^2 = 2 cos t (1+cos t)", np.max(np.abs(lhs - rhs)) < 1e-12)
    r = np.sqrt(np.random.rand(400000)) * 0.5
    th = np.random.rand(400000) * TWO_PI
    w = r * np.exp(1j * th)
    mn = np.min(np.real((1 + w) ** 2))
    report("weights: min_{|w|<=1/2} Re(1+w)^2 = 1/4", mn >= 0.25 - 1e-12 and mn < 0.2501, "sampled min %.6f" % mn)
    # weight bounds on T: Re W >= -log(1/rho) on the arc, >= 0 off it (W = -(1/4)log(1/rho)(1+e^{-2 pi i alpha} z)^2)
    c = np.cos(t)
    ReW_over_L = -0.25 * 2 * c * (1 + c)
    ok = bool(np.all(ReW_over_L >= -1 - 1e-12) and np.all(ReW_over_L[c <= 0] >= -1e-15))
    report("weights: Re W >= -log(1/rho) on T and Re W >= 0 off the half circle", ok)


# ---------------------------------------------------------------------------
# 6. Constants quoted in Section 9 and the introduction
# ---------------------------------------------------------------------------
def check_constants():
    v1 = 128 * math.log(2 * math.e)
    v2 = 512 / math.pi ** 2
    v3 = 192 * math.log(2) + 384 * math.log(384)
    kappa_EV = 2 * math.log2(72)
    v4 = 24 * math.pi * (1 + kappa_EV)
    print("  128 log(2e) = %.3f ; 512/pi^2 = %.3f ; 192 log2 + 384 log384 = %.1f ; kappa_EV = 2 log2 72 = %.3f ; 24 pi (1+kappa_EV) = %.1f"
          % (v1, v2, v3, kappa_EV, v4))
    report("constants: 128 log(2e) ~ 216.7 and 512/pi^2 ~ 51.9", abs(v1 - 216.7) < 0.05 and abs(v2 - 51.9) < 0.05)
    # Theorem F exponent bookkeeping: s log(2eq) <= 16 log(2eq) a(b+|lam|); (1/(4q)) log rho <= O(1) - C ab/(8q)
    for q in (1, 2, 3, 10):
        need = 8 * q * 16 * math.log(2 * math.e * q)
        report("constants: Theorem F threshold for q=%d equals 128 q log(2eq)" % q,
               abs(need - 128 * q * math.log(2 * math.e * q)) < 1e-9, "%.2f" % need)


if __name__ == "__main__":
    check_lemma91()
    check_theorem_E()
    check_theorem_F_arc()
    check_kernel()
    check_prop95_inequality()
    check_weights()
    check_constants()
    print("SUMMARY: %d failures%s" % (len(FAILS), (": " + ", ".join(FAILS)) if FAILS else ""))
