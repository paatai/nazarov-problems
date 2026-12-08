"""Hostile-audit tools: field differences of periodic weighted configurations for k(t)=sign(t)|t|^-beta.

Two independent evaluations of Delta(p,q) = W(p) - W(q) (NOTE.md 2.1 / constructor_A Lemma 2.0):

(B) absolutely convergent sum  Delta(p,q) = sum_r w_r [k(p-r) - k(q-r)],  k(0):=0
    (this convention reproduces exactly the atom terms +w_q k(p-q) - w_p k(q-p) of Lemma 2.0),
    grouped by atom classes r = r0 + nP, summed directly for |n| <= M, plus midpoint-rule integral
    tails (error O(M^{-3-beta})).  No Hurwitz zeta, no symmetric windows.
(A) periodic kernel  Phi_P(x) = sum_n k(x+nP) (symmetric summation)
    = P^-beta [zeta(beta, x/P) - zeta(beta, 1-x/P)] for x in (0,P), Phi_P(0) := 0,
    field F(q_j) = sum_i w_i Phi_P(q_j - q_i).
"""
import numpy as np
import mpmath as mp


def k(t, beta):
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    nz = t != 0
    out[nz] = np.sign(t[nz]) * np.abs(t[nz]) ** (-beta)
    return out


def tail_hi(a, b, X, P, beta):
    """~ sum_{n >= X+1/2} [k(a-nP) - k(b-nP)]  (= int_X^inf [(xP-b)^-beta - (xP-a)^-beta] dx)."""
    return ((X * P - a) ** (1 - beta) - (X * P - b) ** (1 - beta)) / (P * (1 - beta))


def tail_lo(a, b, X, P, beta):
    """~ sum_{n <= -(X+1/2)} [k(a-nP) - k(b-nP)]  (= int_X^inf [(a+xP)^-beta - (b+xP)^-beta] dx)."""
    return ((X * P + b) ** (1 - beta) - (X * P + a) ** (1 - beta)) / (P * (1 - beta))


def delta_B(p, q, atoms, weights, P, beta, M=20000):
    """Delta(p,q) = W(p)-W(q) for the P-periodic measure sum_i w_i sum_n delta_{atoms_i + nP}."""
    n = np.arange(-M, M + 1, dtype=float)
    X = M + 0.5
    total = 0.0
    for r0, w in zip(atoms, weights):
        a, b = p - r0, q - r0
        s = np.sum(k(a - n * P, beta) - k(b - n * P, beta))
        s += tail_hi(a, b, X, P, beta) + tail_lo(a, b, X, P, beta)
        total += w * s
    return total


def tail_selftest(beta=0.4, P=3.0, a=0.3, b=-0.7, M=50, Nbig=4_000_000):
    n_hi = np.arange(M + 1, Nbig, dtype=float)
    brute_hi = np.sum(k(a - n_hi * P, beta) - k(b - n_hi * P, beta)) + tail_hi(a, b, Nbig - 0.5, P, beta)
    brute_lo = np.sum(k(a + n_hi * P, beta) - k(b + n_hi * P, beta)) + tail_lo(a, b, Nbig - 0.5, P, beta)
    return brute_hi, tail_hi(a, b, M + 0.5, P, beta), brute_lo, tail_lo(a, b, M + 0.5, P, beta)


def Phi_A(x, P, beta):
    x = mp.mpf(x) % P
    if x == 0:
        return mp.mpf(0)
    u = x / P
    return mp.mpf(P) ** (-beta) * (mp.zeta(beta, u) - mp.zeta(beta, 1 - u))


def field_A(j, atoms, weights, P, beta):
    return sum(w * Phi_A(atoms[j] - a, P, beta) for a, w in zip(atoms, weights))


if __name__ == "__main__":
    print("tail self-test (brute_hi, formula_hi, brute_lo, formula_lo):", tail_selftest())
