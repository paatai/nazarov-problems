"""Field differences of periodic weighted configurations for k(t) = sign(t)|t|^(-beta), k(0) = 0.

Accompanies "Reflectionless measures for Riesz transforms of codimension smaller than one:
product measures", Section 8.3(h).  Two independent evaluations are provided.

(B) The absolutely convergent sum of Lemma 3.1(b),
        W(p) - W(q) = sum_r w_r [k(p - r) - k(q - r)],
    grouped by classes of atoms r = r0 + nP, summed directly for |n| <= M, with midpoint-rule
    integral tails for |n| > M (error O(M^(-2-beta)) per class of atoms; the self-test below shows
    the size of this error).  No Hurwitz zeta function and no symmetric windows are used.
(A) The periodic kernel of Lemma 3.6(i),
        Phi_P(x) = P^(-beta) [zeta(beta, x/P) - zeta(beta, 1 - x/P)]  for x in (0, P),
    Phi_P = 0 on PZ, and the field E(q_j) = sum_i w_i Phi_P(q_j - q_i) of Corollary 3.7.

Run directly, the module prints a self-test of the tail formulas against long brute-force sums.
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
    """Approximates sum_{n >= X+1/2} [k(a-nP) - k(b-nP)] by int_X^inf [(xP-b)^-beta - (xP-a)^-beta] dx."""
    return ((X * P - a) ** (1 - beta) - (X * P - b) ** (1 - beta)) / (P * (1 - beta))


def tail_lo(a, b, X, P, beta):
    """Approximates sum_{n <= -(X+1/2)} [k(a-nP) - k(b-nP)] by int_X^inf [(a+xP)^-beta - (b+xP)^-beta] dx."""
    return ((X * P + b) ** (1 - beta) - (X * P + a) ** (1 - beta)) / (P * (1 - beta))


def delta_B(p, q, atoms, weights, P, beta, M=20000):
    """W(p) - W(q) for the P-periodic measure sum_i w_i sum_n delta_{atoms_i + nP}, method (B)."""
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
    """Periodic kernel Phi_P(x) of Lemma 3.6(i), Hurwitz zeta form, method (A)."""
    x = mp.mpf(x) % P
    if x == 0:
        return mp.mpf(0)
    u = x / P
    return mp.mpf(P) ** (-beta) * (mp.zeta(beta, u) - mp.zeta(beta, 1 - u))


def field_A(j, atoms, weights, P, beta):
    """E(q_j) = sum_i w_i Phi_P(q_j - q_i) (Corollary 3.7), method (A)."""
    return sum(w * Phi_A(atoms[j] - a, P, beta) for a, w in zip(atoms, weights))


if __name__ == "__main__":
    for M in (50, 500):
        bh, fh, bl, fl = tail_selftest(M=M)
        print(f"tail self-test, beta=0.4, P=3, M={M} (brute-force sum up to 4e6 vs tail formula):")
        print(f"   upper tail: brute={bh:.12e}  formula={fh:.12e}  difference={bh - fh:.1e}")
        print(f"   lower tail: brute={bl:.12e}  formula={fl:.12e}  difference={bl - fl:.1e}")
    print("   (the differences scale like M^(-2-beta); delta_B uses M = 20000 or M = 6000)")
