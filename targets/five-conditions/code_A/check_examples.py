"""Exact checks of Theorem 2.1 (dyadic log, N1) and Proposition 4.1 (spine block) on truncations,
plus a float test of Lemma 1.1 against the brute-force definition."""
from fractions import Fraction
import numpy as np
from dyadic import evaluate_exact, evaluate, brute_t01


def dyadic_log(N):
    # W = k+1 on R_k = [2^{-k-1},2^{-k}) for k < N-?; on the last cell [0,2^{-N}) use its exact average N+2
    n = 2 ** N
    vals = []
    for i in range(n):
        if i == 0:
            vals.append(Fraction(N + 2))  # average of W over J_N
        else:
            # cell [i/n,(i+1)/n) lies in R_k with 2^{-k-1} <= i/n
            k = 0
            while Fraction(i, n) < Fraction(1, 2 ** (k + 1)):
                k += 1
            vals.append(Fraction(k + 1))
    return vals


def spine_block(N, L, eta):
    eta = Fraction(eta)
    n = 2 ** N
    a = [Fraction(1)]; b = [Fraction(1)]
    for k in range(L):
        a.append(a[-1] / (2 - eta)); b.append(b[-1] * (2 - eta))
    v, w = [], []
    for i in range(n):
        x = Fraction(i, n)
        if x < Fraction(1, 2 ** L):
            v.append(a[L]); w.append(b[L])
        else:
            k = 0
            while x < Fraction(1, 2 ** (k + 1)):
                k += 1
            v.append(a[k] * (3 - 2 * eta) / (2 - eta)); w.append(eta * b[k])
    return v, w


def sups(res):
    return {key: max(max(lv[key]) for lv in res) for key in res[0]}


if __name__ == "__main__":
    print("Theorem 2.1 (dyadic log), exact, truncated at depth N (cell [0,2^-N) replaced by its average):")
    for N in [6, 8, 10]:
        W = dyadic_log(N)
        res = evaluate_exact(W, W)
        s = sups(res)
        # per spine interval J_n = [0,2^-n): index 0 at level n
        row = [(n, float(res[n]["c11"][0]), float(res[n]["c12"][0]), float(res[n]["t01"][0])) for n in range(0, N, 2)]
        print(f" N={N}: sup c11={float(s['c11']):.3f} c12={float(s['c12']):.4f} c13={float(s['c13']):.4f} "
              f"t01={float(s['t01']):.4f} t02={float(s['t02']):.4f}")
        print("   (n, <v><w>, c12(J_n), t01(J_n)):", [(n, round(x, 3), round(y, 4), round(z, 4)) for n, x, y, z in row])
        # predicted c12(J_n) for truncated W: 2^n sum_{k=n}^{N-1} 4(k+2)2^{-k} / (n+2)
        n = 0
        pred = sum(Fraction(4 * (k + 2), 2 ** k) for k in range(0, N)) / 2
        print("   exact c12(J_0) =", res[0]["c12"][0], " predicted (truncated) =", pred)

    print("\nProposition 4.1 (spine block), exact, eta = 1/L, depth N = L+1:")
    for L in [4, 8, 12, 16]:
        v, w = spine_block(L + 1, L, Fraction(1, L))
        res = evaluate_exact(v, w)
        s = sups(res)
        eta = Fraction(1, L)
        pred12 = 8 * (1 - eta) ** 2 * (1 - (1 - eta / 2) ** L) / eta
        print(f" L={L}: c11={float(s['c11']):.4f} c13={float(s['c13']):.4f} t02={float(s['t02']):.4f} | "
              f"c12={float(s['c12']):.4f} (pred {float(pred12):.4f}) t01={float(s['t01']):.4f}")

    print("\nLemma 1.1 float test vs brute force (random weights, N=7):")
    rng = np.random.default_rng(0)
    for trial in range(3):
        v = np.exp(rng.normal(size=128) * 1.5); w = np.exp(rng.normal(size=128) * 1.5)
        b1, b2 = brute_t01(v, w)
        res = evaluate_exact([Fraction(x) for x in v], [Fraction(x) for x in w])
        print("  brute:", round(b1, 10), round(b2, 10), " recursion:", round(float(res[0]['t01'][0]), 10),
              round(float(res[0]['t02'][0]), 10))
