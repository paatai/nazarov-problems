# Curated by Paata Ivanisvili
"""Lemma 4.3 (closing gaps, kernel formula, one step tau), Lemma 4.5 (Steps 2, 3, (4.5)), with controls."""
import numpy as np
from scipy.integrate import quad
from comb import *

rng = np.random.default_rng(11)

# kernel formula for A = [-1,1]: g known, p_A known
def g(x, s):
    return np.log((1 - x * s + np.sqrt((1 - x * x) * (1 - s * s))) / abs(x - s))
m = 0
for x in (-0.7, 0.1, 0.55):
    for y in (1.2, -1.05, 3.0):
        v = quad(lambda s: g(x, s) / (s - y) ** 2, -1, 1, points=[x], limit=400)[0] / np.pi ** 2
        ex = np.sqrt((1 - x * x) / (y * y - 1)) / abs(y - x) / np.pi
        m = max(m, abs(v / ex - 1))
print("kernel (4.4) for one interval, max rel. error", m)

mn = 9; mnstep = 9; ctl = 9
for _ in range(400):
    N = int(rng.integers(2, 6))
    E = rand_E(rng, N, gapmin=0.005, small=bool(rng.integers(0, 2)))
    C = Comb(E)
    b, L = E[-1, 1], C.L
    for i in range(N):
        for q in rng.uniform(0.01, 0.99, size=4):
            x = E[i, 0] + q * (E[i, 1] - E[i, 0])
            meas = (E[i, 1] - x) + sum(E[j, 1] - E[j, 0] for j in range(i + 1, N))
            T = b - meas
            uc = np.sqrt(max(0, L * L / 4 - (T - (b - L / 2)) ** 2))
            mn = min(mn, (uc - C.u(x)) / uc)
    # one step: shorten one gap by tau
    k = int(rng.integers(0, N - 1))
    gap = E[k + 1, 0] - E[k, 1]
    tau = gap * rng.uniform(0.05, 0.95)
    E1 = E.copy(); E1[k + 1:] -= tau
    C1 = Comb(E1)
    for i in range(N):
        x = E[i, 0] + rng.uniform(0.02, 0.98) * (E[i, 1] - E[i, 0])
        x1 = x - (tau if i > k else 0)
        mnstep = min(mnstep, (C1.u(x1) - C.u(x)) / C.u(x))
    # control: lengthening the gap must give the other sign
    E2 = E.copy(); E2[k + 1:] += tau
    C2 = Comb(E2)
    x = E[0, 0] + 0.5 * (E[0, 1] - E[0, 0])
    ctl = min(ctl, (C2.u(x) - C.u(x)) / C.u(x))
print("Lemma 4.3: min rel. (u_Mc(Tx)-u_M(x)) =", mn, "  one step min rel. gain =", mnstep, "  control (gap longer) min =", ctl)

# Lemma 4.5
m1 = m2 = m3 = 9; mB = 9; offmax = -9; minv = 9; minBv = 9
xg, wg = np.polynomial.legendre.leggauss(60)
for _ in range(400):
    N = int(rng.integers(1, 6))
    F = rand_E(rng, N + 1, gapmin=0.005, small=bool(rng.integers(0, 2)))
    M, P = F[:-1], F[-1]
    CM, CE = Comb(M), Comb(F)
    lens = M[:, 1] - M[:, 0]
    m1 = min(m1, np.min((CE.xi[:N] - CM.xi) / lens))
    for q in (0.0, 0.3, 0.6, 1.0):
        x = P[0] + q * (P[1] - P[0])
        m2 = min(m2, np.prod((x - CM.xi) / (x - CE.xi[:N])) - 1)
    # Step 2: Q for a point y0 of P: zero weighted integral of Q/(y0-y)^2
    y0 = P[0] + rng.uniform(0, 1) * (P[1] - P[0])
    A = np.zeros((N, N)); rhs = np.zeros(N)
    B = np.zeros((N, N)); Bv = np.zeros(N)
    cc = (M[:-1, 1] + M[1:, 0]) / 2
    Pid = np.array([np.prod(CM.xi[i] - np.delete(CM.xi, i)) for i in range(N)])
    v = np.array([np.prod(CM.xi[i] - cc) for i in range(N)]) / Pid
    for i in range(N):
        x = CM.c[i] + CM.r[i] * np.cos((np.arange(NC) + .5) * np.pi / NC)
        w = CM._restw(i, x) * np.pi
        eps = (-1) ** (N - 1 - i)
        D = x[:, None] - CM.xi[None, :]
        for j in range(N):
            pj = np.prod(np.delete(D, j, 1), axis=1)
            A[i, j] = np.mean(w * pj / (y0 - x) ** 2)
            B[i, j] = np.mean(w * eps * pj)
        rhs[i] = -np.mean(w * np.prod(D, axis=1) / (y0 - x) ** 2)
        Bv[i] = np.mean(w * eps * np.prod(x[:, None] - cc[None, :], axis=1))
    d = np.linalg.solve(A, rhs)     # Q = Pi + sum d_j prod_{l != j}(y-xi_l)
    m3 = min(m3, np.min(-d))        # all d_j < 0
    mB = min(mB, np.min(np.diag(B)))
    if N > 1:
        offmax = max(offmax, np.max(B - np.diag(np.diag(B)) - 1e9 * np.eye(N)))
    minv = min(minv, np.min(v)); minBv = min(minBv, np.min(Bv), )
    assert np.allclose(B @ v, Bv, rtol=1e-6, atol=1e-9), (B @ v, Bv)
print("Lemma 4.5: min (xi_i-xi_i^0)/|M_i| =", m1, " min of quotient-1 in (4.5) =", m2)
print("  Step 2: min(-d_j) =", m3, " min B_ii =", mB, " max B_ij, j!=i =", offmax, " min v =", minv, " min Bv =", minBv)
