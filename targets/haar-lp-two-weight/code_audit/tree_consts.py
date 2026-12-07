"""Auditor's independent evaluator (evidence only).

Weights v, w on [0,1) constant on the 2^n dyadic leaves. For every dyadic J in [0,1) we compute the ratios
  B1: <v>_I <w>_I^{p-1}                                   (sup over I)
  B2: int_J (sum_{I<=J} |D_I w|^2 chi_I)^{p/2} v / w(J)
  B3: int_J (sum_{I<=J} |D_I v|^2 chi_I)^{p'/2} w / v(J)
  B4: int_J (sum_{I<=J} |p_I q_I| <w>_I chi_I)^p v / w(J)
  B5: int_J (sum_{I<=J} |p_I q_I| <v>_I chi_I)^{p'} w / v(J)
  LT: int_J (sum_{I<=J} (1/4)|D_I w|^2 <v>_I/<w>_I chi_I)^{r'} w / v(J),   r' = p/(p-2)
  MQ: int_J (sup_{I<=J, I ni x} <v>_I <w>_I)^{r'} w / v(J)
and take sup over J. D_I f = <f>_{I-} - <f>_{I+}, p_I = D_I v/<v>_I, q_I = D_I w/<w>_I.
MQ is the testing constant of the maximal operator psi -> sup_Q <w>_Q <psi v>_Q 1_Q, L^{r'}(v) -> L^{r'}(w);
by duality + Sawyer's argument, [w,v]_{p,p}^2 is comparable (constants depending on p) to MQ^{1/r'} (audit report, §5).
Homogeneity: B1,B2,B4 ~ L, B3,B5 ~ L^{p'-1}, LT, MQ ~ L^{2/(p-2)}, where L = lambda*mu^{p-1} for (lambda v, mu w).
Normalized ratios returned: rho_LT = LT^{(p-2)/2} / K, rho_MQ = MQ^{(p-2)/2} / K with
K = max(B1, B2, B3^{p-1}, B4, B5^{p-1}), and rho'_LT = LT^{(p-2)/2} / max(B1, B3^{p-1}) (conjecture M2').
"""
import numpy as np


def level_avgs(x):
    """List A[l] of averages over dyadic intervals at level l = 0..n (A[n] = leaves)."""
    n = int(np.log2(len(x)))
    A = [None] * (n + 1)
    A[n] = np.asarray(x, dtype=float)
    for l in range(n - 1, -1, -1):
        A[l] = 0.5 * (A[l + 1][0::2] + A[l + 1][1::2])
    return A


def expand(a, l, n):
    """Value of a level-l array at each leaf."""
    return np.repeat(a, 2 ** (n - l))


def consts(v, w, p, Jlevels=None):
    v = np.asarray(v, float)
    w = np.asarray(w, float)
    n = int(np.log2(len(v)))
    pp = p / (p - 1.0)
    rp = p / (p - 2.0) if p > 2 else None
    AV, AW = level_avgs(v), level_avgs(w)
    # per-level summands at each leaf (levels 0..n-1 carry jumps)
    s2 = np.zeros((n, 2 ** n))
    s3 = np.zeros((n, 2 ** n))
    s4 = np.zeros((n, 2 ** n))
    s5 = np.zeros((n, 2 ** n))
    slt = np.zeros((n, 2 ** n))
    mq = np.zeros((n + 1, 2 ** n))
    b1 = 0.0
    for l in range(n + 1):
        b1 = max(b1, float(np.max(AV[l] * AW[l] ** (p - 1))))
        if rp is not None:
            mq[l] = expand((AV[l] * AW[l]), l, n)
        if l == n:
            break
        dv = AV[l + 1][0::2] - AV[l + 1][1::2]
        dw = AW[l + 1][0::2] - AW[l + 1][1::2]
        pq = np.abs(dv * dw) / (AV[l] * AW[l])
        s2[l] = expand(dw ** 2, l, n)
        s3[l] = expand(dv ** 2, l, n)
        s4[l] = expand(pq * AW[l], l, n)
        s5[l] = expand(pq * AV[l], l, n)
        slt[l] = expand(0.25 * dw ** 2 * AV[l] / AW[l], l, n)
    # reverse cumulative sums over levels: C[j] = sum_{l>=j} s[l]
    def rcum(s):
        return np.cumsum(s[::-1], axis=0)[::-1]
    c2, c3, c4, c5, clt = rcum(s2), rcum(s3), rcum(s4), rcum(s5), rcum(slt)
    cmq = np.maximum.accumulate(mq[::-1], axis=0)[::-1] if rp is not None else None
    h = 2.0 ** (-n)
    out = {"B1": b1, "B2": 0.0, "B3": 0.0, "B4": 0.0, "B5": 0.0, "LT": 0.0, "MQ": 0.0}
    arg = {}
    levels = range(n + 1) if Jlevels is None else Jlevels
    for j in levels:
        m = 2 ** (n - j)  # leaves per J at level j
        vJ = (v * h).reshape(-1, m).sum(1)
        wJ = (w * h).reshape(-1, m).sum(1)
        if j < n:
            terms = {
                "B2": ((c2[j] ** (p / 2) * v * h).reshape(-1, m).sum(1) / wJ),
                "B3": ((c3[j] ** (pp / 2) * w * h).reshape(-1, m).sum(1) / vJ),
                "B4": ((c4[j] ** p * v * h).reshape(-1, m).sum(1) / wJ),
                "B5": ((c5[j] ** pp * w * h).reshape(-1, m).sum(1) / vJ),
            }
            if rp is not None:
                terms["LT"] = (clt[j] ** rp * w * h).reshape(-1, m).sum(1) / vJ
        else:
            terms = {}
        if rp is not None:
            terms["MQ"] = (cmq[j] ** rp * w * h).reshape(-1, m).sum(1) / vJ
        for k, t in terms.items():
            i = int(np.argmax(t))
            if t[i] > out[k]:
                out[k] = float(t[i])
                arg[k] = (j, i)
    if rp is not None:
        K = max(out["B1"], out["B2"], out["B3"] ** (p - 1), out["B4"], out["B5"] ** (p - 1))
        K3 = max(out["B1"], out["B3"] ** (p - 1))
        out["rho_LT"] = out["LT"] ** ((p - 2) / 2) / K
        out["rho_MQ"] = out["MQ"] ** ((p - 2) / 2) / K
        out["rho3_LT"] = out["LT"] ** ((p - 2) / 2) / K3
        out["K"] = K
    out["arg"] = arg
    return out


def spine_leaves(N, p, alpha, eta=1.0, theta=None):
    """C10 spine as leaf values at depth N: rings R_k=[2^-k-1,2^-k) for k<N, bottom J_N."""
    if theta is None:
        theta = alpha ** (-1.0 / (p - 1))
    n = N
    v = np.zeros(2 ** n)
    w = np.zeros(2 ** n)
    for k in range(N):
        a, b = 2 ** (n - k - 1), 2 ** (n - k)  # leaf index range of R_k in [0,1)
        v[a:b] = eta * alpha ** k * (2 - alpha)
        w[a:b] = theta ** k * (2 - theta)
    v[0] = eta * alpha ** N
    w[0] = theta ** N
    return v, w


if __name__ == "__main__":
    import sys
    p = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    for alpha in (2.0, 1.9, 1.5):
        print(f"spine p={p} alpha={alpha}")
        for N in (6, 8, 10, 12, 14, 16):
            v, w = spine_leaves(N, p, alpha)
            if alpha == 2.0:
                v = v + 1e-300  # keep averages positive; ring v is 0 in the model
            r = consts(v, w, p)
            print(f"  N={N:3d} B1={r['B1']:.3g} B2={r['B2']:.4g} B3={r['B3']:.4g} B4={r['B4']:.4g} "
                  f"B5={r['B5']:.4g} LT={r['LT']:.4g} MQ={r['MQ']:.4g} rhoLT={r['rho_LT']:.3g} rhoMQ={r['rho_MQ']:.3g}")
