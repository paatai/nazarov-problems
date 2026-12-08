"""Sanity checks (evidence only) for kernel constants used in constructor_A.md.

K(w) = w/|w|^{s+1}.
(1) ||DK(w)||_op = max(1,s)|w|^{-s-1}.
(2) |D^2K(w)[a,b,c]| <= (s+1)(s+6)|w|^{-s-2} for unit a,b,c.
(3) (a-b).(a*pa - b*pb) = 1/2|a-b|^2(pa+pb) + 1/2(|a|^2-|b|^2)(pa-pb).
(4) tr(DK(w) P_k) >= (k-s-1)|w|^{-s-1} for rank-k orthogonal projections P_k.
"""
import numpy as np

rng = np.random.default_rng(0)


def DK(w, s):
    r = np.linalg.norm(w)
    u = w / r
    return r ** (-s - 1) * (np.eye(len(w)) - (s + 1) * np.outer(u, u))


def D2K(w, s):
    d = len(w)
    r = np.linalg.norm(w)
    T = np.zeros((d, d, d))  # T[l,i,j] = d_l d_i K_j
    I = np.eye(d)
    for l in range(d):
        for i in range(d):
            for j in range(d):
                T[l, i, j] = (
                    -(s + 1) * I[i, j] * w[l] * r ** (-s - 3)
                    - (s + 1) * (I[i, l] * w[j] + I[j, l] * w[i]) * r ** (-s - 3)
                    + (s + 1) * (s + 3) * w[i] * w[j] * w[l] * r ** (-s - 5)
                )
    return T


def check():
    worst1 = worst2 = worst4 = 0.0
    for _ in range(300):
        d = int(rng.integers(3, 7))
        s = float(rng.uniform(1.0, d - 1.0))
        w = rng.normal(size=d) * rng.uniform(0.2, 5)
        r = np.linalg.norm(w)
        op = np.linalg.norm(DK(w, s), 2)
        worst1 = max(worst1, abs(op / (max(1, s) * r ** (-s - 1)) - 1))
        T = D2K(w, s)
        for _ in range(20):
            a, b, c = (v / np.linalg.norm(v) for v in rng.normal(size=(3, d)))
            val = np.einsum("lij,l,i,j->", T, a, b, c)
            worst2 = max(worst2, abs(val) / ((s + 1) * (s + 6) * r ** (-s - 2)))
        k = int(rng.integers(1, d + 1))
        Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
        P = Q[:, :k] @ Q[:, :k].T
        lhs = np.trace(DK(w, s) @ P)
        worst4 = min(worst4, lhs - (k - s - 1) * r ** (-s - 1))
    # finite-difference check of D2K
    d, s = 4, 2.3
    w = rng.normal(size=d)
    h = 1e-6
    T = D2K(w, s)
    fd = np.zeros_like(T)
    for l in range(d):
        e = np.zeros(d)
        e[l] = h
        fd[l] = (DK(w + e, s) - DK(w - e, s)) / (2 * h)
    worst3 = 0.0
    for _ in range(1000):
        a, b = rng.normal(size=(2, d))
        pa, pb = rng.uniform(size=2)
        lhs = (a - b) @ (a * pa - b * pb)
        rhs = 0.5 * np.sum((a - b) ** 2) * (pa + pb) + 0.5 * (a @ a - b @ b) * (pa - pb)
        worst3 = max(worst3, abs(lhs - rhs))
    print("(1) max rel. error ||DK|| vs max(1,s)|w|^{-s-1}:", worst1)
    print("(2) max ratio |D2K[a,b,c]| / ((s+1)(s+6)|w|^{-s-2}) (must be <= 1):", worst2)
    print("    finite-difference error of D2K formula:", np.abs(fd - T).max())
    print("(3) max error of bracket identity:", worst3)
    print("(4) min of tr(DK P_k) - (k-s-1)|w|^{-s-1} (must be >= 0):", worst4)


if __name__ == "__main__":
    check()
