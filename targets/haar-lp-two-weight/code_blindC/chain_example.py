"""Chain example (m = 1): J_k = [0, 2^{-k}), ring R_k = J_k \\ J_{k+1} = right half of J_k (v, w constant on R_k).
<v>_{J_k} = (2 theta)^k, <w>_{J_k} = (2 theta)^{-k/(p-1)}, so <v><w>^{p-1} = 1 on the chain, and v(J_{k+1}) = theta v(J_k).
Constants are evaluated exactly from the ring structure (all sums vanish inside rings), with J ranging over the J_k
(rings and their subintervals have empty sums). Shows: C_B1 bounded, while C_LT, C_M, C_B3 grow as theta -> 1, K -> oo."""
import numpy as np

p = 3.0
pp, r = p / (p - 1), p / (p - 2)


def constants(theta, K):
    lam = 2 * theta
    V = lam ** np.arange(K + 1.0)  # <v>_{J_k}
    W = lam ** (-np.arange(K + 1.0) / (p - 1))
    L = 2.0 ** (-np.arange(K + 1.0))  # |J_k|
    vR = (V[:-1] * L[:-1] - V[1:] * L[1:]) / (L[:-1] / 2)  # value of v on ring R_k
    wR = (W[:-1] * L[:-1] - W[1:] * L[1:]) / (L[:-1] / 2)
    C1 = max(np.max(V * W ** (p - 1)), np.max(vR * wR ** (p - 1)))
    # children of J_k: left = J_{k+1}, right = R_k
    dv = V[1:] - vR
    dw = W[1:] - wR
    beta = 0.25 * dw ** 2 * V[:-1] / W[:-1]
    s3 = dv ** 2
    s5 = np.abs(dv / V[:-1] * dw / W[:-1]) * V[:-1]
    out = dict(C1=C1, CLT=0.0, C3=0.0, C5=0.0, CM=0.0)
    for j in range(K):  # root J_j
        vJ = V[j] * L[j]
        S = np.cumsum(beta[j:])  # for x in R_k (k>=j): sum over J_j..J_k
        S3 = np.cumsum(s3[j:])
        S5 = np.cumsum(s5[j:])
        Mv = np.maximum(np.maximum.accumulate(V[j:K]), vR[j:])
        wring = wR[j:] * L[j + 1:]  # w(R_k)
        wbot = W[K] * L[K]
        X = np.sum(S ** r * wring) + S[-1] ** r * wbot
        X3 = np.sum(S3 ** (pp / 2) * wring) + S3[-1] ** (pp / 2) * wbot
        X5 = np.sum(S5 ** pp * wring) + S5[-1] ** pp * wbot
        XM = np.sum(Mv ** pp * wring) + max(Mv.max(), V[K]) ** pp * wbot
        for key, val in (("CLT", X), ("C3", X3), ("C5", X5), ("CM", XM)):
            out[key] = max(out[key], val / vJ)
    return out


for theta in [0.8, 0.95, 0.99]:
    for K in [10, 40, 160, 320]:
        c = constants(theta, K)
        print(f"theta={theta:5.2f} K={K:4d}: C1={c['C1']:.3f} C3={c['C3']:9.3f} C5={c['C5']:9.3f} CM={c['CM']:9.3f} "
              f"CLT={c['CLT']:9.4f}")
