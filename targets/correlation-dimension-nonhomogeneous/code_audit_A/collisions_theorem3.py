# Curated by Paata Ivanisvili
# Finite exact certificates for Theorems 3 and 3' that use neither first-return words, nor generating
# functions, nor a limit M -> infinity.
# For even n take ALL words w of length n of the first system with n/2 letters of ratio 1/16 and n/2 of
# ratio 1/36, and ALL words v of length n of the second system.  All maps f_w(x)+g_v(y) have ratio 24^-n
# and all weights are equal to (p_a p_b)^(n/2) 2^-n.  For a fixed type xi in {a,b}^n the digits
# (e,e') in {0,1}^n x {0,1}^n give 4^n maps;  M(xi) = (sum of squares of multiplicities)/4^n is computed
# EXACTLY from the number of weighted solutions of
#    sum_j ( lambda_{xi_1..xi_{j-1}} d_j + 24^-(j-1) d'_j ) = 0,   d, d' in {-1,0,1} with weights 1,2,1.
# Lemma A (q=2) with these maps:  D_+(nu) <= tau+tau'+log z_n/log 24,  z_n^2 = 1/((1-delta^2) S_n^(2/n)),
# S_n = 2^-n sum_xi M(xi).  So a gain is certified as soon as (1-delta^2)^(n/2) S_n > 1.
from fractions import Fraction as F
from itertools import combinations
from math import comb, log
import sys

nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
W = {-1: 1, 0: 2, 1: 1}
DELTA_UP = F(17702, 100000)          # delta = 0.177013... < DELTA_UP (constants_exact.py)


def M(xi):
    n = len(xi)
    la, lv = [], []                   # positions multiplied by 2^(4n) 3^(2n): integers
    a2, a3, v2, v3 = 4 * n, 2 * n, 4 * n, 2 * n
    for t in xi:
        la.append(2 ** a2 * 3 ** a3); lv.append(2 ** v2 * 3 ** v3)
        if t: a2 -= 4
        else: a2 -= 2; a3 -= 2
        v2 -= 3; v3 -= 1
    tail = [0] * (n + 1)
    for j in range(n - 1, -1, -1): tail[j] = tail[j + 1] + la[j] + lv[j]
    st = {0: 1}
    for j in range(n):
        ns = {}
        for s, c in st.items():
            for d in (-1, 0, 1):
                for e in (-1, 0, 1):
                    x = s + d * la[j] + e * lv[j]
                    if abs(x) <= tail[j + 1]:
                        ns[x] = ns.get(x, 0) + c * W[d] * W[e]
        st = ns
    return F(st.get(0, 0), 4 ** n)


# lower bound that follows from Step 4 of the text: u_k = coefficient of x^k in 1/(1-(3/2)F(x)),
# F(x) = 1-(1-x)^(1/2) = first-return series of simple random walk
f = [F(0)] + [F(comb(2 * k, k), (2 * k - 1) * 4 ** k) for k in range(1, 40)]
u = [F(1)]
for k in range(1, 40): u.append(sum(F(3, 2) * f[j] * u[k - j] for j in range(1, k + 1)))
print(" n  types   S_n           S_n/u_(n/2)  Thm 3: bound for D_+ (identity .656799)   Thm 3': bound (identity .659321)")
for n in range(2, nmax + 1, 2):
    tot = F(0); cnt = 0
    for A in combinations(range(n), n // 2):
        s = set(A); tot += M([i in s for i in range(n)]); cnt += 1
    S = tot / 2 ** n
    assert cnt == comb(n, n // 2) and S >= u[n // 2]
    S1 = S * (1 - DELTA_UP ** 2) ** (n // 2)
    b3 = 0.656798513809 - log(float(S)) / n / log(24); b3p = 0.659321489356 - log(float(S1)) / n / log(24)
    print(f"{n:2d} {cnt:6d}  {float(S):.9f}   {float(S/u[n//2]):.6f}    {b3:.6f} {'CERTIFIED' if S > 1 else '         '}                    {b3p:.6f} {'CERTIFIED' if S1 > 1 else ''}", flush=True)
