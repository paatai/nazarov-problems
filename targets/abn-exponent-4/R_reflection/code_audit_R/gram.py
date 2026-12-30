# Curated by Paata Ivanisvili
# Hostile audit of n131_R: Gram matrices K_t(x) of F -> F_j(x) for the norm L^2(R minus S) on PW_{t Sigma}, high precision.
# Tests: (R) reality: psi_t(x) = (1/2t) log max_v p_x(conj v)^2/p_x(v)^2 -> 0;  (M) reflection: rho_t = (1/2t) log max_v p_{2c-x}(v)^2/p_x(v)^2 <= o(1) for x < c.
import math, sys
from flint import arb, acb, acb_mat, ctx
from abn_hp import A, gl, nodes_needed

class Gram:
    def __init__(s, S, Sig, t, digits=None, extra=0):
        s.t = t; S = [(A(a), A(b)) for a, b in S]; G = [(A(a) * A(t), A(b) * A(t)) for a, b in Sig]
        T = float(sum((b - a for a, b in S), arb(0)) * sum((b - a for a, b in G), arb(0))); s.T = T
        if digits is None: digits = int(2 * math.pi * T / math.log(10)) + 40 + int(1.2 * T)
        ctx.prec = int(3.33 * digits) + 80; s.digits = digits; hS = float(S[-1][1] - S[0][0]) + 1.0
        xs = []; ws = []; comp = []
        for j, (a, b) in enumerate(G):
            n = nodes_needed(float(b - a), hS, digits) + extra; r, w = gl(n); h = (b - a) / 2; c = (a + b) / 2
            for k in range(n): xs.append(c + h * r[k]); ws.append((h * w[k]).sqrt()); comp.append(j)
        n = len(xs); s.n = n; s.xs = xs; s.ws = ws; s.comp = comp; s.N = len(G); pi = arb.pi(); I2 = acb(0, 1) * 2 * pi
        ends = [(a, b) for a, b in S]
        Ea = [[(-I2 * a * x).exp() for x in xs] for a, b in ends]; Eb = [[(-I2 * b * x).exp() for x in xs] for a, b in ends]; LS = sum((b - a for a, b in S), arb(0))
        M = acb_mat(n, n)
        for i in range(n):
            for j in range(i + 1):
                if i == j: v = acb(LS)
                else:
                    v = acb(0)
                    for q in range(len(ends)): v += Eb[q][i] * Eb[q][j].conjugate() - Ea[q][i] * Ea[q][j].conjugate()
                    v = v / (-I2 * (xs[i] - xs[j]))
                v = v * ws[i] * ws[j]
                if i == j: M[i, i] = 1 - v
                else: M[i, j] = -v; M[j, i] = -v.conjugate()
        inv = M.inv(); s.inv = acb_mat(n, n, [acb(inv[i, j].real.mid(), inv[i, j].imag.mid()) for i in range(n) for j in range(n)]); s.I2 = I2; s.rad = max(float(inv[i, i].real.rad()) for i in range(n))
    def K(s, x):  # N x N matrix: p_x(v)^2 = sum v_j conj(v_k) K_jk
        x = A(x) if not isinstance(x, (arb, acb)) else x
        R = acb_mat(s.n, s.N)
        for i in range(s.n): R[i, s.comp[i]] = (-s.I2 * (x if isinstance(x, arb) else x) * s.xs[i]).exp() * s.ws[i]
        # F_j(x) = sum_i f_i e(x xi_i) w_i over component j = <f, r_j>, r_j = e(-x xi) restricted (x real);  <(I-A)^{-1} r_k, r_j>
        L = R.conjugate().transpose() if hasattr(R, 'conjugate') else R.transpose()
        Q = s.inv * R; P = acb_mat(s.N, s.N)
        for j in range(s.N):
            for k in range(s.N):
                v = acb(0)
                for i in range(s.n):
                    if s.comp[i] == j: v += R[i, j].conjugate() * Q[i, k]
                P[j, k] = acb(v.real.mid(), v.imag.mid())
        return P
def conj(M):
    n = M.nrows(); P = acb_mat(n, n)
    for i in range(n):
        for j in range(n): P[i, j] = M[i, j].conjugate()
    return P
def relmax(Num, Den, iters=400):  # log of the largest eigenvalue of Den^{-1} Num (both Hermitian positive)
    n = Num.nrows(); M = Den.inv() * Num
    if n == 1: return float(M[0, 0].real.log())
    tr = sum((M[i, i] for i in range(n)), acb(0)).real
    if n == 2:
        det = (M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]).real; d = (tr * tr - 4 * det); d = d if float(d.mid()) > 0 else arb(0); return float(((tr + arb(d.mid()).sqrt()) / 2).log())
    P = M; k = 1   # trace of a high power
    for _ in range(12): P = P * P; k *= 2
    return float(sum((P[i, i] for i in range(n)), acb(0)).real.log()) / k
def eigs(M):  # logs of p on the extremal directions for N=2
    tr = (M[0, 0] + M[1, 1]).real; det = (M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]).real; big = (tr + (tr * tr - 4 * det).sqrt()) / 2; return float(big.log()), float((det / big).log())
