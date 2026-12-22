"""Curated by Paata Ivanisvili.

Sanity check (evidence only) for the blind reconstruction A of target beurling-sharp:
 (1) Lemma 1, inequality (1.1), and the averaged form  <v>_E <= (1+log(30/tau)/log(r/2a)) v(x0);
 (2) Theorem 1 (2.1), Theorem 2 and Theorem 5 on level sets of trigonometric polynomials.
Polynomials P(x) = prod_k sin((x-w_k)/2) with 2N complex zeros w_k (so P is in T_N), normalised to sup norm 1.
"""
import numpy as np

rng = np.random.default_rng(20261221)


def logabs(zeros, x):
    x = np.asarray(x, dtype=complex)
    out = np.zeros(x.shape)
    for w in zeros:
        out += np.log(np.abs(np.sin((x - w) / 2)) + 1e-300)
    return out


def random_zeros(N):
    kind = rng.integers(5)
    d = 2 * N
    if kind == 0:
        z = rng.uniform(-np.pi, np.pi, d) + 0j
    elif kind == 1:
        c = rng.uniform(-np.pi, np.pi)
        k = rng.integers(1, d + 1)
        z = np.concatenate([np.full(k, c), rng.uniform(-np.pi, np.pi, d - k)]) + 0j
    elif kind == 2:
        c = rng.uniform(-np.pi, np.pi, 3)
        z = c[rng.integers(0, 3, d)] + 10.0 ** rng.uniform(-4, -0.5) * (rng.normal(size=d) + 1j * rng.normal(size=d))
    elif kind == 3:
        z = rng.uniform(-np.pi, np.pi, d) + 1j * rng.normal(size=d) * 10.0 ** rng.uniform(-3, 0)
    else:
        z = 2 * np.pi * np.arange(d) / d + 0j
        k = rng.integers(1, d // 2 + 1)
        z[:k] = z[:k].mean() + 10.0 ** rng.uniform(-3, 0) * (z[:k] - z[:k].mean())
    return z


def level_components(L, x, s):
    """components (index ranges) of {log|P| < -s} on the cyclic grid; returns list of index arrays"""
    G = L < -s
    if G.all() or not G.any():
        return []
    n = len(x)
    start = int(np.argmin(G))  # a point outside G
    idx = (np.arange(n) + start) % n
    g = G[idx].astype(int)
    d = np.diff(np.concatenate([[0], g, [0]]))
    a = np.where(d == 1)[0]
    b = np.where(d == -1)[0]
    return [idx[i:j] for i, j in zip(a, b)]


def main(trials=1500):
    M = 2 ** 15
    x = -np.pi + 2 * np.pi * (np.arange(M) + 0.5) / M
    dx = 2 * np.pi / M
    worst = {"lemma": -1e9, "thm1": -1e9, "thm2": -1e9, "thm5": -1e9}
    count = dict.fromkeys(worst, 0)
    for _ in range(trials):
        N = int(rng.integers(1, 25))
        z = random_zeros(N)
        L = logabs(z, x)
        L = L - L.max()
        for _ in range(6):
            s = float(rng.uniform(5, 5 + 2 * N))
            Lam = float(s * rng.uniform(1.2, 25))
            ms, ml = (L <= -s).sum() * dx, (L <= -Lam).sum() * dx
            if ml < 6 * dx:
                continue
            # Lemma 1 on components: |P(x0)| = e^{-s} at end points; E = {|P| <= e^{-Lam}} in J; ||P|| = 1
            for J in level_components(L, x, s):
                e = (L[J] <= -Lam).sum()
                if e < 6 or len(J) < 12:
                    continue
                a, tau = len(J) * dx, e / len(J)
                for r in (4 * a, 10 * a, 100 * a, max(4 * a, s / N), max(4 * a, np.sqrt(a))):
                    lhs = Lam + N * r
                    rhs = (s + N * r + 2) * (1 + np.log(30 / tau) / np.log(r / (2 * a)))
                    worst["lemma"] = max(worst["lemma"], lhs / rhs)
                    count["lemma"] += 1
            # Theorem 1
            for eps in (0.1, 0.5, 1.0):
                h = min(1.0, eps * s / N)
                if ms <= h / 4:
                    p1 = Lam / ((1 + eps) * (s + 2))
                    q = np.log(ml) - (np.log(15 * h) + p1 * np.log(2 * ms / h))
                    worst["thm1"] = max(worst["thm1"], q)
                    count["thm1"] += 1
            # Theorem 2
            if Lam >= 17 * s:
                h = min(1.0, s / N)
                q = (ml + min(ml, h) / 8) / ms
                worst["thm2"] = max(worst["thm2"], q)
                count["thm2"] += 1
            # Theorem 5 in the form for one polynomial: log(1/m') >= (1/12) min(Lam/s, Lam/(N sqrt m)) log(1/m)
            if Lam >= 8 * s and ms <= 1 / 30:
                q = (1 / 12) * min(Lam / s, Lam / (N * np.sqrt(ms))) * np.log(1 / ms) / np.log(1 / ml)
                worst["thm5"] = max(worst["thm5"], q)
                count["thm5"] += 1
    print("number of tests:", count)
    print("Lemma 1: max lhs/rhs =", round(worst["lemma"], 4), "(must be <= 1)")
    print("Theorem 1: max log(lhs/rhs) =", round(worst["thm1"], 4), "(must be <= 0)")
    print("Theorem 2: max (mu(Lam)+min(mu(Lam),h)/8)/mu(s) =", round(worst["thm2"], 4), "(must be <= 1)")
    print("Theorem 5: max rhs/lhs =", round(worst["thm5"], 4), "(must be <= 1)")


if __name__ == "__main__":
    main()
