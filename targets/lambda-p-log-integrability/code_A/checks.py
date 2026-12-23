# Curated by Paata Ivanisvili
# Numerical sanity checks (evidence only) for constructor_A.md:
#  (1) Theorem 4(a): K_p(F) >= (m-1)^{p/2} / (pi e^2 2^{(p-2)/2} (N-1)) for F subset of an N-term progression, |F| = m,
#      using the function with a zero of order m-1 (divided-difference weights).
#  (2) Theorem 4(b): Hilbert cubes: int log^s(1+1/|f|) >= (k log2 / 2)^s / 8 for f = prod(1+e^{i d_j x})/norm.
#  (4) Lemma B (small balls for Steinhaus sums), Monte Carlo.
#  (5) Theorem 1, (4.2): the law of |f| for two blocks versus the independent model (one example).
#  (3) Bessel bounds used in Lemma 2.3: |J_0(u)| <= (2/(pi u))^{1/2} and |J_0(u)| <= exp(-min(u^2,1)/5).
import math, random, sys
import numpy as np
import mpmath as mp
from scipy.special import j0

random.seed(1)
rng = np.random.default_rng(1)


def check_progression():
    print("(1) zero of order m-1 on a subset of an N-term progression")
    ok = True
    mp.mp.dps = 60
    for (N, m) in [(8, 3), (16, 5), (30, 8), (30, 15), (60, 12), (40, 40), (100, 20)]:
        J = sorted(random.sample(range(N), m))
        c = []
        for j in J:
            prod = mp.mpf(1)
            for l in J:
                if l != j:
                    prod *= mp.mpf(j - l)
            c.append(1 / prod)
        nrm = mp.sqrt(sum(x * x for x in c))
        c = [x / nrm for x in c]
        # quadrature on theta in (0, pi) by symmetry: |g(e^{i theta})| = |g(e^{-i theta})| (real coefficients)
        npts = 4000
        tot = {s: mp.mpf(0) for s in (0.25, 0.5, 1.0, 2.0)}
        for q in range(npts):
            th = mp.pi * (q + mp.mpf('0.5')) / npts
            z = mp.e ** (1j * th)
            val = abs(sum(ck * z ** jk for ck, jk in zip(c, J)))
            L = mp.log(1 + 1 / val)
            for s in tot:
                tot[s] += L ** s
        for s in tot:
            integral = float(tot[s] / npts)
            bound = (m - 1) ** (s + 1) / (math.pi * math.e ** 2 * 2 ** s * (N - 1))
            flag = integral >= bound
            ok &= flag
            print(f"  N={N:4d} m={m:3d} s={s:4.2f}  integral={integral:9.4f}  bound={bound:9.4f}  {'ok' if flag else 'VIOLATED'}")
    return ok


def check_cubes():
    print("(2) Hilbert cubes")
    ok = True
    for trial in range(8):
        k = int(rng.integers(2, 14))
        dmax = int(rng.integers(3, 400))
        d = rng.integers(1, dmax + 1, size=k)
        # grid finer than the total degree so that the mean of |f|^2 is exact up to rounding
        deg = int(d.sum())
        n = max(2 ** 18, 8 * deg + 8)
        x = (np.arange(n) + 0.5) * 2 * np.pi / n
        S = np.zeros(n)
        for dj in d:
            S += np.log(np.maximum(np.abs(2 * np.cos(dj * x / 2)), 1e-300))
        m2 = S.max()
        L = 0.5 * (np.log(np.mean(np.exp(2 * (S - m2)))) + 2 * m2)
        for s in (0.1, 0.5, 1.0, 3.0):
            logf = S - L
            integral = np.mean(np.log1p(np.exp(np.minimum(-logf, 700))) ** s)
            bound = (k * math.log(2) / 2) ** s / 8
            flag = integral >= bound
            ok &= flag
            print(f"  k={k:2d} deg={deg:5d} s={s:3.1f} L={L:7.3f} (>= {0.5*k*math.log(2):6.3f})  integral={integral:8.4f} bound={bound:8.4f}  {'ok' if flag else 'VIOLATED'}")
    return ok


def check_small_ball():
    print("(4) Lemma B: P(|sum c_i e^{i phi_i}| <= r) / r^{1/4} for normalized coefficient vectors (Monte Carlo)")
    configs = {
        "one": np.array([1.0]),
        "two equal": np.array([1.0, 1.0]),
        "three equal": np.array([1.0, 1.0, 1.0]),
        "hundred equal": np.ones(100),
        "geometric 1/2": 0.5 ** np.arange(12),
        "one big, many small": np.concatenate([[1.0], 0.05 * np.ones(200)]),
    }
    worst = 0.0
    for name, c in configs.items():
        c = c / np.sqrt(np.sum(c * c))
        cnt = {r: 0 for r in (0.3, 0.1, 0.03, 0.01, 0.003)}
        tot = 0
        for _ in range(10):
            ph = rng.uniform(0, 2 * np.pi, size=(100000, len(c)))
            z = np.abs((c * np.exp(1j * ph)).sum(axis=1))
            for r in cnt:
                cnt[r] += int(np.count_nonzero(z <= r))
            tot += len(z)
        ratios = {r: cnt[r] / tot / r ** 0.25 for r in cnt}
        worst = max(worst, max(ratios.values()))
        print("  %-20s" % name, " ".join(f"r={r}: {v:.3f}" for r, v in ratios.items()))
    print(f"  largest ratio seen: {worst:.3f} (Lemma B asserts boundedness by an absolute constant)")
    return worst < 3


def check_block_transfer():
    # Theorem 1, (4.2): two blocks F = {0..5}; compare the law of |f| on T with the independent model
    # |e^{i phi1} g1(y1) + e^{i phi2} g2(y2)| (Kolmogorov distance of the empirical distribution functions).
    print("(5) block transfer: law of |f| versus the independent model")
    F = np.arange(6)
    ngrid = 2 ** 22
    x = np.arange(ngrid) * 2 * np.pi / ngrid
    ok = True
    for (n2, m2) in [(1, 1), (7, 60), (101, 5003), (1009, 100003)]:
        dist = 0.0
        for trial in range(3):
            c = rng.normal(size=12) + 1j * rng.normal(size=12)
            c /= np.linalg.norm(c)
            spec = np.zeros(ngrid, dtype=complex)
            for b in F:
                spec[1 + b] += c[b]
                spec[m2 + n2 * b] += c[6 + b]
            f = np.abs(np.fft.ifft(spec) * ngrid)
            ph = rng.uniform(0, 2 * np.pi, size=(4, 400000))
            g1 = np.exp(1j * np.outer(ph[1], F)) @ c[:6]
            g2 = np.exp(1j * np.outer(ph[3], F)) @ c[6:]
            model = np.abs(np.exp(1j * ph[0]) * g1 + np.exp(1j * ph[2]) * g2)
            r = np.linspace(0.0, 3.5, 701)
            Ff = np.searchsorted(np.sort(f), r) / f.size
            Fm = np.searchsorted(np.sort(model), r) / model.size
            dist = max(dist, np.max(np.abs(Ff - Fm)))
        print(f"  n2={n2:5d} m2={m2:6d}: max Kolmogorov distance {dist:.4f}")
        if n2 >= 101:
            ok &= dist < 0.02
    return ok


def check_bessel():
    print("(3) Bessel bounds")
    u = np.concatenate([np.linspace(1e-6, 1, 200001), np.linspace(1, 2000, 2000001)])
    v = np.abs(j0(u))
    a = np.max(v - np.sqrt(2 / (np.pi * u)))
    b = np.max(v - np.exp(-np.minimum(u * u, 1) / 5))
    print(f"  max(|J0| - sqrt(2/(pi u))) = {a:.3e},  max(|J0| - exp(-min(u^2,1)/5)) = {b:.3e}")
    return a <= 1e-12 and b <= 1e-12


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    r = [check_progression(), check_cubes(), check_bessel(), check_small_ball(), check_block_transfer()]
    print("ALL OK" if all(r) else "SOME CHECK FAILED", r)
