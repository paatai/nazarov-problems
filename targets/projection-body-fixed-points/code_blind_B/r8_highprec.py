"""High-precision check of the R8 solutions by mixed-precision iterative refinement.

For a polynomial psi of degree <= N the substitution x = sin^2(theta), phi = 2 theta gives
  W(s) = (1/2pi) int_0^{2pi} (1 + cos phi) psi(s (1 - cos phi)/2) dphi,
  U(s) = (1/2pi) int_0^{2pi} (1 - cos phi) psi(s (1 - cos phi)/2) dphi,
with integrands that are trigonometric polynomials of degree <= N+1 in phi, so the M-point trapezoidal rule is exact for
M >= N+2.  This is independent of the Gauss-Jacobi rules used in r8_solver.  The collocation residuals
psi(t_{N-i}) - W[psi](t_i) U[psi](t_i) are evaluated with 40 significant digits; corrections are computed with the
double-precision Jacobian of r8_solver.

Usage: python3 r8_highprec.py sol.npy N1 N2 ...   (sol.npy: nodal values on the Chebyshev-Lobatto grid of r8_solver)
"""
import sys
import numpy as np
import mpmath as mp
from r8_solver import Ops, bary_matrix, lobatto01

mp.mp.dps = 40


class MPColloc:
    def __init__(self, N):
        self.N = N
        self.cos = [mp.cos(j * mp.pi / N) for j in range(2 * N)]
        self.t = [(1 - mp.cos(j * mp.pi / N)) / 2 for j in range(N + 1)]
        self.M = N + 8
        half = self.M // 2
        self.phi_c = [mp.cos(2 * mp.pi * m / self.M) for m in range(half + 1)]
        # trapezoid weights on [0, 2pi] folded onto 0..M/2 (M even)
        self.fold = [mp.mpf(1) if m in (0, half) else mp.mpf(2) for m in range(half + 1)]
        assert self.M % 2 == 0

    def coeffs(self, vals):
        N = self.N
        f = [vals[N - m] for m in range(N + 1)]  # value at x = cos(m pi / N), x = 2t - 1
        c = []
        for k in range(N + 1):
            s = mp.mpf(0)
            for m in range(N + 1):
                term = f[m] * self.cos[(m * k) % (2 * N)]
                s += term / 2 if m in (0, N) else term
            s *= mp.mpf(2) / N
            c.append(s / 2 if k in (0, N) else s)
        return c

    @staticmethod
    def clenshaw(c, x):
        b1 = b2 = mp.mpf(0)
        for ck in reversed(c[1:]):
            b1, b2 = 2 * x * b1 - b2 + ck, b1
        return x * b1 - b2 + c[0]

    def WU(self, c, s):
        Wsum = Usum = mp.mpf(0)
        for m, cp in enumerate(self.phi_c):
            v = self.clenshaw(c, 2 * (s * (1 - cp) / 2) - 1) * self.fold[m]
            Wsum += (1 + cp) * v
            Usum += (1 - cp) * v
        return Wsum / self.M, Usum / self.M

    def F(self, vals):
        c = self.coeffs(vals)
        N = self.N
        out = []
        for i in range(N + 1):
            W, U = self.WU(c, self.t[i])
            out.append(vals[N - i] - W * U)
        return out, c


def refine(p_float, N, maxit=6, verbose=True):
    ops = Ops(N)
    mc = MPColloc(N)
    P = [mp.mpf(float(x)) for x in p_float]
    F0f = ops.F(np.array(p_float, float))
    hist = []
    for it in range(maxit):
        F, c = mc.F(P)
        r = max(abs(x) for x in F)
        if it == 0:
            dF = np.max(np.abs(np.array([float(x) for x in F]) - F0f))
            if verbose:
                print(f"  N={N}: |F_double - F_40digits| at the double-precision solution = {dF:.1e}", flush=True)
        hist.append(float(r))
        if verbose:
            print(f"  N={N} it={it} max|F| (40 digits) = {mp.nstr(r, 3)}", flush=True)
        if r < mp.mpf(10) ** (-34):
            break
        Jm = ops.J(np.array([float(x) for x in P]))
        d = np.linalg.solve(Jm, -np.array([float(x) for x in F]))
        P = [P[j] + mp.mpf(d[j]) for j in range(N + 1)]
    return P, c, hist


if __name__ == "__main__":
    fn = sys.argv[1]
    Ns = [int(a) for a in sys.argv[2:]] or [64, 96, 128]
    p_src = np.load(fn)
    N_src = len(p_src) - 1
    t_src, w_src = lobatto01(N_src)
    res = {}
    for N in Ns:
        ops = Ops(N)
        p0 = bary_matrix(t_src, w_src, ops.t) @ p_src
        P, c, hist = refine(p0, N)
        psi0, psi1 = P[0], P[N]
        tail = max(abs(x) for x in c[-max(3, len(c) // 10):])
        res[N] = psi0
        print(f"N={N}: psi(0) = {mp.nstr(psi0, 25)}   psi(1) - psi(0)^2 = {mp.nstr(psi1 - psi0**2, 3)}   "
              f"Chebyshev tail = {mp.nstr(tail, 3)}", flush=True)
    Ns_sorted = sorted(res)
    for a, b in zip(Ns_sorted, Ns_sorted[1:]):
        print(f"psi(0)[N={b}] - psi(0)[N={a}] = {mp.nstr(res[b] - res[a], 3)}")
