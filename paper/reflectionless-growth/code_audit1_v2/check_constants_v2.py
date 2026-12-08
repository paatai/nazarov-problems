"""Paper audit 1, version 2: independent recomputation of the constants of Sections 1.4 and 9-12.

Evidence only. numpy and scipy; runs in well under a second.
"""
import math

import numpy as np
from scipy.optimize import minimize_scalar


def A(s):
    g = 1 - s / 2
    return 1 + 2 ** (4 + s) / ((1 - 2 ** (-g)) * (1 - 2 ** (-g / 2)) ** 2)


def A_improved(s):
    return 1 + 9 * 2 ** (s + 4) / (1 - 2 ** (s - 2))


def Ap(s):
    g = s / 2 - 1
    return max(2 ** (s + 6), 2 ** (2 * s + 5) / ((1 - 2 ** (-g)) * (1 - 2 ** (-g / 2)) ** 2))


def eta_star(s):
    return min(2 ** (-s) / 14, math.sqrt(2 ** (-2 - s) / (0.25 + 6 * 2 ** (-s) * A(s))))


def Z(s):
    return 2 ** (2 + s) * (13 * 2 ** (s - 1) + 26)


def quotient(a, s):
    th = (s - 2) / (1 - a * s)
    return a / (1 + (s - a) * (1 + (2 + a) * th))


print("== Section 1.4 / Remark 9.7(a) / Theorem 2 / Remark 10.10 / Corollary 11.2, s = 1.5")
s = 1.5
lam0 = s * (s + 2) * 2 ** (2 * s + 5)
a0 = math.log(1 + eta_star(s)) / math.log(lam0 / 2)
b0 = a0 / (1 + s - a0)
print(f"A_1.5 = {A(s):.6e}   eta_*(1.5) = {eta_star(s):.6e}   C_* = {s*(s+1)*2**(2*s+4):.3f}")
print(f"lambda_0(1.5) = {lam0:.4f}   a_0 = {a0:.6e}   b_0 = {b0:.6e}")
print(f"lambda_0 > C_*: {lam0 > s*(s+1)*2**(2*s+4)};  lambda_0/((3s+4)s2^(2s+3)) = {lam0/((3*s+4)*s*2**(2*s+3)):.4f} (> 1 needed)")

print("\n== asymptotics as s -> 2-: A_s (2-s)^3, eta_* (2-s)^(-3/2), A_improved (2-s)")
for s in [1.9, 1.99, 1.999, 1.9999]:
    print(f"s={s}: A_s(2-s)^3 = {A(s)*(2-s)**3:.4f}  eta_*(2-s)^-1.5 = {eta_star(s)*(2-s)**-1.5:.5f}"
          f"  A_impr(2-s) = {A_improved(s)*(2-s):.3f}  1/(2(2-s)) = {1/(2*(2-s)):.1f}  A_impr = {A_improved(s):.1f}")

print("\n== Remark 9.7(a): 2*8^(s-2) - 1 >= 1/2  iff  s >= ", 2 + math.log(0.75) / math.log(8), "(paper: 15/8 = 1.875)")
print("   uniform-segment median ratio at s=1.95:", ((1/4)**0.05 + (3/4)**0.05 - 1) / (0.95 * 0.05))

print("\n== Lemma 9.9: exact power 2^(3s/4+1) vs paper's 2^(s+1/2), s >= 2")
for s in [2.0, 2.5, 3, 4, 6]:
    print(f"s={s}: 2^(3s/4+1) = {2**(3*s/4+1):.3f} <= 2^(s+1/2) = {2**(s+0.5):.3f}: {2**(3*s/4+1) <= 2**(s+0.5)+1e-12}")

print("\n== Corollary 9.12 (s = 2 monotonicity): 26112 - 12800/ln 2 =", 26112 - 12800 / math.log(2))

print("\n== Theorem 2, 8 <= lambda < 16: min over [1,2] of s(s+1) - 2^s =",
      min(t * (t + 1) - 2 ** t for t in np.linspace(1, 2, 100001)))

print("\n== Proposition 10.8 (s = 2) numbers")
print("   log2(1e4) =", math.log2(1e4), "; 2*log2(1/0.6) =", 2 * math.log2(1 / 0.6), "> 1/ln2 =", 1 / math.log(2))
print("   12800*16.8 =", 12800 * 16.8, "; 1.5e-8*(256+215040) =", 1.5e-8 * (256 + 215040))
worst = 0.0
for ell in np.concatenate([np.linspace(0, 50, 5001), np.logspace(1, 8, 200)]):
    e2 = 1e-4 * (1 + ell) ** -0.5
    k = 3 + ell + math.log2(1 / e2)
    val = 3.5 * e2 + 0.25 * e2 ** 2 + 1.5 * e2 ** 2 * (256 + 12800 * k)
    worst = max(worst, val)
    assert k <= 16.8 * (1 + ell) + 1e-12
print("   max over ell of the bracket in (a) (must be <= 1/8):", worst)
for s in [2.1, 2.5, 3, 4, 6, 10]:
    c2 = min(2 ** (1 - s) / 42, (2 ** (1 - s + s / (s - 1)) / (84 * Ap(s))) ** ((s - 1) / s))
    t3 = 7 * Ap(s) * 2 ** (-s / (s - 1)) * c2 ** (s / (s - 1))
    t1 = 3.5 * c2
    t2 = 2 ** (-1 - s) * c2 ** 2
    print(f"   s={s}: c_2 = {c2:.3e}; terms/(2^(1-s)/12) = {t1/(2**(1-s)/12):.3f}, {t2/(2**(1-s)/12):.2e}, {t3/(2**(1-s)/12):.3f}")

print("\n== Theorem 12.5(a), s = 1.5, a = 0.2")
s, a = 1.5, 0.2
tau = max(2, (Z(s) + 27 * 2 ** (s + 1) * A(s)) ** (1 / (s - 1 - 2 * a)))
lam = (3 * s + 4) * s * 2 ** (2 * s + 3) * (1 + 6 * tau ** (2 + a))
print(f"   Z_1.5 = {Z(s):.3f}; log10 tau = {math.log10(tau):.3f}; log10 lambda = {math.log10(lam):.3f}")

print("\n== Proposition 12.1(ii): (9/4) 2^a (4^a + 2^(2a+2-s)) <= 13 on the admissible (s,a)")
worst = 0.0
for s in np.linspace(1.0001, 8, 400):
    astar = min((s - 1) / 2, 1 / s)
    for a in np.linspace(1e-6, astar * (1 - 1e-9), 400):
        worst = max(worst, 2.25 * 2 ** a * (4 ** a + 2 ** (2 * a + 2 - s)))
print("   max =", worst, "; also 4*2^a <= 6 needs a <= log2(1.5) =", math.log2(1.5))

print("\n== b_*(s) for s > 2: bounded scalar maximization vs dense grid")
for s in [2.01, 2.1, 2.5, 3.0, 4.0, 6.0]:
    res = minimize_scalar(lambda a: -quotient(a, s), bounds=(1e-9, 1 / s - 1e-12), method="bounded",
                          options={"xatol": 1e-13})
    grid = np.linspace(1e-6, 1 / s - 1e-9, 2_000_001)
    q = grid / (1 + (s - grid) * (1 + (2 + grid) * (s - 2) / (1 - grid * s)))
    print(f"   s={s}: max = {-res.fun:.6f} at a = {res.x:.5f};  grid max = {q.max():.6f};  a_*(s) = {1/s:.4f}")
print("   s=1.5: (s-1)/(s+3) =", 0.5 / 4.5, ";  s=2:", 1 / 5)
print("   continuity at s = 2+: sup_a a/(3-a) on (0,1/2) =", 0.5 / 2.5)

print("\n== Theorem 1, case 1<s<2: a = b(1+s)/(1+b) gives a/(1+s-a) = b and a < (s-1)/2 iff b < (s-1)/(s+3)")
for s in [1.1, 1.5, 1.9]:
    for b in [0.5 * (s - 1) / (s + 3), 0.999 * (s - 1) / (s + 3)]:
        a = b * (1 + s) / (1 + b)
        print(f"   s={s} b={b:.5f}: a={a:.5f}, a/(1+s-a)={a/(1+s-a):.5f}, (s-1)/2={(s-1)/2:.5f}")
print("== case s = 2: b < 1/5, a in (3b/(1+b), 1/2), eps = a/b - 3 + a")
for b in [0.05, 0.19, 0.1999]:
    a = 0.5 * (3 * b / (1 + b) + 0.5)
    eps = a / b - 3 + a
    print(f"   b={b}: a={a:.5f}, a/(3-a)={a/(3-a):.5f} > b, eps={eps:.5f}, a/(3-a+eps)={a/(3-a+eps):.5f}")
