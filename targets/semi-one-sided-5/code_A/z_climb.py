# Curated by Paata Ivanisvili
# Inequalities for the minimizer v of cost_mu(K), mu = M*mubar (atoms), Lambda(M,n) = sum_{q<=n} E_q(M) (= value at 1 of (exp(2Mz/(1-z)))_{<=n}):
#   (Z)   max_T |v| <= Lambda(M,|K|)
#   (Z')  int |v|^2 dmubar <= Lambda(M,|K|)^2.
# (Z') along rays implies Conjecture X: w = cost^2 - D^2 satisfies w' = 2(int|v|^2 dmubar - cost^2) - 2(Lambda^2 - D^2) <= -2w, w(0) = 0.
# Hill climbing over measure, mass (Mmin..Mmax) and head. Best cases rechecked with 600 bits.
# Usage: z_climb.py Z|Zp seconds seed Mmin Mmax nmax Qmax
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat
from ode_test import Ecoef
from s_up_climb import resid

GRID = 1024
def value(kind, w, x, M, K):
    try:
        N = K[-1]; d = delta_np(M * mu_hat(w, x, N), N); r = resid(d, K); s = float((np.abs(r) ** 2).sum()); v = r / s
        L = float(Ecoef(M, len(K)).sum())
        if kind == "Z":
            g = np.fft.ifft(np.concatenate([v, np.zeros(max(GRID - len(v), 0))])) * max(GRID, len(v)); return float(np.abs(g).max()) / L
        Z = np.exp(2j * np.pi * x); I = float(sum(a * abs(np.polyval(v[::-1], z)) ** 2 for a, z in zip(w, Z))); return I / L ** 2
    except (np.linalg.LinAlgError, ValueError, OverflowError, FloatingPointError):
        return -1.0

def recheck(kind, w, x, M, K):
    from flint import ctx, acb, arb
    from model import log_coeffs, delta_from_log, gram, Head
    ctx.prec = 600; atoms = [(float(M * a), float(b)) for a, b in zip(w, x)]; Q = max(K)
    d = delta_from_log(log_coeffs(Q, atoms=atoms), Q); H = Head(d, gram(d, Q)); [H.add(k) for k in K]
    v = [acb(0)] * (Q + 1); v[0] = acb(1)
    for i, k in enumerate(H.K):
        for m in range(1, k + 1): v[m] = v[m] - H._y[i] * d[k - m].conjugate()
    L = float(Ecoef(M, len(K)).sum()); pi = arb.pi()
    def val(t):
        z = (acb(0, 2) * pi * arb(t)).exp(); s = acb(0)
        for c in reversed(v): s = s * z + c
        return float(abs(s))
    if kind == "Z": return max(val(j / GRID) for j in range(GRID)) / L
    return sum(float(a) * val(b) ** 2 for a, b in zip(w, x)) / L ** 2

if __name__ == "__main__":
    kind, T, seed, Mmin, Mmax, nmax, Qmax = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
    rng = np.random.default_rng(seed); t0 = time.time(); res = []
    while time.time() - t0 < T:
        n = int(rng.integers(1, nmax + 1)); J = int(rng.integers(1, 8)); M = float(np.exp(rng.uniform(math.log(Mmin), math.log(Mmax)))); st = rng.integers(0, 4)
        if st == 0: K = list(range(1, n + 1))
        elif st == 1: g = int(rng.integers(1, 7)); K = [g * k for k in range(1, n + 1)]
        elif st == 2: a = int(rng.integers(1, 20)); K = sorted(rng.choice(np.arange(a, a + 2 * n + 1), n, replace=False).tolist())
        else: K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist())
        w = rng.dirichlet(np.ones(J) * rng.choice([0.4, 1.0])); x = rng.uniform(0, 1, J); cur = value(kind, w, x, M, K); step = 0.25
        for it in range(150):
            w2, x2, M2, K2 = w.copy(), x.copy(), M, list(K); u = rng.random()
            if u < 0.35: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
            elif u < 0.6: w2 = w * np.exp(step * 2 * rng.standard_normal(J)); w2 /= w2.sum()
            elif u < 0.75: M2 = min(Mmax, max(Mmin, M * math.exp(step * rng.standard_normal())))
            else:
                i = int(rng.integers(0, n)); k2 = int(rng.integers(1, Qmax + 1))
                if k2 in K2: continue
                K2[i] = k2; K2.sort()
            val = value(kind, w2, x2, M2, K2)
            if val > cur: w, x, M, K, cur = w2, x2, M2, K2, val
            elif it % 20 == 19: step *= 0.75
        res.append((cur, M, K, w, x))
    res.sort(key=lambda r: -r[0])
    print("%s: %d climbs (seed %d, %.0f s, %g <= M <= %g, n <= %d, positions <= %d). Largest ratios (600-bit recheck at the end):" % (kind, len(res), seed, time.time() - t0, Mmin, Mmax, nmax, Qmax))
    for r in res[:8]:
        keep = [(round(float(a), 4), round(float(b), 5)) for a, b in zip(r[3], r[4]) if a > 1e-3]
        print("  %.6f  M = %.4f  K = %s  atoms %s  recheck %.6f" % (r[0], r[1], r[2], keep, recheck(kind, r[3], r[4], r[1], r[2])), flush=True)
