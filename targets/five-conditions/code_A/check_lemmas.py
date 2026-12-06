"""Sanity checks (float) for Lemma 5.1 and the exact-spine inequalities of constructor_A.md §5.5(a)."""
import numpy as np
from dyadic import evaluate


def per_interval(v, w):
    """Per-J arrays (top-down list over levels) of c11, c12, t01 and K_{v|w}(J)."""
    v = np.asarray(v, float); w = np.asarray(w, float)
    n = v.size; N = n.bit_length() - 1
    A = [None] * (N + 1); B = [None] * (N + 1)
    A[N], B[N] = v, w
    for k in range(N - 1, -1, -1):
        A[k] = 0.5 * (A[k + 1][0::2] + A[k + 1][1::2]); B[k] = 0.5 * (B[k + 1][0::2] + B[k + 1][1::2])
    S2 = np.zeros(n); X = np.zeros(n); T1 = np.zeros(n); KS = np.zeros(n)
    out = []
    for k in range(N - 1, -1, -1):
        size = 2.0 ** (-k); a, b = A[k], B[k]
        dv = A[k + 1][0::2] - A[k + 1][1::2]; dw = B[k + 1][0::2] - B[k + 1][1::2]
        S2 = dw * dw * a * size + S2[0::2] + S2[1::2]
        Xn = np.abs(dv * dw) * size + X[0::2] + X[1::2]
        f = np.abs(dv * dw) / a
        T1 = f * (2 * Xn - f * a * size) + T1[0::2] + T1[1::2]
        KS = (dv / a) ** 2 * b * size + KS[0::2] + KS[1::2]
        X = Xn
        out.append(dict(k=k, c12=S2 / (size * b), t01=T1 / (size * b), K=KS / (size * b), s=a * b))
    return out


rng = np.random.default_rng(0)
worst = 0.0
for trial in range(300):
    N = int(rng.integers(3, 9))
    scale = rng.uniform(0.2, 4.0)
    v = np.exp(scale * rng.standard_normal(2 ** N)); w = np.exp(scale * rng.standard_normal(2 ** N))
    sup = evaluate(v, w)
    K = max(float(np.max(d["K"])) for d in per_interval(v, w))
    bound = 4 * sup["c11"] * (1 + np.sqrt(K)) ** 2
    worst = max(worst, sup["c12"] / bound)
print(f"Lemma 5.1: max over 300 random pairs of C12 / (4Q(1+sqrt K)^2) = {worst:.4f}  (must be <= 1)")

# near-exact spines: jumps only at J_k, |q| = 2 up to w = eps on the rings
worst_a, worst_b = 0.0, 0.0
for trial in range(300):
    N = int(rng.integers(4, 11)); eps = 1e-13
    n = 2 ** N
    v = np.zeros(n); w = np.full(n, eps)
    w[0] = 1.0
    vr = np.exp(rng.uniform(-3, 3, N))      # value of v on ring R_k (k < N), constant there
    for k in range(N):
        lo, hi = n >> (k + 1), n >> k
        v[lo:hi] = vr[k]
    v[0] = np.exp(rng.uniform(-3, 3))
    out = per_interval(v, w)
    Q = evaluate(v, w)["c11"]
    for d in out:
        k = d["k"]
        c12, t01 = d["c12"][0], d["t01"][0]      # J_k = [0, 2^{-k}) is the first interval of level k
        if c12 > 1e-9:
            worst_a = max(worst_a, t01 / (16 * c12))
            worst_b = max(worst_b, c12 / (8 * Q + 12 * t01))
print(f"exact spine: max T01/(16 C12) = {worst_a:.4f}, max C12/(8Q + 12 T01) = {worst_b:.4f}  (both must be <= 1)")
