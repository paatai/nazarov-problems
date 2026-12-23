# Curated by Paata Ivanisvili
"""Search for large ratios A2_tailed / (T + T^t) (claim (R), n = 1); evidence only.

Discrete measures w = sum w_i delta_{x_i}, sigma = sum s_i delta_{x_i} on a common set of points (so common atoms occur).
Tests are taken over all intervals [x_i, x_j] and truncations tau = (a, b) from a geometric grid (smooth cut-off chi).
The tailed A_2 constant is computed over intervals I that are hulls of points, plus slightly larger ones.
"""
import sys
import numpy as np


def chi(t):
    u = np.clip(t - 1.0, 0.0, 1.0)
    return u * u * (3 - 2 * u)      # 0 on [0,1], 1 on [2,inf), nondecreasing


def kernel(name, D):
    # D = x - y (matrix), returns array of shape (m, N, N)
    A = np.abs(D)
    with np.errstate(divide="ignore", invalid="ignore"):
        if name == "hilbert":
            K = np.where(A > 0, 1.0 / D, 0.0)[None]
        elif name == "abs":
            K = np.where(A > 0, 1.0 / A, 0.0)[None]
        elif name.startswith("turn"):       # turning direction with speed gamma, odd or even in x-y
            g = float(name[4:].split("_")[0]); odd = name.endswith("odd")
            L = np.log(np.where(A > 0, A, 1.0))
            s = np.sign(D) if odd else 1.0
            K = np.stack([np.where(A > 0, s * np.cos(g * L) / A, 0.0), np.where(A > 0, s * np.sin(g * L) / A, 0.0)])
        else:
            raise ValueError(name)
    return K


def ratio(x, w, s, name, na=14):
    n = len(x)
    D = x[:, None] - x[None, :]
    AD = np.abs(D)
    K = kernel(name, D)
    span = x[-1] - x[0]
    dmin = np.min(AD[AD > 0])
    avals = np.geomspace(dmin / 4, span, na)
    T2 = 0.0; Tt2 = 0.0
    for a in avals:
        with np.errstate(divide="ignore", invalid="ignore"):
            Phi = chi(AD / a)
        for b in (np.inf, span / 2):
            P = Phi if np.isinf(b) else Phi * chi(np.where(AD > 0, b / np.where(AD > 0, AD, 1), 0.0))
            KP = K * P
            # cumulative sums give T 1_[i..j] for all intervals
            Cs = np.concatenate([np.zeros((KP.shape[0], n, 1)), np.cumsum(KP * s[None, None, :], axis=2)], axis=2)
            Cw = np.concatenate([np.zeros((KP.shape[0], 1, n)), np.cumsum(KP * w[None, :, None], axis=1)], axis=1)
            Sg = np.concatenate([[0], np.cumsum(s)]); Wg = np.concatenate([[0], np.cumsum(w)])
            for i in range(n):
                for j in range(i, n):
                    sJ = Sg[j + 1] - Sg[i]; wJ = Wg[j + 1] - Wg[i]
                    if sJ > 0:
                        F = Cs[:, i:j + 1, j + 1] - Cs[:, i:j + 1, i]           # T 1_J at x in J
                        T2 = max(T2, np.sum(w[i:j + 1] * np.sum(F ** 2, 0)) / sJ)
                    if wJ > 0:
                        G = Cw[:, j + 1, i:j + 1] - Cw[:, i, i:j + 1]           # T^t 1_J at y in J
                        Tt2 = max(Tt2, np.sum(s[i:j + 1] * np.sum(G ** 2, 0)) / wJ)
    # tailed A_2 over intervals I = [x_i, x_j] (and degenerate ones with a small length)
    A = 0.0; As = 0.0
    for i in range(n):
        for j in range(i, n):
            L = max(x[j] - x[i], dmin / 10); c = (x[i] + x[j]) / 2
            out = np.ones(n, bool); out[i:j + 1] = False
            wt = 1.0 / (L + np.abs(x - c)) ** 2
            A = max(A, w[i:j + 1].sum() * np.sum((s * wt)[out]))
            As = max(As, s[i:j + 1].sum() * np.sum((w * wt)[out]))
    T = np.sqrt(T2) + np.sqrt(Tt2)
    return (np.sqrt(A) + np.sqrt(As)) / T if T > 0 else (np.inf if A + As > 0 else 0.0)


def main():
    name = sys.argv[1]; n = int(sys.argv[2]); steps = int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    rng = np.random.default_rng(seed)
    best = 0.0; best_cfg = None
    for restart in range(4):
        x = np.sort(np.exp(rng.uniform(-6, 0, n)) * rng.choice([1, 1, -1], n)) if restart % 2 else np.sort(rng.uniform(0, 1, n))
        w = np.exp(rng.normal(0, 3, n)) * (rng.random(n) < 0.7); s = np.exp(rng.normal(0, 3, n)) * (rng.random(n) < 0.7)
        r = ratio(x, w, s, name)
        for it in range(steps):
            x2, w2, s2 = x.copy(), w.copy(), s.copy()
            k = rng.integers(n)
            u = rng.random()
            if u < 0.4:
                w2[k] = w2[k] * np.exp(rng.normal(0, 1)) if w2[k] > 0 else (np.exp(rng.normal(0, 3)) if rng.random() < 0.3 else 0)
                if rng.random() < 0.1: w2[k] = 0.0
            elif u < 0.8:
                s2[k] = s2[k] * np.exp(rng.normal(0, 1)) if s2[k] > 0 else (np.exp(rng.normal(0, 3)) if rng.random() < 0.3 else 0)
                if rng.random() < 0.1: s2[k] = 0.0
            else:
                x2[k] = x2[k] + rng.normal(0, 0.05) * (1 + abs(x2[k])) if rng.random() < 0.5 else x2[rng.integers(n)] + rng.normal(0, 1e-3)
                o = np.argsort(x2); x2, w2, s2 = x2[o], w2[o], s2[o]
                if np.min(np.diff(x2)) < 1e-6:
                    continue
            r2 = ratio(x2, w2, s2, name)
            if np.isfinite(r2) and r2 >= r:
                x, w, s, r = x2, w2, s2, r2
        if r > best:
            best, best_cfg = r, (x.copy(), w.copy(), s.copy())
        print(f"{name} n={n} seed={seed} restart={restart}: ratio={r:.3f}  best={best:.3f}", flush=True)
    x, w, s = best_cfg
    np.set_printoptions(precision=4, suppress=False, linewidth=160)
    print("best config x:", x); print("w:", w); print("sigma:", s)


if __name__ == "__main__":
    main()
