# Curated by Paata Ivanisvili
# sup of V = int |Re alpha conj(beta)| over unit alpha, beta with given finite spectra (||alpha - w beta||^2 = 2-2V for w = sign).
# Alternating maximisation: w = sign Re(alpha conj beta), then (alpha,beta) = top singular pair of P_2 w P_1. V never decreases.
import sys, random
import numpy as np

M = 4096
x = np.arange(M) / M
rng = np.random.default_rng(3)


def basis(S):
    return np.exp(2j * np.pi * np.outer(x, np.array(S)))          # M x |S|


def best(S1, S2, starts=6, it=60, init=None):
    B1, B2 = basis(S1), basis(S2)
    top = (-1, None, None)
    for s in range(starts):
        if s == 0 and init is not None:
            a = np.array([init[0].get(k, 0) for k in S1], complex); b = np.array([init[1].get(k, 0) for k in S2], complex)
            a = a + 1e-3 * (rng.normal(size=len(S1)) + 1j * rng.normal(size=len(S1)))
            b = b + 1e-3 * (rng.normal(size=len(S2)) + 1j * rng.normal(size=len(S2)))
        else:
            a = rng.normal(size=len(S1)) + 1j * rng.normal(size=len(S1))
            b = rng.normal(size=len(S2)) + 1j * rng.normal(size=len(S2))
        a /= np.linalg.norm(a); b /= np.linalg.norm(b)
        old = -1
        for _ in range(it):
            f, g = B1 @ a, B2 @ b
            w = np.sign((f * g.conj()).real); w[w == 0] = 1
            T = B2.conj().T @ (w[:, None] * B1) / M                # matrix of P_2 w P_1
            U, sv, Vh = np.linalg.svd(T, full_matrices=False)
            a, b = Vh[0].conj(), U[:, 0]
            if sv[0] - old < 1e-9:
                break
            old = sv[0]
        f, g = B1 @ a, B2 @ b
        V = np.mean(np.abs((f * g.conj()).real))
        if V > top[0]:
            top = (V, dict(zip(S1, a)), dict(zip(S2, b)))
    return top


def is_Bh(S, h):
    import itertools
    seen = set()
    for t in itertools.combinations_with_replacement(sorted(S), h):
        s = sum(t)
        if s in seen:
            return False
        seen.add(s)
    return True


def greedy(S1, S2, h1, h2, box, steps, tag, trials=40):
    V, a, b = best(S1, S2, starts=8)
    print(tag, "start", S1, S2, round(V, 5), flush=True)
    for st in range(steps):
        cand = []
        for _ in range(trials):
            y = random.randint(-box, box)
            if y in S1 or y in S2:
                continue
            side = random.random() < 0.5
            T1 = sorted(S1 + [y]) if side else S1
            T2 = S2 if side else sorted(S2 + [y])
            if (side and not is_Bh(T1, h1)) or ((not side) and not is_Bh(T2, h2)):
                continue
            r = best(T1, T2, starts=1, it=25, init=(a, b))
            cand.append((r[0], T1, T2, r[1], r[2]))
        if not cand:
            break
        c = max(cand, key=lambda z: z[0])
        if c[0] <= V + 1e-7:
            continue
        V, S1, S2, a, b = c
    V, a, b = best(S1, S2, starts=4, it=200, init=(a, b))
    m = max(max(abs(z) for z in a.values()), max(abs(z) for z in b.values()))
    print(tag, "end  ", S1, S2, "V=%.5f  ||alpha-w beta||=%.4f  max coeff=%.3f" % (V, np.sqrt(2 - 2 * V), m), flush=True)
    return V


if __name__ == "__main__":
    random.seed(11)
    greedy([0, 2], [1, 3], 2, 2, 40, 14, "Z_1 x Z_1:")
    greedy([0, 2], [1, 3], 4, 2, 40, 14, "B_4 x B_2:")
    for t in range(3):
        S1 = [0, random.randint(1, 9)]; S2 = [y for y in (random.randint(-9, 9), random.randint(-9, 9)) if y not in S1]
        S2 = sorted(set(S2)) or [77]
        greedy(S1, S2, 4, 2, 30, 14, "B_4 x B_2 random start:")
