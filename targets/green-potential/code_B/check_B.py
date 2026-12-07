"""Constants for constructor_B.md (perturbation of the glued pair of Theorem D).

Single-threaded, exact or high-precision arithmetic. Prints every number used in constructor_B.md.
"""
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 40

_mpf = mp.mpf


def M(x):
    if isinstance(x, Fr):
        return _mpf(x.numerator) / x.denominator
    return _mpf(x)

c0 = Fr(1, 3**6)
rho = c0 / 8
kappa = Fr(1, 100)
alpha = mp.log(2) / mp.log(3)


def eps(N):
    return c0**2 * Fr(1, 9**N) / 16


def lam(N):
    return Fr(1, 8**N)


def ell(N):
    return (c0 / 4) * Fr(1, 24**N)


def uN(N):
    return eps(N) / 16


def aN(N):
    return kappa * N**2 * Fr(1, 8**N)


def bN(N):
    return kappa * M(2) ** (-M(N) / 2)


def Xi_over_8N(N):
    t1 = 2 * mp.sqrt(2) * M(aN(N) / ell(N)) / M(8) ** N
    t2 = 4 / mp.pi * bN(N)
    t3 = 16 / mp.pi * M(kappa) * M(2) ** N / M(8) ** N
    return t1 + t2 + t3, (t1, t2, t3)


print("=== Section 2: geometry ===")
ok = True
for N in range(1, 61):
    # B_N disjoint from B_{N+1}: gap = 2^{-N}/8 - (25/128) 8^{-N}
    gap = Fr(1, 2**N) / 8 - Fr(25, 128) * Fr(1, 8**N)
    ok &= gap >= Fr(39, 512) * Fr(1, 2**N)
    # A_N inside B_N
    ok &= Fr(1, 8**N) <= Fr(1, 2 ** (N + 2))
    # dips: 2*ell_N < 2*c0*lam*3^{-N} (disjoint), ell_N >= 2*lam*eps (atom deep inside), ell_N <= lam/16 (dip in L_N)
    ok &= 2 * ell(N) < 2 * c0 * lam(N) * Fr(1, 3**N)
    ok &= ell(N) >= 2 * lam(N) * eps(N)
    ok &= ell(N) <= lam(N) / 16
    # ordering u_N <= a_N <= b_N <= kappa
    ok &= uN(N) <= aN(N)
    ok &= M(aN(N)) <= bN(N)
    ok &= bN(N) <= M(kappa)
    # rho/3 < 1/16 (cone stays inside L_N margins)
ok &= rho / 3 < Fr(1, 16)
print("geometric inequalities for N=1..60:", ok)

print("\n=== Section 3: integrability of U^{-1} ===")
S_dips = sum(M((2**N - 1) * 2 * ell(N) / uN(N)) for N in range(1, 400))
bound_dips = M(128 / c0) * 3
S_A = sum(M(Fr(25, 8) * Fr(1, 8**N) / aN(N)) for N in range(1, 4000))
S_B = sum(((M(9) / 8) * M(8) ** (-N) + M(2) ** (-N - 1)) / bN(N) for N in range(1, 400))
print("sum over dips of 2 ell_N/u_N   =", mp.nstr(S_dips, 8), " <= 384/c0 =", mp.nstr(bound_dips, 8))
print("sum |A_N|/a_N                  =", mp.nstr(S_A, 8), " (limit (25/8)(pi^2/6)/kappa =",
      mp.nstr(M(25) / 8 * mp.pi**2 / 6 / kappa, 8), ")")
print("sum |B_N|/b_N                  =", mp.nstr(S_B, 8))
print("pi/kappa (rest of the line)    =", mp.nstr(mp.pi / kappa, 8))
total = S_dips + S_A + S_B + mp.pi / kappa
print("int U^{-1} dt/(1+t^2) <=", mp.nstr(total, 8), "; int u^{-1} dm <=", mp.nstr(total / mp.pi, 8))

print("\n=== Section 4: cross pairs ===")
CV = 2 * (16 / M(c0) ** 2) ** (1 - alpha)
print("C_V = 2 (16/c0^2)^(1-alpha) =", mp.nstr(CV, 8))
loc_uv = max(CV * M(aN(m)) * (M(9) / 4) ** m for m in range(1, 200))
print("max_M C_V (9/4)^M a_M        =", mp.nstr(loc_uv, 8))
far_uv = sum(2 * bN(m) + 8 * M(kappa) * M(4) ** (-m) for m in range(1, 400))
print("sum_M (2 b_M + 8 kappa 4^-M) =", mp.nstr(far_uv, 8))
Buv2 = 2 * loc_uv + 2 / mp.pi**2 * far_uv
print("B_uv^2 <=", mp.nstr(Buv2, 8))
far_wu = sum(M(72) / 5 * (M(Fr(1, 8**N) * aN(N) / ell(N)) + bN(N) + 4 * M(kappa) * M(4) ** (-N))
             for N in range(1, 400))
print("sum_N (72/5)[8^-N a_N/l_N + b_N + 4 kappa 4^-N] =", mp.nstr(far_wu, 8))
Bwu2 = 2 * M(1) / 32 + 2 / mp.pi**2 * far_wu
print("B_wu^2 <=", mp.nstr(Bwu2, 8))
print("B_uu^2 <=", mp.nstr(M(kappa) ** 2, 8))

print("\n=== Section 5: the cone condition Xi_N <= 8^N/25 ===")
N0 = None
for N in range(1, 41):
    tot, parts = Xi_over_8N(N)
    flag = tot <= M(1) / 25
    if flag and N0 is None:
        N0 = N
    if N <= 20 or N % 5 == 0:
        print(f"N={N:2d}: Xi_N/8^N = {mp.nstr(tot, 6):>12}  parts {[mp.nstr(p, 4) for p in parts]}  <=1/25: {flag}")
print("first N with Xi_N <= 8^N/25:", N0)
mono = all(Xi_over_8N(N + 1)[0] <= Xi_over_8N(N)[0] for N in range(3, 200))
print("Xi_N/8^N decreasing for N>=3:", mono)
print("196*(3/8)^14 =", mp.nstr(196 * (M(3) / 8) ** 14, 8))
print("8 sqrt2 kappa / c0 =", mp.nstr(8 * mp.sqrt(2) * M(kappa) / M(c0), 8))
print("pi rho^2/225 =", mp.nstr(mp.pi * M(rho) ** 2 / 225, 6))
print("25 pi/192 =", mp.nstr(25 * mp.pi / 192, 6), "; 25pi/(16*32*sqrt2) =", mp.nstr(25 * mp.pi / (16 * 32 * mp.sqrt(2)), 6),
      "; pi/16 =", mp.nstr(mp.pi / 16, 6))
print("2 + 25pi/(512 sqrt2) + pi/16 =", mp.nstr(2 + 25 * mp.pi / (512 * mp.sqrt(2)) + mp.pi / 16, 6))
c4 = M(128) / (15625 * mp.pi**2)
cstar = mp.pi * c4 * M(rho) / (27 * mp.sqrt(2))
print("c_star =", mp.nstr(cstar, 6), "; (24/65) c_star =", mp.nstr(cstar * 24 / 65, 6))
