"""Hostile-audit spot checks for constructor_A.md (polymer-tails). Evidence only.

Part 1: elementary inequalities used in Theorems A, B, D (exact/grid checks).
Part 2: F3(iv) local Gaussian bound in d = 3 via exact convolution, with C_d computed from the exact kernel.
Part 3: Lemma D2 scaling, independent implementation. Only the difference walk X_s = sum_r (eps_r - eps'_r) is
        simulated; the initial offset z = y - y' (independent, law mu = nu_n * nu_n reflected) is integrated out
        exactly: E[L_T] = sum_{s<=T} E[mu(-X_s)] (Rao-Blackwellisation). The horizon is T = K s_* plus, optionally,
        an analytic LCLT tail estimate is NOT added (we report truncated sums only).
Run: OMP_NUM_THREADS=1 python3 checks.py
"""
import math
import sys
import numpy as np

rng = np.random.default_rng(20261207)


def part1():
    out = []
    # F3(iii): |Lambda_n| >= n^d / (2 d!)
    worst = 1e9
    for d in (3, 4, 5, 6):
        for n in range(1, 41):
            # count points with |y|_1 <= n, |y|_1 = n mod 2, via generating function of |y|_1 counts
            # number of y in Z^d with |y|_1 = k: sum_j 2^j C(d,j) C(k-1,j-1) (k>=1), 1 (k=0)
            cnt = 0
            for k in range(n, -1, -2):
                if k == 0:
                    cnt += 1
                else:
                    cnt += sum(2 ** j * math.comb(d, j) * math.comb(k - 1, j - 1) for j in range(1, min(d, k) + 1))
            ratio = cnt / (n ** d / (2 * math.factorial(d)))
            worst = min(worst, ratio)
    out.append("F3(iii) min |Lambda_n| / (n^d/(2 d!)) over d=3..6, n=1..40: %.4f (must be >= 1)" % worst)
    # c_4 >= 1/3 (in fact >= ln2/2)
    c4 = min(((d + 2) / 2) * (1 - 2 ** (-2 / (d + 2))) for d in range(3, 200))
    out.append("c_4 min over d=3..199: %.4f (claimed >= 1/3)" % c4)
    # g(x) <= (4/3) x^2 and |ln(1+-x)| <= 2|x| on [-1/2, 1/2]
    x = np.linspace(-0.5, 0.5, 200001)
    g = (1 + x) * np.log1p(x) + (1 - x) * np.log1p(-x)
    out.append("max g(x) - (4/3)x^2 on [-1/2,1/2]: %.3e (must be <= 0)" % np.max(g - 4 / 3 * x ** 2))
    out.append("max |ln(1+x)| - 2|x| on [-1/2,1/2]: %.3e (must be <= 0)" % np.max(np.abs(np.log1p(x)) - 2 * np.abs(x)))
    # (f): sum_{r>=1} min(m, C r^{-d/2}) <= (2 + 2C/(d-2)) m^{1-2/d}, m in (0,1]
    from scipy.special import zeta
    worst = 0.0
    for d in (3, 4, 5):
        for C in (0.2, 0.66, 1.0, 5.0):
            for m in np.logspace(-12, 0, 49):
                r1 = math.floor((C / m) ** (2 / d))  # terms r <= r1 equal m (C r^{-d/2} >= m)
                s = m * r1 + C * zeta(d / 2, r1 + 1)  # exact: sum_{r>r1} C r^{-d/2} = C zeta(d/2, r1+1)
                worst = max(worst, s / ((2 + 2 * C / (d - 2)) * m ** (1 - 2 / d)))
    out.append("(f) max ratio sum/bound over grid: %.4f (must be <= 1)" % worst)
    # Hoeffding-type tails used in D2(b), D3: P(Bin-type N < s/2) <= e^{-s/4} when means >= 1/2: check exact binomial
    worst = 0.0
    from math import comb
    for s in range(4, 200, 7):
        nn = 2 * s
        p = 0.5
        tail = sum(comb(nn, k) * p ** nn for k in range(0, math.ceil(s / 2)))
        worst = max(worst, tail / math.exp(-s / 4))
    out.append("P(Bin(2s,1/2) < s/2)/e^{-s/4} max over s=4..200: %.4f (must be <= 1)" % worst)
    return out


def srw_kernels(d, tmax):
    """Exact q_t on a cube grid for t=0..tmax (d=3). Returns list of arrays centred at index tmax."""
    L = 2 * tmax + 1
    q = np.zeros((L,) * d)
    c = tmax
    q[(c,) * d] = 1.0
    ks = [q.copy()]
    for t in range(1, tmax + 1):
        nq = np.zeros_like(q)
        for i in range(d):
            nq += np.roll(q, 1, axis=i) + np.roll(q, -1, axis=i)
        q = nq / (2 * d)
        ks.append(q.copy())
    return ks


def part2():
    d, tmax = 3, 60
    ks = srw_kernels(d, tmax)
    Cd = max(t ** (d / 2) * ks[t].max() for t in range(1, tmax + 1))
    out = ["C_3 := max_{1<=t<=%d} t^{3/2} max_z q_t^z = %.4f (attained at t=%d)" % (
        tmax, Cd, max(range(1, tmax + 1), key=lambda t: t ** 1.5 * ks[t].max()))]
    # F3(iv): q_N^x <= 4 d 2^d C_d N^{-d/2} exp(-|x|_inf^2/(8N)), N>=2
    c = tmax
    idx = np.indices(ks[0].shape) - c
    linf = np.max(np.abs(idx), axis=0)
    worst = 0.0
    for N in range(2, tmax + 1):
        bound = 4 * d * 2 ** d * Cd * N ** (-d / 2) * np.exp(-linf ** 2 / (8 * N))
        m = ks[N] > 0
        worst = max(worst, np.max(ks[N][m] / bound[m]))
    out.append("F3(iv) max_{N<=%d,x} q_N^x / bound = %.3e (must be <= 1)" % (tmax, worst))
    # sharper: how small could the Gaussian constant be? max over N,x of q_N^x N^{d/2} exp(|x|^2/(8N))
    worst2 = 0.0
    for N in range(2, tmax + 1):
        m = ks[N] > 0
        worst2 = max(worst2, np.max(ks[N][m] * N ** (d / 2) * np.exp(linf[m] ** 2 / (8 * N))))
    out.append("   (max q_N^x N^{3/2} e^{|x|_inf^2/(8N)} = %.3f vs constant 4d2^dC_d = %.1f)" % (worst2, 4 * d * 2 ** d * Cd))
    return out


def lambda_indicator(n, d=3):
    r = np.arange(-n, n + 1)
    g = np.meshgrid(*([r] * d), indexing="ij")
    l1 = sum(np.abs(a) for a in g)
    return ((l1 <= n) & ((l1 - n) % 2 == 0)).astype(float)


def offset_law(n, d=3):
    """mu(w) = P(y - y' = w), y, y' iid uniform on Lambda_n; array indexed by w + 2n."""
    ind = lambda_indicator(n, d)
    size = 4 * n + 1
    F = np.fft.rfftn(ind, s=(size,) * d)
    # P(y - y' = w) = sum_v ind(v) ind(v - w) / |Lambda|^2  = correlation
    G = np.fft.rfftn(ind[::-1, ::-1, ::-1], s=(size,) * d)
    corr = np.fft.irfftn(F * G, s=(size,) * d)
    corr = np.clip(np.round(corr), 0, None)
    return corr / ind.sum() ** 2


def sample_ball(m, d=3):
    g = rng.standard_normal((m, d))
    g /= np.linalg.norm(g, axis=1, keepdims=True)
    return g * rng.random((m, 1)) ** (1.0 / d)


def step(m, omega, v, d=3):
    i = rng.integers(0, d, size=m)
    if omega is None:
        pp = np.full(m, 0.5)
    else:
        pp = 0.5 * (1.0 + d * v * omega[np.arange(m), i])
    sgn = np.where(rng.random(m) < pp, 1, -1)
    st = np.zeros((m, d), dtype=np.int64)
    st[np.arange(m), i] = sgn
    return st


def part3(ns, m, vbar, K, drift=True):
    d = 3
    out = []
    for n in ns:
        mu = offset_law(n)
        c = 2 * n
        s_star = n / vbar
        T = int(K * s_star)
        om = sample_ball(m) if drift else None
        omp = sample_ball(m) if drift else None
        X = np.zeros((m, d), dtype=np.int64)
        acc = np.zeros(m)
        for s in range(1, T + 1):
            v = vbar * (1.0 + s / s_star) ** (-d / (d + 2.0))
            X += step(m, om, v) - step(m, omp, v)
            w = -X
            ok = np.all(np.abs(w) <= c, axis=1)
            if ok.any():
                ww = w[ok] + c
                acc[ok] += mu[ww[:, 0], ww[:, 1], ww[:, 2]]
        EL = acc.mean()
        se = acc.std() / math.sqrt(m)
        out.append("n=%3d vbar=%.4f T=%6d %s: E[L_T]=%.5f +- %.5f ; E[L_T]*n^2*vbar=%.4f ; E[L_T]*n=%.4f" % (
            n, vbar, T, "drift" if drift else "plain", EL, se, EL * n ** 2 * vbar, EL * n))
        print(out[-1], flush=True)
    return out


def part6(ns, m, vbar, K, drift=True):
    """Same as part3 but walkers start uniformly on the cube {|y|_inf <= n} (offset law in closed form,
    mu(w) = prod_i (2n+1-|w_i|)_+/(2n+1)^2), which allows larger n; collisions split by time windows."""
    d = 3
    for n in ns:
        s_star = n / vbar
        T = int(K * s_star)
        edges = [s_star, 5 * s_star, K * s_star]
        om = sample_ball(m) if drift else None
        omp = sample_ball(m) if drift else None
        X = np.zeros((m, d), dtype=np.int64)
        acc = np.zeros((m, 3))
        side = 2 * n + 1
        for s in range(1, T + 1):
            v = vbar * (1.0 + s / s_star) ** (-d / (d + 2.0))
            X += step(m, om, v) - step(m, omp, v)
            mu = np.prod(np.clip(side - np.abs(X), 0, None), axis=1) / side ** (2 * d)
            k = 0 if s <= edges[0] else (1 if s <= edges[1] else 2)
            acc[:, k] += mu
        tot = acc.sum(axis=1)
        EL, se = tot.mean(), tot.std() / math.sqrt(m)
        w = acc.mean(axis=0)
        print("cube n=%3d vbar=%.4f T=%6d %s: E[L_T]=%.3e +- %.1e ; *n^2*vbar=%.4f ; windows (<=s*, <=5s*, <=%ds*): %.2e %.2e %.2e" % (
            n, vbar, T, "drift" if drift else "plain", EL, se, EL * n ** 2 * vbar, int(K), w[0], w[1], w[2]), flush=True)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "6":
        part6([16, 32, 64, 128, 256], 2000, 1 / 6, 20.0, drift=True)
        sys.exit(0)
    which = sys.argv[1] if len(sys.argv) > 1 else "12"
    if "1" in which:
        for line in part1():
            print(line, flush=True)
    if "2" in which:
        for line in part2():
            print(line, flush=True)
    if "3" in which:
        part3([8, 16, 32], 4000, 1 / 6, 20.0, drift=True)
        part3([8, 16, 32], 4000, 1 / 6, 20.0, drift=False)
    if "4" in which:
        part3([64], 3000, 1 / 6, 20.0, drift=True)
    if "5" in which:
        part3([32], 4000, 1 / 12, 20.0, drift=True)
    if "7" in which:
        part3([128], 2000, 1 / 6, 20.0, drift=True)
