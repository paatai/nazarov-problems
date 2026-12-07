"""Norms of positive Lerner sparse operators L_S (x) I_2 on the Treil--Volberg weight.

TV weight (Adv. Nonlinear Stud. 25 (2025), Sec. 4): chain I^k=[1-2^-k,1), W(x)=T W(2x-1) T on I^0_+,
T=diag(c,1), c=sqrt(2Q/(Q+1)); on I^0_-: W constant on its two children, <W>=Id, <W^-1>=Id+M,
M=[[1,sqrt Q],[sqrt Q,Q]].  All averages are exact for the infinite weight:
  <W>_{I^k}=T^k W0 T^k,  <V>_{I^k}=T^-k V0 T^-k  (and similarly on I^k_-, I^k_{-+-}).

||L_S||^2_{L^2(W)} = rho(G_W G_V), (G_W)_{IJ}=|I cap J| <W>_{I cap J}/sqrt(|I||J|)  (constructor_A, Prop. 1).
We use the block similarity D_I=T^{k(I)} so that all blocks stay bounded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import numpy as np
import scipy.linalg as sla


def tv_data(Q):
    c = np.sqrt(2 * Q / (Q + 1))
    M = np.array([[1.0, np.sqrt(Q)], [np.sqrt(Q), Q]])
    v = np.eye(2) + M
    # Lemma l:stop (DPTV Lemma 3.4): X=I+D, Y=I-D, D^2=I-v^{-1}
    D2 = np.eye(2) - np.linalg.inv(v)
    ev, U = np.linalg.eigh(D2)
    D = U @ np.diag(np.sqrt(np.maximum(ev, 0))) @ U.T
    X, Y = np.eye(2) + D, np.eye(2) - D
    Wm, Vm = np.eye(2), v  # averages on I^0_-
    # <W>_{I^0} = sum_j 2^{-j-1} T^{2j}  = diag((Q+1)/2, 1)
    W0 = np.diag([(Q + 1) / 2, 1.0])
    # <V>_{I^0} = sum_j 2^{-j-1} T^{-j} v T^{-j}
    a = 0.5 / (1 - 1 / (2 * c * c))
    b = 0.5 / (1 - 1 / (2 * c))
    V0 = np.array([[v[0, 0] * a, v[0, 1] * b], [v[1, 0] * b, v[1, 1] * 1.0]])
    return dict(c=c, T=np.diag([c, 1.0]), W={'ch': W0, 'm': Wm, 'mm': X, 'mp': Y},
                V={'ch': V0, 'm': Vm, 'mm': np.linalg.inv(X), 'mp': np.linalg.inv(Y)})


def a2_tv(Q):
    d = tv_data(Q)
    out = []
    for t in ('ch', 'm', 'mm', 'mp'):
        w, v = d['W'][t], d['V'][t]
        ew, Uw = np.linalg.eigh(w)
        ws = Uw @ np.diag(np.sqrt(ew)) @ Uw.T
        out.append(np.linalg.eigvalsh(ws @ v @ ws).max())
    return max(out)


# interval = (k, t) with t in 'ch' (I^k), 'm' (I^k_-), 'mm' (left child of I^k_-), 'mp' (right child)
LOGLEN = {'ch': 0, 'm': 1, 'mm': 2, 'mp': 2}


def contains(A, B):
    """A superset of B (as sets)."""
    (i, s), (j, t) = A, B
    if A == B:
        return True
    if s == 'ch':
        return j >= i and not (t == 'ch' and j == i)
    if s == 'm':
        return j == i and t in ('mm', 'mp')
    return False


def gram_blocks(fam, d):
    """Return normalized Gram matrices G_W' = D^-1 G_W D^-1 and G_V' = D G_V D, D_I = T^{k(I)}."""
    n = len(fam)
    c = d['c']
    GW = np.zeros((2 * n, 2 * n))
    GV = np.zeros((2 * n, 2 * n))
    for p, A in enumerate(fam):
        for q, B in enumerate(fam):
            if contains(A, B):
                big, small = A, B
            elif contains(B, A):
                big, small = B, A
            else:
                continue
            (i, s), (j, t) = big, small
            lr = (j + LOGLEN[t]) - (i + LOGLEN[s])  # log2(|big|/|small|)
            sq = 2.0 ** (-lr / 2)
            m = j - i
            Tm = np.diag([c ** m, 1.0])
            Tmi = np.diag([c ** (-m), 1.0])
            bw = sq * Tm @ d['W'][t]      # D_big^-1 <W>_small D_small^-1  (big index first)
            bv = sq * Tmi @ d['V'][t]     # D_big <V>_small D_small
            if A is big:
                GW[2*p:2*p+2, 2*q:2*q+2] = bw
                GV[2*p:2*p+2, 2*q:2*q+2] = bv
            else:
                GW[2*p:2*p+2, 2*q:2*q+2] = bw.T
                GV[2*p:2*p+2, 2*q:2*q+2] = bv.T
    return GW, GV


def psd_sqrt(G):
    ev, U = np.linalg.eigh((G + G.T) / 2)
    ev = np.maximum(ev, 0.0)
    return (U * np.sqrt(ev)) @ U.T


def rho(GW, GV):
    """rho(GW GV) for PSD GW, GV (the Gram matrices may be singular)."""
    S = psd_sqrt(GV)
    M = S @ ((GW + GW.T) / 2) @ S
    return np.linalg.eigvalsh((M + M.T) / 2)[-1]


def family(K, kind):
    f = []
    for k in range(K):
        if 'c' in kind:
            f.append((k, 'ch'))
        if 'm' in kind:
            f.append((k, 'm'))
        if 'q' in kind:
            f.append((k, 'mm'))
            f.append((k, 'mp'))
        if 'r' in kind:
            f.append((k, 'mp'))
        if 'l' in kind:
            f.append((k, 'mm'))
    return f


if __name__ == "__main__":
    import sys
    kinds = sys.argv[1].split(',') if len(sys.argv) > 1 else ['c', 'cm', 'cmq', 'mq']
    Qs = [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [4, 8, 16, 32, 64]
    mult = float(sys.argv[3]) if len(sys.argv) > 3 else 5.0
    for Q in Qs:
        d = tv_data(Q)
        A2 = a2_tv(Q)
        K = int(mult * Q) + 5
        row = [f"Q={Q:7.1f} [W]dy={A2:8.2f} K={K}"]
        for kind in kinds:
            fam = family(K, kind)
            GW, GV = gram_blocks(fam, d)
            r = rho(GW, GV)
            row.append(f"{kind}: ||L||={np.sqrt(r):9.3f} ||L||/A2={np.sqrt(r)/A2:6.3f}")
        print(" | ".join(row), flush=True)
