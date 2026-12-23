# Curated by Paata Ivanisvili
# Pointwise bound for the minimizer v of cost_mu(K): S = max_T |v|^2 / |v|_2^2. If S <= C (1 + (n/M)^{1/2}) for all measures of mass M and heads with
# n terms, then along EVERY increasing path from 0 to mu the rate d log cost^2 = 2 (int |v|^2 dnu / |v|_2^2 - nu(T)) is at most 2 (C(1+(n/M)^{1/2}) - 1) nu(T),
# hence cost <= exp((C-1) M + 2 C (n M)^{1/2}). Hill climbing of S / (1 + (n/M)^{1/2}) over atomic measures (kind A), or over mu = l chi_E dm with E a union of
# arcs and |E| = beta (kind E; also reports the maximum over E and over the complement separately).
# Usage: sup_test.py A seconds seed Mmin Mmax nmax Qmax        or  sup_test.py E seconds seed beta lmin lmax nmax Qmax
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat
from s_up_climb import resid
from nonconc import chi_hat

def vgrid(d, K, m=None):
    r = resid(d, K); N = K[-1]; m = m or max(256, 8 * (N + 1)); a = np.zeros(m, complex); a[:N + 1] = r
    return np.abs(np.fft.ifft(a) * m) ** 2 / float((np.abs(r) ** 2).sum()), float((np.abs(r) ** 2).sum())     # |v|^2/|v|_2^2 at x = -j/m, |x_K|^2

def objA(w, x, M, K):
    g, s = vgrid(delta_np(M * mu_hat(w, x, K[-1]), K[-1]), K); return float(g.max()) / (1 + math.sqrt(len(K) / M)), 1 / s, g

def objE(arcs, l, K):
    g, s = vgrid(delta_np(l * chi_hat(arcs, K[-1]), K[-1]), K); m = len(g); t = (-np.arange(m) / m) % 1; ind = np.zeros(m, bool)
    for c, L in arcs: ind |= np.abs((t - c + 0.5) % 1 - 0.5) <= L / 2
    M = l * sum(L for _, L in arcs); q = 1 + math.sqrt(len(K) / M)
    on, off = float(g[ind].max()) if ind.any() else 0.0, float(g[~ind].max()); return max(on, off) / q, 1 / s, (on / q, off / q)

if __name__ == "__main__":
    kind, T, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(seed); t0 = time.time(); res = []
    if kind == "A": Mmin, Mmax = float(sys.argv[4]), float(sys.argv[5]); nmax, Qmax = int(sys.argv[6]), int(sys.argv[7])
    else: beta, Mmin, Mmax = float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]); nmax, Qmax = int(sys.argv[7]), int(sys.argv[8])
    def norm(ls): ls = np.maximum(ls, 1e-4); return ls * beta / ls.sum()
    def ev(p, y, l, K):
        try:
            v, c2, extra = (objA(p, y, l, K) if kind == "A" else objE(list(zip(y, p)), l, K))
            return (v, extra) if np.isfinite(v) and 1 - 1e-6 < c2 < 1e12 else (-1, None)
        except (np.linalg.LinAlgError, ValueError, OverflowError, ZeroDivisionError): return -1, None
    while time.time() - t0 < T:
        n = int(rng.integers(1, nmax + 1)); J = int(rng.integers(1, 8)); l = float(np.exp(rng.uniform(math.log(Mmin), math.log(Mmax)))); st = rng.integers(0, 3)
        if st == 0: K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist())
        elif st == 1: g = int(rng.integers(1, Qmax // n + 1)); K = [g * k for k in range(1, n + 1)]
        else: a = int(rng.integers(1, Qmax - n + 1)); K = list(range(a, a + n))
        p = rng.dirichlet(np.ones(J)) if kind == "A" else norm(rng.exponential(1, J)); y = rng.uniform(0, 1, J); cur, ex = ev(p, y, l, K); step = 0.2
        for it in range(160):
            p2, y2, l2, K2 = p.copy(), y.copy(), l, list(K); u = rng.random()
            if u < 0.35: y2 = (y + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
            elif u < 0.6: p2 = p * np.exp(2 * step * rng.standard_normal(J)); p2 = p2 / p2.sum() if kind == "A" else norm(p2)
            elif u < 0.75: l2 = min(Mmax, max(Mmin, l * math.exp(step * rng.standard_normal())))
            else:
                i = int(rng.integers(0, n)); k2 = int(rng.integers(1, Qmax + 1))
                if k2 in K2: continue
                K2[i] = k2; K2.sort()
            v, ex2 = ev(p2, y2, l2, K2)
            if v > cur: p, y, l, K, cur, ex = p2, y2, l2, K2, v, ex2
            elif it % 20 == 19: step *= 0.75
        res.append((cur, l, K, [(round(float(a), 3), round(float(b), 4)) for a, b in zip(p, y) if a > 1e-3 * (1 if kind == "A" else beta)], ex if kind == "E" else None))
    res.sort(key=lambda r: -r[0])
    print("max_T|v|^2/(|v|_2^2 (1+(n/M)^0.5)), %s: %d climbs (seed %d, %.0f s), %s in [%g, %g], n <= %d, positions <= %d. Largest values:" % (
        "atoms (weight, position)" if kind == "A" else "mu = l chi_E dm, |E| = %g, arcs (length, centre)" % beta, len(res), seed, time.time() - t0,
        "M" if kind == "A" else "l", Mmin, Mmax, nmax, Qmax))
    for r in res[:5]: print("  %.4f  %s = %.4f  K = %s  %s%s" % (r[0], "M" if kind == "A" else "l", r[1], r[2], r[3], "" if r[4] is None else "  (max on E %.3f, off E %.3f)" % r[4]), flush=True)
