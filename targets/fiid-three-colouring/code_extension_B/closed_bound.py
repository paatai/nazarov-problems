# Curated by Paata Ivanisvili
"""Verification used in Theorem B of audit_extension_B.md for 3 <= k < K0:

  with n = floor(k ln k), N = n-1 and M_x = number of colours missing among N independent children (each child shows no colour with
  probability x, otherwise a uniform colour), tau(x) = P(M_x>=2)/P(M_x=2), the inequality

        tau(x) > (2/k)(1 + N x)   for all x in [0,1]                                                 (*)

  holds.  (*) is equivalent to x g'(x) < g(x) for g = g_{n+1,k}, the hypothesis of Theorem A of blind_reconstruction_A.md.

tau is nondecreasing in x (proved in the text), so it is enough to find 0 = x_0 < x_1 < ... with tau(x_i) > (2/k)(1+N x_{i+1}).
P(M>=2) and P(M=2) are bounded by partial sums of the alternating series with the binomial moments S_r = C(k,r)(1-r(1-x)/k)^N
(Bonferroni inequalities).  Integers with directed rounding only; floats are used to choose the x_i and for printing."""
import sys, math
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
B = 1000; ONE = 1 << B          # the binomials C(k,r) that occur are < 2^700
getcontext().prec = 60

def floor_k_ln_k(k):
    v = Decimal(k) * Decimal(k).ln(); n = int(v)
    assert min(v - n, n + 1 - v) > Decimal(10) ** -20
    return n

def pow_bounds(lo, hi, N):
    rl, rh = ONE, ONE
    for bit in bin(N)[2:]:
        rl = rl * rl >> B; rh = -((-rh * rh) >> B)
        if bit == '1': rl = rl * lo >> B; rh = -((-rh * hi) >> B)
    return rl, rh

def tau_lower(k, N, x):
    """rigorous lower bound (Fraction) for P(M_x>=2)/P(M_x=2); x a Fraction in [0,1)"""
    # P(M>=2) = sum_{r>=2} (-1)^r (r-1) S_r ;  P(M=2) = sum_{r>=2} (-1)^r C(r,2) S_r
    al = ah = bl = bh = 0; C = k; r = 1; best_a = best_b = None
    while r < k:
        r += 1; C = C * (k - r + 1) // r
        q = 1 - r * (1 - x) / k                                      # in [0,1]
        lo = (q.numerator * ONE) // q.denominator; hi = -((-q.numerator * ONE) // q.denominator)
        pl, ph = pow_bounds(lo, hi, N); sl, sh = C * pl, C * ph
        ca, cb = r - 1, r * (r - 1) // 2
        if r % 2 == 0: al += ca * sl; ah += ca * sh; bl += cb * sl; bh += cb * sh; best_b = bh      # partial sum ending with +: upper bound
        else: al -= ca * sh; ah -= ca * sl; bl -= cb * sh; bh -= cb * sl; best_a = al               # ending with -: lower bound
        if r >= 4 and cb * sh < ONE >> 160: break
    if r == k: best_a, best_b = al, bh                                # all terms: exact identities
    return Fr(best_a, best_b)

def verify(k, n, slack=Fr(1, 10**9), maxsteps=5000):
    N = n - 1; x = Fr(0); steps = 0; margin = None
    while True:
        t = tau_lower(k, N, x); steps += 1
        nxt = (t * k / 2 - 1) / N - slack                             # tau(x) > (2/k)(1+N nxt)
        if nxt >= 1: return steps
        nxt = min(nxt, x + Fr(k, 2 * N))                              # short steps: keeps the mean of M_x moderate
        nxt = Fr(int(nxt * 2**40), 2**40)
        assert nxt > x, (k, n, float(x), float(t)); assert steps < maxsteps
        assert t > Fr(2, k) * (1 + N * nxt)
        x = nxt

if __name__ == "__main__":
    K0 = int(sys.argv[1]) if len(sys.argv) > 1 else 2500
    tot = mx = 0
    for k in range(3, K0):
        n = floor_k_ln_k(k); s = verify(k, n); tot += s; mx = max(mx, s)
        if k <= 8 or k % 500 == 0: print(f"k={k}: n = floor(k ln k) = {n}, verified for d = n+1 = {n+1} with {s} points", flush=True)
    print(f"(*) verified for all 3 <= k < {K0} with n = floor(k ln k); {tot} evaluations, at most {mx} per k")
