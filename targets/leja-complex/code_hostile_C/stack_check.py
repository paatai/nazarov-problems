"""Hostile audit C: Lemma 2.4 of blind_reconstruction_B.md (stacking), tested on blocks w unrelated to the binary ones.

(a) Step 1: I_1(w^(M)) <= 2 I_1(w^(M-1)) for every truncation.
(b) separation of Y_{L,lam}(w), including the last point y_q.
(c)/(d): (1 - 1/lam)^{L-1} I_1(w)^L <= I_1(Y_{L,lam}(w)) <= (1 + 1/lam)^{L-1} I_1(w)^L, by the exact dynamic program.
    The lower bound is claimed for lam >= 3 only; lam in (1, 3) is probed separately.
(e) Steps 2-3 on random switching sequences of stacks (including sequences that skip whole blocks):
    the factorisation (1.1); rho_0 >= 1; rho_{t_k} >= 1 - 1/lam; internal factors equal the factors of
    R_{n'}(w^(M_k)) for the induced sequence n'; external factors >= lam - 1, and there are N - 1 - M_k of them.
Setting S requires w_1..w_N on the unit circle ("circle", "clustered").  Blocks with |w_t| < 1 ("annulus") are run
as a control, to show where the hypothesis |w_t| = 1 enters.
"""
import math
import numpy as np
from itau_core import log_itau, log_R, stack, min_sep, binary_block

rng = np.random.default_rng(20261221)


def random_block(N, kind):
    if kind == "circle":
        return np.concatenate([[0.0], np.exp(2j * np.pi * rng.random(N))])
    if kind == "annulus":
        return np.concatenate([[0.0], rng.uniform(0.5, 1.0, N) * np.exp(2j * np.pi * rng.random(N))])
    if kind == "clustered":
        th = 2 * np.pi * rng.random() + 0.3 * rng.standard_normal(N)
        return np.concatenate([[0.0], np.exp(1j * th)])
    raise ValueError(kind)


def truncation_logs(w):
    return [log_itau(w[: M + 1]) for M in range(1, len(w))]


def rho_factors(y, n):
    """rho_j = |X_j - y_j| / |y_0 - y_{j+1}|, X_j = y_{n_{l+1}} for n_l <= j < n_{l+1} (identity (1.1))."""
    q = len(y) - 1
    X = np.empty(q, dtype=complex)
    for l in range(len(n) - 1):
        X[n[l]:n[l + 1]] = y[n[l + 1]]
    return np.abs(X - y[:q]) / np.abs(y[0] - y[1:])


def step23_check(w, L, lam, n):
    """Steps 2-3 with the target's definitions: B_k = {s_k..t_k}; mu_k = largest switching point in B_k, else s_k."""
    y, N = stack(w, L, lam)
    rho = rho_factors(y, n)
    S = set(n)
    lw = [0.0] + truncation_logs(w)
    out = {"fact": abs(float(np.sum(np.log(rho))) - log_R(y, n)), "rho0": rho[0], "bnd": np.inf,
           "int": 0.0, "int_lb": np.inf, "ext": np.inf, "count": True, "empty_blocks": 0,
           "mid_lb": np.inf, "block_lb": np.inf}
    for k in range(1, L + 1):
        s_k, t_k = (k - 1) * N + 1, k * N
        if k < L:
            out["bnd"] = min(out["bnd"], rho[t_k])
        inside = [j for j in range(s_k, t_k + 1) if j in S]
        mu = max(inside) if inside else s_k
        M = mu - s_k
        if not inside:
            out["empty_blocks"] += 1
        internal = list(range(s_k, mu))
        external = list(range(mu, t_k))
        out["count"] &= (len(external) == N - 1 - M)
        if external:
            out["ext"] = min(out["ext"], float(np.min(rho[external])))
        log_int = float(np.sum(np.log(rho[internal]))) if internal else 0.0
        if inside:
            nprime = [0] + [j - s_k + 1 for j in inside]
            assert nprime[-1] == M + 1
            out["int"] = max(out["int"], abs(log_int - log_R(w[: M + 2], nprime)))
        out["int_lb"] = min(out["int_lb"], log_int - lw[M + 1])
        blk = float(np.sum(np.log(rho[s_k:t_k])))
        out["mid_lb"] = min(out["mid_lb"], blk - lw[M + 1] - (N - 1 - M) * math.log(lam - 1))
        out["block_lb"] = min(out["block_lb"], blk - lw[N])
    return out


def random_switching(q, N, L):
    """Random switching sequence; each block is skipped entirely with probability 1/3."""
    pts = set([0, q])
    for k in range(1, L + 1):
        if rng.random() < 1 / 3:
            continue
        s_k, t_k = (k - 1) * N + 1, k * N
        dens = rng.random()
        for j in range(s_k, t_k + 1):
            if rng.random() < dens:
                pts.add(j)
    return sorted(pts)


if __name__ == "__main__":
    KINDS_S = ["circle", "clustered"]

    def sigma(w):
        return min_sep(w[1:], len(w) - 2)

    def step1_worst(kinds, trials):
        worst = -np.inf
        for trial in range(trials):
            N = int(rng.integers(2, 13))
            w = random_block(N, kinds[trial % len(kinds)])
            lw = [0.0] + truncation_logs(w)
            worst = max(worst, max(lw[M] - lw[M - 1] - math.log(2) for M in range(1, N + 1)))
        return worst

    print("(a) Step 1: max over truncations of log I_1(w^(M)) - log I_1(w^(M-1)) - log 2 (must be <= 0)")
    print("   Setting S, 600 random blocks, N <= 12: %.3e" % step1_worst(KINDS_S, 600))
    print("   control (|w_t| in [1/2, 1], outside Setting S), 300 blocks: %.3e" % step1_worst(["annulus"], 300))

    print("(b),(c),(d) Setting S blocks, lam in {3, 4, 10}, L <= 5")
    worst_sep, worst_lo, worst_hi = np.inf, np.inf, np.inf
    for trial in range(300):
        N = int(rng.integers(2, 9))
        w = random_block(N, KINDS_S[trial % 2])
        sig = sigma(w)
        lw = log_itau(w)
        for lam in (3.0, 4.0, 10.0):
            for L in range(1, 6):
                y, _ = stack(w, L, lam)
                q = L * N
                dY = lam ** (1 - L) * min(sig, 1 - 1 / lam)
                worst_sep = min(worst_sep, min_sep(y, q) / dY)
                ly = log_itau(y)
                worst_lo = min(worst_lo, ly - ((L - 1) * math.log(1 - 1 / lam) + L * lw))
                worst_hi = min(worst_hi, ((L - 1) * math.log(1 + 1 / lam) + L * lw) - ly)
    print("   min ratio (min separation over all pairs incl. y_q) / Delta_Y = %.6f (>= 1 required)" % worst_sep)
    print("   min log-slack of lower bound (c) = %.3e (>= 0 required)" % worst_lo)
    print("   min log-slack of upper bound (d) = %.3e (>= 0 required)" % worst_hi)

    print("(c') lam < 3, Setting S blocks: does (1 - 1/lam)^{L-1} I_1(w)^L <= I_1(Y) survive?")
    for lam in (1.2, 1.5, 2.0, 2.5, 2.9):
        viol, worst, tot = 0, np.inf, 0
        for trial in range(150):
            N = int(rng.integers(2, 9))
            w = random_block(N, KINDS_S[trial % 2])
            lw = log_itau(w)
            for L in (2, 3, 4):
                y, _ = stack(w, L, lam)
                d = log_itau(y) - ((L - 1) * math.log(1 - 1 / lam) + L * lw)
                worst = min(worst, d)
                viol += d < -1e-9
                tot += 1
        print("   lam = %.1f: violations %d / %d ; worst log-slack %.3f" % (lam, viol, tot, worst))
    worst_bin = np.inf
    for lam in (1.2, 1.5, 2.0, 2.5, 2.9):
        for p in (1, 2, 3, 4):
            w = binary_block(2 ** p)
            for L in (2, 3, 4):
                y, _ = stack(w, L, lam)
                worst_bin = min(worst_bin, log_itau(y) - ((L - 1) * math.log(1 - 1 / lam) + L * p * math.log(2)))
    print("   binary blocks p <= 4, L <= 4, lam in {1.2,...,2.9}: min log-slack %.2e" % worst_bin)

    def run_e(kinds, trials):
        agg = {"fact": 0.0, "rho0": np.inf, "bnd": np.inf, "int": 0.0, "int_lb": np.inf, "ext": np.inf,
               "count": True, "empty_blocks": 0, "mid_lb": np.inf, "block_lb": np.inf}
        nseq = 0
        for trial in range(trials):
            N = int(rng.integers(2, 9))
            w = random_block(N, kinds[trial % len(kinds)])
            for lam in (3.0, 4.5):
                L = int(rng.integers(1, 6))
                for _ in range(5):
                    n = random_switching(L * N, N, L)
                    o = step23_check(w, L, lam, n)
                    nseq += 1
                    agg["fact"] = max(agg["fact"], o["fact"])
                    agg["rho0"] = min(agg["rho0"], o["rho0"])
                    agg["bnd"] = min(agg["bnd"], o["bnd"] / (1 - 1 / lam))
                    agg["int"] = max(agg["int"], o["int"])
                    agg["int_lb"] = min(agg["int_lb"], o["int_lb"])
                    agg["ext"] = min(agg["ext"], o["ext"] / (lam - 1))
                    agg["count"] &= o["count"]
                    agg["empty_blocks"] += o["empty_blocks"]
                    agg["mid_lb"] = min(agg["mid_lb"], o["mid_lb"])
                    agg["block_lb"] = min(agg["block_lb"], o["block_lb"])
        print("   %d switching sequences, %d blocks without switching points" % (nseq, agg["empty_blocks"]))
        print("   factorisation (1.1) error %.2e ; min rho_0 = %.4f ; min rho_{t_k}/(1-1/lam) = %.4f"
              % (agg["fact"], agg["rho0"], agg["bnd"]))
        print("   internal product = R_{n'}(w^(M_k)): max log error %.2e ; min log[internal / I_1(w^(M_k))] = %.2e"
              % (agg["int"], agg["int_lb"]))
        print("   min external/(lam-1) = %.4f ; external count = N-1-M_k always: %s" % (agg["ext"], agg["count"]))
        print("   min log[block / (I_1(w^(M_k)) (lam-1)^(N-1-M_k))] = %.2e ; min log[block / I_1(w)] = %.4f"
              % (agg["mid_lb"], agg["block_lb"]))

    print("(e) Steps 2-3 on random switching sequences, Setting S blocks (lam in {3, 4.5}, L <= 5, N <= 8)")
    run_e(KINDS_S, 400)
    print("(e') the same for control blocks with |w_t| in [1/2, 1] (outside Setting S)")
    run_e(["annulus"], 200)
