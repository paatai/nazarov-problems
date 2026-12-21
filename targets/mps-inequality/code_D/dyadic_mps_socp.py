"""Approximate (instead of exact) interpolation for the MPS-form duals of dyadic_mps_lawson.py.

Same pieces, multipliers and bounds |G_p| <= B_p = exp(-eta sum_{q>p} |f_q|) (now with nu = 1), but the pairings only
have to be close to the targets:
    rho_apx = min max_{lambda in Lambda} | R(lambda) conj(u_lambda) int_I e_lambda T - 1 |,
a second-order cone program.  This is the quantity that the absorption lemma (Lemma 6.1 of the paper) uses:
rho_apx < 1 uniformly in m is what the route "q:junction + combination" needs.  Trivially rho_apx <= 1 - 1/nu*
(scale the exact solution); equality means that allowing inexact pairings does not help.
Usage: PYTHONPATH=/tmp/pylib python3 dyadic_mps_socp.py m [half|int] [kind] [Kf] [eta] [negf] [base] [run|dyadic]
"""
import sys, time
import numpy as np
import scipy.sparse as sp
import clarabel
from dyadic_mps_lawson import build


def solve(S):
    bl = S['blocks']
    nl = len(S['lam'])
    sizes = [B['K'] + 1 for B in bl]
    off = np.concatenate([[0], np.cumsum(sizes)])
    nc = int(off[-1])
    nv = 2 * nc + 1                       # [Re g, Im g, t]
    rows, rhs = [], []
    # pairing constraints: (t, Re(Ag - 1), Im(Ag - 1)) in SOC(3)
    Afull = np.zeros((nl, nc), dtype=complex)
    for B, o in zip(bl, off[:-1]):
        Afull[:, o:o + B['K'] + 1] = B['A']
    for j in range(nl):
        a = Afull[j]
        r0 = np.zeros(nv); r0[-1] = -1.0
        r1 = np.zeros(nv); r1[:nc] = -a.real; r1[nc:2 * nc] = a.imag
        r2 = np.zeros(nv); r2[:nc] = -a.imag; r2[nc:2 * nc] = -a.real
        rows += [r0, r1, r2]; rhs += [0.0, -1.0, 0.0]
    nsoc = nl
    # sup constraints on the grid: (B_p(t_j), Re G, Im G) in SOC(3), G(t_j) = sum_k g_k e(k j / M)
    blocks_rows = []
    for B, o in zip(bl, off[:-1]):
        K, M = B['K'], B['M']
        j = np.arange(M)[:, None]; k = np.arange(K + 1)[None, :]
        E = np.exp(2j * np.pi * j * k / M)
        Z = np.zeros((M, nv))
        R1 = Z.copy(); R1[:, o:o + K + 1] = -E.real; R1[:, nc + o:nc + o + K + 1] = E.imag
        R2 = Z.copy(); R2[:, o:o + K + 1] = -E.imag; R2[:, nc + o:nc + o + K + 1] = -E.real
        R0 = Z
        blk = np.empty((3 * M, nv)); blk[0::3] = R0; blk[1::3] = R1; blk[2::3] = R2
        h = np.zeros(3 * M); h[0::3] = B['B']
        blocks_rows.append((blk, h)); nsoc += M
    Ap = sp.vstack([sp.csc_matrix(np.array(rows))] + [sp.csc_matrix(b) for b, _ in blocks_rows]).tocsc()
    bp = np.concatenate([np.array(rhs)] + [h for _, h in blocks_rows])
    P = sp.csc_matrix((nv, nv))
    q = np.zeros(nv); q[-1] = 1.0
    cones = [clarabel.SecondOrderConeT(3)] * nsoc
    st = clarabel.DefaultSettings(); st.verbose = False
    sol = clarabel.DefaultSolver(P, q, Ap, bp, cones, st).solve()
    x = np.array(sol.x)
    return float(x[-1]), str(sol.status)


if __name__ == '__main__':
    m = int(sys.argv[1])
    th = sys.argv[2] if len(sys.argv) > 2 else 'half'
    kind = sys.argv[3] if len(sys.argv) > 3 else 'worst'
    Kf = float(sys.argv[4]) if len(sys.argv) > 4 else 4.0
    eta = float(sys.argv[5]) if len(sys.argv) > 5 else 0.03
    negf = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
    base = int(sys.argv[7]) if len(sys.argv) > 7 else 2
    pieces = sys.argv[8] if len(sys.argv) > 8 else 'run'
    t0 = time.time()
    S = build(m, th, kind, Kf, eta, negf=negf, base=base, pieces=pieces)
    rho, status = solve(S)
    print(f"m={m} base={base} pieces={pieces}({len(S['blocks'])}) N={len(S['lam'])} thetas={th} targets={kind} negf={negf}: "
          f"rho_apx={rho:.4f} (status {status}) time={time.time()-t0:.0f}s", flush=True)
