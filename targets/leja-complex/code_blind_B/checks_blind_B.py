"""Numerical checks for blind reconstruction B (target leja-complex).

Evidence only: every statement checked here is proved in
targets/leja-complex/blind_reconstruction_B.md.

Notation as in paper/leja-complex/main.tex:
  R_n(y)   = prod_{j<q} |X_j - y_j| / prod_{1<=j<=q} |y_0 - y_j|,
  I_tau(y) = min_n tau^{-m(n)} R_n(y).

Runs in about half a minute, single-threaded; the output is in checks_blind_B.txt.
"""
import itertools
import math
import random
import sys

import mpmath as mp
import numpy as np

ALPHA = (math.sqrt(5.0) - 1.0) / 2.0
LOG2 = math.log(2.0)


# ---------------------------------------------------------------------------
# The quotient I_tau
# ---------------------------------------------------------------------------

def log_I_dp(y, tau=1.0):
    """log I_tau(y) by the exact shortest-path dynamic program.

    tau^{-m} R_n(y) = prod_l tau^{-1} B(n_l, n_{l+1}) with
    B(a,b) = prod_{a<=j<b}|y_b - y_j| / prod_{a<j<=b}|y_0 - y_j|, so
    V(0) = 0, V(b) = min_{a<b} V(a) + log(1/tau) + log B(a,b), log I_tau = V(q).
    """
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    e = np.log(np.abs(y[1:] - y[0]))
    E = np.concatenate(([0.0], np.cumsum(e)))      # E[k] = sum_{1<=j<=k} log|y_0-y_j|
    V = np.empty(q + 1)
    V[0] = 0.0
    lt = -math.log(tau)
    for b in range(1, q + 1):
        d = np.log(np.abs(y[b] - y[:b]))           # d[j] = log|y_b - y_j|, j < b
        S1 = np.cumsum(d[::-1])[::-1]              # S1[a] = sum_{a<=j<b} d[j]
        V[b] = np.min(V[:b] + S1 - (E[b] - E[:b]) + lt)
    return float(V[q])


def log_R_direct(y, n):
    """log R_n(y) straight from the definition (independent of the DP)."""
    q = len(y) - 1
    num = 0.0
    for l in range(len(n) - 1):
        ref = y[n[l + 1]]
        for j in range(n[l], n[l + 1]):
            num += math.log(abs(ref - y[j]))
    den = sum(math.log(abs(y[0] - y[j])) for j in range(1, q + 1))
    return num - den


def log_I_brute(y, tau=1.0):
    """log I_tau(y) by enumerating all 2^{q-1} switching sequences."""
    q = len(y) - 1
    best = math.inf
    for r in range(q):
        for mid in itertools.combinations(range(1, q), r):
            n = (0,) + mid + (q,)
            best = min(best, -(len(n) - 1) * math.log(tau) + log_R_direct(y, n))
    return best


def log_I_brute_mp(y, tau=1):
    """Brute force in multiprecision arithmetic (precision set by the caller)."""
    q = len(y) - 1
    ly = [mp.mpc(z) for z in y]
    den = mp.fsum(mp.log(abs(ly[0] - ly[j])) for j in range(1, q + 1))
    best = None
    for r in range(q):
        for mid in itertools.combinations(range(1, q), r):
            n = (0,) + mid + (q,)
            num = mp.mpf(0)
            for l in range(len(n) - 1):
                for j in range(n[l], n[l + 1]):
                    num += mp.log(abs(ly[n[l + 1]] - ly[j]))
            val = -(len(n) - 1) * mp.log(tau) + num - den
            best = val if best is None or val < best else best
    return best


def log_I_dp_mp(y, tau=1):
    """The dynamic program in multiprecision arithmetic (precision set by the caller)."""
    q = len(y) - 1
    ly = [mp.mpc(z) for z in y]
    V = [mp.mpf(0)]
    for b in range(1, q + 1):
        best = None
        num = mp.mpf(0)
        den = mp.mpf(0)
        for a in range(b - 1, -1, -1):
            num += mp.log(abs(ly[b] - ly[a]))
            den += mp.log(abs(ly[0] - ly[a + 1]))
            val = V[a] - mp.log(tau) + num - den
            best = val if best is None or val < best else best
        V.append(best)
    return V[q]


# ---------------------------------------------------------------------------
# Configurations
# ---------------------------------------------------------------------------

def unit(x):
    """exp(2 pi i x) with x reduced mod 1 first."""
    return np.exp(2j * np.pi * (x % 1.0))


def sudler_config(q, alpha=ALPHA):
    """Proposition prop:sudler: y_0 = 0, y_j = e^{2 pi i (j-1) alpha}, 1 <= j <= q."""
    return np.concatenate(([0j], [unit((j - 1) * alpha) for j in range(1, q + 1)]))


def radical_inverse2(k):
    """Binary radical inverse: k = sum b_i 2^i  ->  sum b_i 2^{-i-1}."""
    x, f = 0.0, 0.5
    while k:
        if k & 1:
            x += f
        k >>= 1
        f *= 0.5
    return x


def binary_points(N):
    """v_0, ..., v_{N-1} with v_k = exp(2 pi i phi_2(k)) (van der Corput order)."""
    return np.array([unit(radical_inverse2(k)) for k in range(N)])


def binary_config(q):
    """y_0 = 0, y_j = v_{j-1}, 1 <= j <= q."""
    return np.concatenate(([0j], binary_points(q)))


def stack(w, L, lam):
    """Stacked configuration: y_0 = 0, block k (1 <= k <= L) = lam^{k-L} * (w_1, ..., w_N)."""
    w = np.asarray(w, dtype=complex)
    assert w[0] == 0 and np.allclose(np.abs(w[1:]), 1.0)
    blocks = [lam ** (k - L) * w[1:] for k in range(1, L + 1)]
    return np.concatenate([np.array([0j])] + blocks)


def popcount(k):
    return bin(k).count("1")


def f_alpha_log(Nmax, alpha=ALPHA):
    """log f_alpha(N), 0 <= N <= Nmax, by the recursion of Remark rem:golden-num."""
    d = np.arange(1, Nmax + 1)
    logP = np.concatenate(([0.0], np.cumsum(np.log(np.abs(2 * np.sin(np.pi * ((d * alpha) % 1.0)))))))
    f = np.empty(Nmax + 1)
    f[0] = 0.0
    for N in range(1, Nmax + 1):
        ells = np.arange(1, N + 1)
        f[N] = np.min(f[N - ells] + logP[ells])
    return f


def sep_data(y, chunk=512):
    """(D*, Delta*) = (max_{i>=1}|y_i - y_0|, min_{0<=i<j<=q-1}|y_i - y_j|)."""
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    Dstar = float(np.max(np.abs(y[1:] - y[0])))
    P = y[:q]
    best = math.inf
    for s in range(0, q, chunk):
        A = P[s:s + chunk]
        M = np.abs(A[:, None] - P[None, :])
        idx = np.arange(s, s + len(A))
        M[np.arange(len(A)), idx] = np.inf      # ignore i == j
        best = min(best, float(M.min()))
    return Dstar, best


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

def check_dp_vs_brute(out):
    rng = random.Random(20261220)
    worst = 0.0
    cases = 0
    configs = []
    for q in range(1, 13):
        for _ in range(12):
            pts = []
            while len(pts) < q + 1:
                z = complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
                if abs(z) <= 1 and all(abs(z - p) > 1e-3 for p in pts):
                    pts.append(z)
            configs.append(("random disc", pts))
        configs.append(("Sudler", list(sudler_config(q))))
        configs.append(("binary", list(binary_config(q))))
    for N, L in [(2, 3), (3, 3), (4, 3), (2, 6), (6, 2), (3, 4)]:
        for w in (sudler_config(N), binary_config(N)):
            for lam in (3.0, 5.0):
                configs.append(("stacked", list(stack(w, L, lam))))
    for name, y in configs:
        for tau in (1.0, 0.7, 0.3):
            a = log_I_dp(y, tau)
            b = log_I_brute(y, tau)
            worst = max(worst, abs(a - b))
            cases += 1
    out.append(f"[A] DP vs brute force (float64): {cases} cases (q <= 12, tau in {{1, 0.7, 0.3}}), "
               f"max |log I_dp - log I_brute| = {worst:.2e}")
    mp.mp.dps = 50
    worst_mp = mp.mpf(0)
    for y in (sudler_config(9), binary_config(10), stack(binary_config(4), 3, 3.0), stack(sudler_config(3), 3, 3.0)):
        for tau in (1, mp.mpf("0.6")):
            worst_mp = max(worst_mp, abs(log_I_dp_mp(list(y), tau) - log_I_brute_mp(list(y), tau)))
    out.append(f"[A'] DP vs brute force in 50-digit arithmetic on 4 configurations x 2 values of tau: "
               f"max difference = {mp.nstr(worst_mp, 3)}")
    return worst < 1e-10


def check_sudler(out):
    Q = 400
    f = f_alpha_log(Q)
    worst = 0.0
    for q in range(1, Q + 1, 7):
        worst = max(worst, abs(log_I_dp(sudler_config(q)) - f[q - 1]))
    out.append(f"[B] Proposition prop:sudler: max |log I_1(Sudler_q) - log f_alpha(q-1)| over q = 1, 8, ..., 400: {worst:.2e}")
    return worst < 1e-8


def check_binary(out):
    worst = 0.0
    for q in range(1, 1025):
        worst = max(worst, abs(log_I_dp(binary_config(q)) - popcount(q - 1) * LOG2))
    out.append(f"[C] Binary block: max |log I_1(0, v_0..v_(q-1)) - s(q-1) log 2| over 1 <= q <= 1024: {worst:.2e}")
    # Leja property on T and the values 2^{s(k)}
    v = binary_points(257)
    grid = unit(np.arange(2 ** 16) / 2 ** 16 + 0.5 / 2 ** 17)   # avoids the nodes
    worst_val, worst_max = 0.0, -math.inf
    for k in range(0, 257):
        val = np.sum(np.log(np.abs(v[k] - v[:k])))
        worst_val = max(worst_val, abs(val - popcount(k) * LOG2))
        gmax = np.max(np.sum(np.log(np.abs(grid[:, None] - v[None, :k])), axis=1)) if k > 0 else 0.0
        worst_max = max(worst_max, gmax - popcount(k) * LOG2)
    out.append(f"[C'] Leja values on T: max_k<=256 |log prod_(j<k)|v_k - v_j| - s(k) log 2| = {worst_val:.2e}; "
               f"max_k (log max_grid |omega_k| - s(k) log 2) = {worst_max:.2e} (<= 0 expected)")
    return worst < 1e-9 and worst_val < 1e-9 and worst_max < 1e-9


def check_stacking(out):
    rng = random.Random(7)
    blocks = []
    for N in range(2, 26):
        blocks.append((f"Sudler N={N}", sudler_config(N)))
    for p in range(1, 6):
        blocks.append((f"binary N={2 ** p}", binary_config(2 ** p)))
    for N in range(2, 16):
        ang = rng.sample(range(10 ** 6), N)
        blocks.append((f"random N={N}", np.concatenate(([0j], [unit(a / 10 ** 6) for a in ang]))))
    min_low, min_up, n = math.inf, math.inf, 0
    sep_ok = True
    for name, w in blocks:
        N = len(w) - 1
        lw = log_I_dp(w)
        for lam in (3.0, 4.0, 10.0):
            for L in range(1, 7):
                Y = stack(w, L, lam)
                lY = log_I_dp(Y)
                low = (L - 1) * math.log(1 - 1 / lam) + L * lw
                up = (L - 1) * math.log(1 + 1 / lam) + L * lw
                min_low = min(min_low, lY - low)
                min_up = min(min_up, up - lY)
                n += 1
                Dst, Dlt = sep_data(Y)
                W = w[1:]
                sigma = float(np.min(np.abs(W[:, None] - W[None, :]) + np.diag(np.full(N, np.inf))))
                Delta = lam ** (1 - L) * min(sigma, 2.0 / 3.0)
                if not (Dst <= 1 + 1e-12 and Dlt >= Delta * (1 - 1e-12)):
                    sep_ok = False
    out.append(f"[D] Stacking lemma on {n} cases (Sudler, binary and random circle blocks; lambda in {{3,4,10}}; L <= 6):")
    out.append(f"    min [log I_1(Y) - lower bound] = {min_low:.3e} (>= 0 expected)")
    out.append(f"    min [upper bound - log I_1(Y)] = {min_up:.3e} (>= 0 expected)")
    out.append(f"    separation hypothesis with D = 1, Delta = lambda^(1-L) min(sigma(w), 2/3): {'holds in all cases' if sep_ok else 'FAILS'}")
    return min_low > -1e-9 and min_up > -1e-9 and sep_ok


def check_binary_stack_exact(out):
    """Corollary 3.2: I_1(Y) = (2/3)^(L-1) 2^(pL) for the binary block N = 2^p and lambda = 3."""
    worst = 0.0
    for p in range(1, 7):
        for L in range(1, 7):
            Y = stack(binary_config(2 ** p), L, 3.0)
            worst = max(worst, abs(log_I_dp(Y) - ((L - 1) * math.log(2.0 / 3.0) + p * L * LOG2)))
    out.append(f"[D'] Binary stacks, lambda = 3: max |log I_1(Y) - log[(2/3)^(L-1) 2^(pL)]| over p, L <= 6: {worst:.2e}")
    return worst < 1e-9


def check_tau(out):
    worst = math.inf
    for y in (stack(binary_config(8), 3, 3.0), stack(sudler_config(13), 3, 3.0)):
        l1 = log_I_dp(y)
        for tau in (0.9, 0.5, 0.1):
            worst = min(worst, log_I_dp(y, tau) - l1)
    out.append(f"[E] I_tau >= I_1: min (log I_tau - log I_1) over 2 stacked configurations, tau in {{0.9, 0.5, 0.1}}: {worst:.3e}")
    return worst >= -1e-12


def table_R2(out):
    """Theorem 4.1; the last column is computed for p <= 7 only, to keep the run short."""
    out.append("[F] R2 along Y_p = stack(binary block with N = 2^p, L = p, lambda = 3):")
    out.append("    p      q   log I_1(Y)  proven lower  log(D*/Delta*)  log I_1/(log(D*/Delta*))^2   I_(1/2)/I_1")
    worst_canon = 0.0
    for p in range(1, 10):
        N = 2 ** p
        Y = stack(binary_config(N), p, 3.0)
        lI = log_I_dp(Y)
        Dst, Dlt = sep_data(Y)
        lQ = math.log(Dst / Dlt)
        if p >= 2:
            canon = (p - 1) * math.log(3.0) - math.log(min(1.0, 2.0 * math.sin(math.pi / N)))
            worst_canon = max(worst_canon, abs(lQ - canon))
        lower = p * p * LOG2 - (p - 1) * math.log(1.5)
        half = f"{math.exp(log_I_dp(Y, 0.5) - lI):9.3g}" if p <= 7 else f"{'-':>9s}"
        ratio = f"{lI / lQ ** 2:27.4f}" if lQ > 0 else f"{'(D*/Delta* = 1)':>27s}"
        out.append(f"    {p:<2d} {len(Y) - 1:6d}  {lI:10.4f}  {lower:12.4f}  {lQ:14.4f}  {ratio}   {half}")
    out.append(f"    max over 2 <= p <= 9 of |log(D*/Delta*) - log(3^(p-1) / min(1, 2 sin(pi 2^-p)))| = {worst_canon:.2e}")


def table_sudler_stack(out):
    out.append("[G] Golden Sudler blocks (evidence for the (H)-route): Y = stack(Sudler_N, L = m, lambda = 3), N = F_m:")
    out.append("    m     N      q   log f_alpha(N-1)   log I_1(Y)   L*log f_alpha(N-1)   log(D*/Delta*)")
    F = [1, 2]
    while len(F) < 12:
        F.append(F[-1] + F[-2])
    f = f_alpha_log(F[10])
    for m in range(2, 10):
        N = F[m - 1]
        Y = stack(sudler_config(N), m, 3.0)
        lI = log_I_dp(Y)
        Dst, Dlt = sep_data(Y)
        out.append(f"    {m:<2d} {N:5d} {len(Y) - 1:6d}   {f[N - 1]:16.4f}   {lI:10.4f}   {m * f[N - 1]:18.4f}   {math.log(Dst / Dlt):14.4f}")


def main():
    out = []
    ok = True
    ok &= check_dp_vs_brute(out)
    ok &= check_sudler(out)
    ok &= check_binary(out)
    ok &= check_stacking(out)
    ok &= check_binary_stack_exact(out)
    ok &= check_tau(out)
    table_R2(out)
    table_sudler_stack(out)
    out.append("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
    print("\n".join(out))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
