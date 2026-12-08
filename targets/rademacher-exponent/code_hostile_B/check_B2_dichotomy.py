r"""Toy check of the measure part of Lemma B2 (constructor_B.md, Section 3), on Q = (P atoms) x (Z/K).

For a set E with x = mu(E) and n given: s0 = least shift with Delta_{s0}(E) >= x/(2n) (here Delta_{s0} >= x/(2n)),
tau = s0/n, gamma_n = n^-3, M_n = 8 n^5, grid of N = 2^j intervals of length l = K/N with l in [M_n tau, 2 M_n tau)
when M_n tau <= K, else N = 1 (M = K/tau < M_n).  beta_E = mu(E cap B_{n^-3}).
Claims checked:
  (C)  beta_E <= x/(16n)  =>  mu(W_{n^-3} \ E) >= x/(4n)
  (S)  beta_E >  x/(16n)  =>  mu(W_{x^2} \ E) >= (n^3-1)(beta_E - x^2), and, if x <= 1/(32n) and n >= 6, >= x
  plus the instance of Lemma B1 used in (C) and the bound leak <= x/(8n) when N > 1.
Sets: random mixtures of solid arcs and sparse dust on each fibre, random atom weights.
"""
import numpy as np

rng = np.random.default_rng(7)


def deltas(G, w):
    """Delta_s for all integer shifts s (G: (P,K) bool, w: (P,) weights summing to 1). FFT autocorrelation."""
    F = np.fft.rfft(G.astype(float), axis=1)
    ac = np.fft.irfft(F * np.conj(F), n=G.shape[1], axis=1)
    mG = G.sum(axis=1)
    return (w[:, None] * (mG[:, None] - np.rint(ac))).sum(axis=0) / G.shape[1]


def random_set(P, K, xtarget):
    G = np.zeros((P, K), dtype=bool)
    for p in range(P):
        kind = rng.integers(0, 4)
        budget = int(xtarget * K * rng.uniform(0.3, 1.7))
        if kind in (0, 2):
            k = rng.integers(1, 6)
            for _ in range(k):
                a = rng.integers(0, K)
                L = max(1, budget // k)
                G[p, (a + np.arange(L)) % K] = True
        if kind in (1, 2):
            dens = 10 ** rng.uniform(-4.5, -2)
            span = int(min(K, budget / dens))
            a = rng.integers(0, K)
            idx = (a + rng.choice(span, size=max(1, int(dens * span)), replace=False)) % K
            G[p, idx] = True
        if kind == 3:
            a = rng.integers(0, K)
            G[p, (a + np.arange(max(1, budget // 3))) % K] = True
            dens = 10 ** rng.uniform(-4.5, -2.3)
            span = int(min(K, budget / dens))
            idx = (a + rng.choice(span, size=max(1, int(dens * span)), replace=False)) % K
            G[p, idx] = True
    return G


def check(n, P, K, ntrials):
    gam = n ** -3.0
    Mn = 8 * n ** 5
    stats = dict(C=0, S=0, Ssmall=0, N1=0, viol=0, worstC=np.inf, worstS=np.inf, worstB1=0.0)
    for _ in range(ntrials):
        w = rng.dirichlet(np.ones(P))
        x_t = 10 ** rng.uniform(-3.5, -2.2)
        G = random_set(P, K, x_t)
        x = float((w * G.sum(axis=1)).sum() / K)
        if x == 0:
            continue
        D = deltas(G, w)
        cand = np.nonzero(D[1:K // 2 + 1] >= x / (2 * n))[0]
        if len(cand) == 0:
            continue
        s0 = int(cand[0]) + 1
        tau = s0 / n
        if Mn * tau <= K:
            N = 2 ** int(np.floor(np.log2(K / (Mn * tau))))
        else:
            N = 1
            stats["N1"] += 1
        l = K // N
        M = l / tau
        if N > 1 and not (Mn <= M < 2 * Mn + 1e-9):
            stats["viol"] += 1
        dens = G.reshape(P, N, l).sum(axis=2) / l
        Gc = G.reshape(P, N, l).sum(axis=2) / K

        def W_minus_E(th):
            return float((w[:, None] * np.where(dens >= th, (l / K) - Gc, 0)).sum())

        def E_in_B(th):
            return float((w[:, None] * np.where(dens < th, Gc, 0)).sum())

        betaE = E_in_B(gam)
        leak = (s0 / K) / (gam * l / K) * x if N > 1 else 0.0
        if N > 1 and leak > x / (8 * n) * (1 + 1e-9):
            stats["viol"] += 1
        rhsB1 = W_minus_E(gam) + 2 * betaE + leak
        stats["worstB1"] = max(stats["worstB1"], D[s0] / rhsB1)
        if D[s0] > rhsB1 * (1 + 1e-12):
            stats["viol"] += 1
        if betaE <= x / (16 * n):
            stats["C"] += 1
            g = W_minus_E(gam) / (x / (4 * n))
            stats["worstC"] = min(stats["worstC"], g)
            if g < 1 - 1e-12:
                stats["viol"] += 1
        else:
            stats["S"] += 1
            gs = W_minus_E(x * x)
            if gs < (n ** 3 - 1) * (betaE - x * x) * (1 - 1e-12):
                stats["viol"] += 1
            if x <= 1 / (32 * n):
                stats["Ssmall"] += 1
                stats["worstS"] = min(stats["worstS"], gs / x)
                if n >= 6 and gs < x * (1 - 1e-12):
                    stats["viol"] += 1
    return stats


if __name__ == "__main__":
    for n, P, K, T in [(6, 4, 2 ** 17, 400), (7, 3, 2 ** 18, 200), (3, 4, 2 ** 15, 400)]:
        st = check(n, P, K, T)
        print(f"n={n}, P={P} atoms, K={K} cells, {T} random sets: case C {st['C']}, case S {st['S']} "
              f"(with x<=1/(32n): {st['Ssmall']}), N=1 branch {st['N1']}, violations {st['viol']}, "
              f"min gain/(x/4n) in C = {st['worstC']:.3f}, min gain/x in S = {st['worstS']:.3f}, "
              f"max Delta_s0/RHS(B1) = {st['worstB1']:.3f}")
