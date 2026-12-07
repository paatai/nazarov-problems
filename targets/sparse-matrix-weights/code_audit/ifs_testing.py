"""Killer tests of (LT)/(X) on self-similar two-child 2x2 weights (hostile audit, N031).  Single-threaded numpy.

Weight on I0=[0,1): quarters [0,1/4) and [1/2,3/4) are gadgets (pairs (w_j, v_j) realized by DPTV Lemma 3.4, W constant on
their halves); quarters K1=[1/4,1/2), K2=[3/4,1) are S-children: W(phi_i(x)) = A_i^T W(x) A_i.  S = all images of I0
(two S-children of size |I|/4 per interval, exactly the DPTV geometry), 1/2-sparse with E_I = the two gadget quarters.
Exact infinite-depth averages:  w = (w1+w2)/4 + (A1^T w A1 + A2^T w A2)/4,  v = (v1+v2)/4 + (A1^-1 v A1^-T + A2^-1 v A2^-T)/4.
[W]^dy = max of M(J)=lambda_max(w_J^{1/2} v_J w_J^{1/2}) over J in {I0, [0,1/2), [1/2,1), gadgets} (all other dyadic
intervals are congruent images of these or lie where W is constant).
Testing at I0 (Phi = sum_{I in S} <V>_I 1_I):  X = (1/|I0|) int W Phi,  Y = (1/|I0|) int Phi W Phi solve
  X = w v + (1/4) sum_i A_i^T X A_i^-T,   Y = v w v + 2 Herm(v (X - w v)) + (1/4) sum_i A_i^-1 Y A_i^-T,
and T_W^2 = lambda_max(v^{-1/2} Y v^{-1/2}) = sup_e ||Phi e||^2_W / ||1_{I0} e||^2_V.  Dual: W <-> V (A_i -> A_i^-T).
By constructor A, Theorem A, ||L_S|| >= max(T_W, T_V); growth of T/[W]^dy in [W]^dy would refute (X) with Q^2.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np


def lin_op(mats_left, mats_right, coef):
    """4x4 matrix of X -> coef * sum_k L_k X R_k (row-major vec: vec(L X R) = kron(L, R^T) vec X)."""
    return coef * sum(np.kron(L, R.T) for L, R in zip(mats_left, mats_right))


def solve_fp(op, rhs):
    rho = max(abs(np.linalg.eigvals(op)))
    if rho >= 1 - 1e-12:
        return None, rho
    x = np.linalg.solve(np.eye(4) - op, rhs.reshape(4))
    return x.reshape(2, 2), rho


def herm(Z):
    return 0.5 * (Z + Z.T)


def msqrt(A):
    ev, U = np.linalg.eigh(herm(A))
    return (U * np.sqrt(np.maximum(ev, 0))) @ U.T


def Mval(w, v):
    s = msqrt(w)
    return np.linalg.eigvalsh(herm(s @ v @ s)).max()


def analyse(A1, A2, g1, g2):
    """g_j = (w_j, v_j).  Returns dict with A2 characteristic and testing constants, or None if not integrable."""
    Ai = [np.linalg.inv(A1), np.linalg.inv(A2)]
    A = [A1, A2]
    opW = lin_op([a.T for a in A], A, 0.25)
    opV = lin_op(Ai, [b.T for b in Ai], 0.25)
    w, rw = solve_fp(opW, 0.25 * (g1[0] + g2[0]))
    v, rv = solve_fp(opV, 0.25 * (g1[1] + g2[1]))
    if w is None or v is None:
        return None
    wH1, vH1 = 0.5 * (g1[0] + A1.T @ w @ A1), 0.5 * (g1[1] + Ai[0] @ v @ Ai[0].T)
    wH2, vH2 = 0.5 * (g2[0] + A2.T @ w @ A2), 0.5 * (g2[1] + Ai[1] @ v @ Ai[1].T)
    a2 = max(Mval(w, v), Mval(wH1, vH1), Mval(wH2, vH2), Mval(*g1), Mval(*g2))
    out = dict(a2=a2, rhoW=rw, rhoV=rv, MI0=Mval(w, v), w=w, v=v)
    for tag, (ww, vv, L, Linv) in (('W', (w, v, A, Ai)), ('V', (v, w, [b.T for b in Ai], [a.T for a in A]))):
        # weight ww (here W or V), inverse weight vv; congruence of the weight on child i is L_i^T . L_i
        opX = lin_op([l.T for l in L], [li.T for li in Linv], 0.25)
        X, rx = solve_fp(opX, ww @ vv)
        opY = lin_op(Linv, [li.T for li in Linv], 0.25)
        if X is None:
            out['T' + tag] = np.inf; out['rhoX' + tag] = rx
            continue
        rhsY = vv @ ww @ vv + 2 * herm(vv @ (X - ww @ vv))
        Y, ry = solve_fp(opY, rhsY)
        if Y is None:
            out['T' + tag] = np.inf; continue
        s = np.linalg.inv(msqrt(vv))
        out['T' + tag] = np.sqrt(max(np.linalg.eigvalsh(herm(s @ Y @ s)).max(), 0))
        out['rhoX' + tag] = rx
        out['Xn' + tag] = np.linalg.norm(X)
        # diagonal part D = sum |I|<V><W><V>/|I0| and cross part Z = Y - D (the terms (X) of (2.1)), normalized by <V>_{I0}
        D, _ = solve_fp(opY, vv @ ww @ vv)
        out['D' + tag] = np.linalg.eigvalsh(herm(s @ D @ s)).max()
        out['Z' + tag] = np.linalg.eigvalsh(herm(s @ (Y - D) @ s)).max()
    out['T'] = max(out['TW'], out['TV'])
    return out


def truncated_testing(A1, A2, g1, g2, depth, tag='W'):
    """Same testing quantity computed by explicit recursion over all words of length <= depth (validation)."""
    res = analyse(A1, A2, g1, g2)
    w, v = res['w'], res['v']
    A = [A1, A2]
    if tag == 'V':
        w, v = v, w
        A = [np.linalg.inv(a).T for a in A]
    # nodes: list of (congruence C, length) ; <W>_K = C^T w C, <V>_K = C^-1 v C^-T
    nodes = [[(np.eye(2), 1.0)]]
    for d in range(depth):
        nodes.append([(a @ C, l / 4) for (C, l) in nodes[-1] for a in A])   # W on phi_w phi_j(I0): (A_j C_w)^T W (A_j C_w)
    # bottom-up X_K, Y_K (normalized by |K|), truncated: no S-children below depth
    Xs = [None] * (depth + 1); Ys = [None] * (depth + 1)
    for d in range(depth, -1, -1):
        Xl, Yl = [], []
        for k, (C, l) in enumerate(nodes[d]):
            Ci = np.linalg.inv(C)
            wK, vK = C.T @ w @ C, Ci @ v @ Ci.T
            Xk = wK @ vK; Yk = vK @ wK @ vK
            if d < depth:
                for j in (0, 1):
                    Xc, Yc = Xs[d + 1][2 * k + j], Ys[d + 1][2 * k + j]
                    Xk = Xk + 0.25 * Xc
                    Yk = Yk + 0.25 * Yc + 2 * herm(vK @ (0.25 * Xc))
            Xl.append(Xk); Yl.append(Yk)
        Xs[d], Ys[d] = Xl, Yl
    s = np.linalg.inv(msqrt(v))
    return np.sqrt(np.linalg.eigvalsh(herm(s @ Ys[0][0] @ s)).max())


def gadget(B, m1, m2, psi):
    """(w, v) with w = B^T B, v = B^-1 M B^-T, M = R(psi) diag(m1, m2) R(psi)^T, eigenvalues of w^{1/2} v w^{1/2} = (m1, m2)."""
    c, s = np.cos(psi), np.sin(psi)
    R = np.array([[c, -s], [s, c]])
    M = R @ np.diag([m1, m2]) @ R.T
    Bi = np.linalg.inv(B)
    return B.T @ B, Bi @ M @ Bi.T


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    # validation: fixed point vs truncated recursion, random parameters
    for trial in range(3):
        A1 = np.eye(2) * 1.2 + 0.3 * rng.standard_normal((2, 2))
        A2 = np.eye(2) * 1.1 + 0.3 * rng.standard_normal((2, 2))
        g1 = gadget(np.eye(2) + 0.3 * rng.standard_normal((2, 2)), 1.0, 5.0, 0.7)
        g2 = gadget(np.eye(2) + 0.3 * rng.standard_normal((2, 2)), 2.0, 3.0, -0.4)
        r = analyse(A1, A2, g1, g2)
        if r is None:
            print("not integrable"); continue
        tr = [truncated_testing(A1, A2, g1, g2, d) for d in (4, 8, 12)]
        print(f"[W]^dy={r['a2']:.4f}  T_W(fixed point)={r['TW']:.6f}  truncated depth 4,8,12: " + ", ".join(f"{t:.6f}" for t in tr)
              + f"  rho(W,V,X)=({r['rhoW']:.3f},{r['rhoV']:.3f},{r['rhoXW']:.3f})")
