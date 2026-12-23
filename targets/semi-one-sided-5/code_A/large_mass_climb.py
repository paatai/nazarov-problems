# Curated by Paata Ivanisvili
# Hill climbing at large masses (the region where inequality (S) was found to fail), for mu = M*mubar, mubar = J atoms:
#   X:  log cost_mu(K) - log D(M,n)               (Conjecture X: <= 0)
#   Y:  max_{1<=i<=n} |alpha_i| / E_i(M)          (term-wise version: <= 1; alpha_i = <1/delta, e_i>, e_i = Gram-Schmidt of C_0, C_{k_1}, ...)
#   UP: (U-1) * min_{k in K} log(cost(K)^2/cost(K minus k)^2)
# Double precision during the climb; the best results are recomputed with 600-bit ball arithmetic (X and UP) at the end.
# Usage: large_mass_climb.py X|Y|UP seconds seed Mmin Mmax nmax Qmax
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat, logcost_np
from random_test import logD
from ode_test import Ecoef
from s_up_climb import quantities
from termwise import flow

def obj(kind, w, x, M, K):
    try:
        if kind == "X": return logcost_np(delta_np(M * mu_hat(w, x, K[-1]), K[-1]), K) - logD(M, len(K))
        if kind == "Y":
            al, _, _ = flow(w, x, M, K); E = Ecoef(M, len(K)); r = np.abs(al[1:]) / E[1:]; return float(np.max(r)) if np.all(np.isfinite(r)) else -1.0
        c, U, mlr = quantities(w, x, M, K, True); return (U - 1) * mlr if c < 1e20 else -1.0
    except (np.linalg.LinAlgError, ValueError, OverflowError, ZeroDivisionError, FloatingPointError):
        return -1e9

def recheck(kind, w, x, M, K):
    from flint import ctx, acb, arb
    from model import log_coeffs, delta_from_log, gram, Head
    from recheck import minimizer_hp
    ctx.prec = 600; atoms = [(float(M * a), float(b)) for a, b in zip(w, x)]; Q = max(K)
    d = delta_from_log(log_coeffs(Q, atoms=atoms), Q); G = gram(d, Q)
    def lc(KK):
        H = Head(d, G)
        for k in KK: H.add(k)
        return H.logcost() if KK else 0.0
    if kind == "X": return lc(K) - logD(M, len(K))
    if kind == "UP":
        c2, I = minimizer_hp(atoms, K); base = lc(K); return (I / c2 - 1) * min(2 * (base - lc([j for j in K if j != k])) for k in K)
    return float("nan")

if __name__ == "__main__":
    kind, T, seed, Mmin, Mmax, nmax, Qmax = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
    rng = np.random.default_rng(seed); t0 = time.time(); res = []
    while time.time() - t0 < T:
        n = int(rng.integers(1, nmax + 1)); J = int(rng.integers(1, 9)); M = float(np.exp(rng.uniform(math.log(Mmin), math.log(Mmax))))
        st = rng.integers(0, 4)
        if st == 0: K = list(range(1, n + 1))
        elif st == 1: g = int(rng.integers(1, 7)); K = [g * k for k in range(1, n + 1)]
        elif st == 2: s = int(rng.integers(1, 4)); a = [int(round(rng.uniform(1, 6) * 2.2 ** i)) for i in range(n)]; K = sorted({b + j for b in a for j in range(s)})[:n]
        else: K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist())
        if len(K) < n or K[-1] > 200: continue
        w = rng.dirichlet(np.ones(J) * rng.choice([0.4, 1.0])); x = rng.uniform(0, 1, J); cur = obj(kind, w, x, M, K); step = 0.25
        for it in range(140):
            w2, x2, M2, K2 = w.copy(), x.copy(), M, list(K); u = rng.random()
            if u < 0.35: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
            elif u < 0.6: w2 = w * np.exp(step * 2 * rng.standard_normal(J)); w2 /= w2.sum()
            elif u < 0.75: M2 = min(Mmax, max(Mmin, M * math.exp(step * rng.standard_normal())))
            else:
                i = int(rng.integers(0, n)); k2 = int(rng.integers(1, Qmax + 1))
                if k2 in K2: continue
                K2[i] = k2; K2.sort()
            v = obj(kind, w2, x2, M2, K2)
            if v > cur: w, x, M, K, cur = w2, x2, M2, K2, v
            elif it % 20 == 19: step *= 0.75
        res.append((cur, M, K, w, x))
    res.sort(key=lambda r: -r[0])
    print("%s: %d climbs (seed %d, %.0f s, %g <= M <= %g, n <= %d, positions <= %d). Largest values (last column: 600-bit recheck):" % (kind, len(res), seed, time.time() - t0, Mmin, Mmax, nmax, Qmax))
    for r in res[:8]:
        try: hp = recheck(kind, r[3], r[4], r[1], r[2])
        except Exception as e: hp = float("nan")
        keep = [(round(float(a), 4), round(float(b), 5)) for a, b in zip(r[3], r[4]) if a > 1e-3]
        print("  %+.6f  M = %.4f  K = %s  atoms (weight, position) %s  recheck %+.6f" % (r[0], r[1], r[2], keep, hp), flush=True)
