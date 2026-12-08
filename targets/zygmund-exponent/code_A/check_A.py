"""Numerical evidence for constructor_A.md (zygmund-exponent), Section 7.

Single-threaded, mpmath only.  Checks:
  (1) S_p = {2pk + (k^2 mod p): 0 <= k < p} is a Sidon set (R(S_p) = 1) with gaps >= p+1.
  (2) Proposition 2.3: lambda_min(T_{J_p}) on L^2_{S_p}, J_p = [-l_p/2, l_p/2], l_p = 2/(3 pi e^2 p),
      is <= (2/(3 pi e^2)) e^{-2(p-1)}.
  (3) Proposition 4.1: for the arc of length mu = 1/(12 pi e p), T_J has >= ceil(p/2) eigenvalues
      <= mu p 4^{1-p}.
  (4) Lemma 5.1: a Swiss cheese set has tau_E <= d_L/(n+1) (exact rational arithmetic on a grid).

Matrix of T_J on L^2_S (J centred at 0, length l): entries l on the diagonal and
sin(pi (s-s') l) / (pi (s-s')) off the diagonal (real symmetric).

Usage: python3 check_A.py  (about a minute; output reproduced in constructor_A.md, Section 7)
"""
import math
from fractions import Fraction
from itertools import product

import mpmath as mp


def sidon_set(p):
    return sorted(2 * p * k + (k * k) % p for k in range(p))


def is_sidon(S):
    diffs = {}
    for a in S:
        for b in S:
            if a != b:
                diffs[a - b] = diffs.get(a - b, 0) + 1
    return max(diffs.values()) == 1


def min_gap(S):
    return min(b - a for a, b in zip(S, S[1:]))


def toeplitz_arc(S, l):
    n = len(S)
    T = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            d = S[i] - S[j]
            T[i, j] = l if d == 0 else mp.sin(mp.pi * d * l) / (mp.pi * d)
    return T


def eigs(T):
    ev = mp.eigsy(T, eigvals_only=True)
    return sorted(ev[i] for i in range(T.rows))


def check_sidon(primes):
    print("(1) Sidon check")
    for p in primes:
        S = sidon_set(p)
        print(f"  p={p:3d}: Sidon={is_sidon(S)}, min gap={min_gap(S)} (>= p+1={p + 1}: {min_gap(S) >= p + 1})")


def check_prop23(primes):
    print("(2) Proposition 2.3: lambda_min(T_{J_p}) vs bound (2/(3 pi e^2)) e^{-2(p-1)}")
    for p in primes:
        mp.mp.dps = 30 + 2 * p
        S = sidon_set(p)
        l = mp.mpf(2) / (3 * mp.pi * mp.e ** 2 * p)
        ev = eigs(toeplitz_arc(S, l))
        lam = ev[0]
        bound = mp.mpf(2) / (3 * mp.pi * mp.e ** 2) * mp.e ** (-2 * (p - 1))
        print(
            f"  p={p:3d}: l_p={mp.nstr(l, 5)}, lambda_min={mp.nstr(lam, 6)}, bound={mp.nstr(bound, 6)}, "
            f"ok={lam <= bound}, log C / (1/l_p) = {mp.nstr(-mp.log(lam) * l, 5)} "
            f"(claimed >= 4/(3 pi e^2) = {mp.nstr(4 / (3 * mp.pi * mp.e ** 2), 5)})"
        )


def check_prop41(primes):
    print("(3) Proposition 4.1: #eigenvalues <= mu p 4^{1-p} for arc of length mu = 1/(12 pi e p)")
    for p in primes:
        mp.mp.dps = 30 + 2 * p
        S = sidon_set(p)
        mu = mp.mpf(1) / (12 * mp.pi * mp.e * p)
        ev = eigs(toeplitz_arc(S, mu))
        thr = mu * p * mp.mpf(4) ** (1 - p)
        cnt = sum(1 for x in ev if x <= thr)
        cnt_quarter = sum(1 for x in ev if x <= mu / 4)
        print(
            f"  p={p:3d}: mu={mp.nstr(mu, 5)}, #(ev <= mu p 4^(1-p))={cnt} (claimed >= {math.ceil(p / 2)}: "
            f"{cnt >= math.ceil(p / 2)}), #(ev <= mu/4)={cnt_quarter}, dim={p}, "
            f"1/(24 pi e mu)={mp.nstr(1 / (24 * mp.pi * mp.e * mu), 4)}"
        )


def swiss_cheese_tau(n, rho_num, rho_den, Q, L, M, grid_per_dL):
    """Exact check of Lemma 5.1 on a grid: E = I minus union of H_j, I = [0, M d_1).

    Units: d_L = 1 grid block of grid_per_dL cells; d_j = Q^{L-j}; I = [0, M Q^{L-1}).
    Returns mu(E)/mu(I), (1-rho)^L, and mu(E_t)/mu(E) at t = d_L/(n+1) (should be < 1/2)
    and at a few smaller t.  Everything is measured relative to the torus T = [0, |I| / mu(I)).
    """
    g = grid_per_dL
    dL = g
    d = [dL * Q ** (L - 1 - j) for j in range(L)]  # d[0]=d_1 > ... > d[L-1]=d_L, in grid cells
    size_I = M * d[0]
    rho = Fraction(rho_num, rho_den)
    inE = bytearray(size_I)
    for x in range(size_I):
        ok = 1
        for dj in d:
            if Fraction(x % dj, dj) < rho:
                ok = 0
                break
        inE[x] = ok
    muE = sum(inE)

    def mu_Et(tc):
        # E_t = intersection over k=0..n of (E - k t); torus large enough that I does not wrap
        cnt = 0
        for x in range(size_I):
            if all(x + k * tc < size_I and inE[x + k * tc] for k in range(n + 1)):
                cnt += 1
        return cnt

    res = {}
    for frac_num, frac_den in [(1, 1), (1, 2), (1, 4)]:
        # t = (frac) * d_L/(n+1), realised on the grid when g is divisible by (n+1)*frac_den
        tc = (g * frac_num) // ((n + 1) * frac_den)
        res[(frac_num, frac_den)] = (tc, mu_Et(tc))
    # all grid shifts 1..g/(n+1): first one with mu(E_t) < mu(E)/2
    first_bad = None
    for tc in range(1, g // (n + 1) + 1):
        if 2 * mu_Et(tc) < muE:
            first_bad = tc
            break
    res["first_bad_cells_of"] = (first_bad, g // (n + 1))
    return muE, size_I, float((1 - rho) ** L), res


def check_lemma51():
    print("(4) Lemma 5.1: Swiss cheese tau bound (grid computation, exact)")
    for (n, Q, L, M, g) in [(3, 4, 2, 24, 16), (4, 5, 2, 30, 20), (3, 4, 3, 30, 8), (3, 4, 2, 24, 64), (4, 5, 2, 30, 100)]:
        muE, sizeI, prod_, res = swiss_cheese_tau(n, 1, n + 1, Q, L, M, g)
        print(f"  n={n}, rho=1/{n + 1}, Q={Q}, L={L}: mu(E)/mu(I)={muE / sizeI:.6f} vs (1-rho)^L={prod_:.6f}")
        fb, tot = res.pop("first_bad_cells_of")
        print(f"     grid scan t = c * d_L/(n+1) / {tot}, c = 1..{tot}: first c with mu(E_t) < mu(E)/2 is c = {fb}")
        for key, (tc, cnt) in res.items():
            print(
                f"     t = {key[0]}/{key[1]} * d_L/(n+1) ({tc} cells): mu(E_t)/mu(E) = {cnt / muE:.6f}"
                f"  (< 1/2: {cnt / muE < 0.5}); bound n t / mu(E) = {n * tc / muE:.6f}"
            )


if __name__ == "__main__":
    small = [3, 5, 7, 11, 13, 17, 19, 23]
    check_sidon(small + [29, 31, 37])
    check_prop23(small)
    check_prop41(small)
    check_lemma51()
