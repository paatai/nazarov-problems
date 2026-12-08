"""Independent recomputation of the constants of version 2 (audit 2).

Recomputes from the formulas printed in the paper:
  A_s (Lemma 9.2), eta_* , c_1, C_* (Theorem 2), lambda_0, a_0, b_0 (Corollary 11.2),
  Z_s, tau_{s,a}, lambda (Theorem 12.5(a)), b_*(s) (Section 1.4) by bounded scalar optimization,
  and checks the elementary inequalities used in the proofs.
"""
import math
from scipy.optimize import minimize_scalar
import mpmath as mp

mp.mp.dps = 40


def A(s):
    g = 1 - s / 2
    return 1 + 2 ** (4 + s) / ((1 - 2 ** (-g)) * (1 - 2 ** (-g / 2)) ** 2)


def A_improved(s):
    return 1 + 9 * 2 ** (s + 4) / (1 - 2 ** (s - 2))


def Aprime(s):
    g = s / 2 - 1
    return max(2 ** (s + 6), 2 ** (2 * s + 5) / ((1 - 2 ** (-g)) * (1 - 2 ** (-g / 2)) ** 2))


def eta_star(s):
    return min(2 ** (-s) / 14, (2 ** (-2 - s) / (0.25 + 6 * 2 ** (-s) * A(s))) ** 0.5)


def Z(s):
    return 2 ** (2 + s) * (13 * 2 ** (s - 1) + 26)


def quotient(a, s):
    th = (s - 2) / (1 - a * s)
    return a / (1 + (s - a) * (1 + (2 + a) * th))


def bstar(s):
    if s <= 2:
        return (s - 1) / (s + 3), None
    r = minimize_scalar(lambda a: -quotient(a, s), bounds=(1e-12, 1 / s - 1e-12), method="bounded",
                        options={"xatol": 1e-14})
    # refine with a dense grid around the optimum as a cross-check
    best = max((quotient(a, s), a) for a in [r.x * (1 + k * 1e-4) for k in range(-200, 201)] if 0 < a < 1 / s)
    return max(-r.fun, best[0]), r.x


print("== Lemma 9.2 / Remark 9.7(a) ==")
for s in [0.5, 1.2, 1.5, 1.8, 1.9, 1.95, 1.99]:
    print(f"s={s}: A_s={A(s):.6g}  (2-s)^3*A_s={(2-s)**3*A(s):.4g}  improved={A_improved(s):.6g}  (2-s)*improved={(2-s)*A_improved(s):.4g}")
print("15/8 threshold: 2*8^(s-2)-1 >= 1/2  iff s >=", 2 + math.log(0.75) / math.log(8))

print("\n== Theorem 2 constants ==")
for s in [1.1, 1.5, 1.9, 1.99]:
    e = eta_star(s)
    c1 = 1 / (s * 2 ** (2 * s + 3))
    Cs = s * (s + 1) * 2 ** (2 * s + 4)
    print(f"s={s}: eta*={e:.6g}  eta*/(2-s)^1.5={e/(2-s)**1.5:.4g}  c1={c1:.6g}  C*={Cs:.6g}  "
          f"2^(3s+4)<=C*: {2**(3*s+4) <= Cs}  eta*<1/16: {e < 1/16}")
# 2^s <= s(s+1) on [1,2]
print("min over [1,2] of s(s+1)-2^s:", min(s * (s + 1) - 2 ** s for s in [1 + k / 10000 for k in range(10001)]))

print("\n== Corollary 11.2 / Remark 11.3 ==")
s = 1.5
lam0 = s * (s + 2) * 2 ** (2 * s + 5)
a0 = math.log(1 + eta_star(s)) / math.log(lam0 / 2)
b0 = a0 / (1 + s - a0)
print(f"s=1.5: lambda0={lam0}  a0={a0:.4g}  b0={b0:.4g}")
for s in [1.01, 1.5, 1.99]:
    lam0 = s * (s + 2) * 2 ** (2 * s + 5)
    Cs = s * (s + 1) * 2 ** (2 * s + 4)
    print(f"  s={s}: lambda0>(3s+4)/c1: {lam0 > (3*s+4)*s*2**(2*s+3)}  lambda0>C*: {lam0 > Cs}  lambda0>=16: {lam0>=16}")

print("\n== Theorem 12.5(a): tau and lambda for s=1.5, a=0.2 (log10) ==")
s, a = 1.5, 0.2
base = mp.mpf(Z(s)) + 27 * mp.mpf(2) ** (s + 1) * mp.mpf(A(s))
tau = mp.mpf(base) ** (1 / mp.mpf(s - 1 - 2 * a))
lam = (3 * s + 4) * s * mp.mpf(2) ** (2 * s + 3) * (1 + 6 * tau ** (2 + a))
print(f"Z_1.5={Z(s):.6g}  base={float(base):.6g}  log10 tau={float(mp.log10(tau)):.3f}  log10 lambda={float(mp.log10(lam)):.3f}")

print("\n== b_*(s) ==")
for s in [1.5, 2.0, 2.01, 2.1, 2.5, 3.0, 4.0, 6.0]:
    b, amax = bstar(s)
    astar = min((s - 1) / 2, 1 / s)
    print(f"s={s}: b*={b:.6g}  argmax a={amax}  a*={astar:.6g}  b*<a*<s/2: {0 < b < astar < s/2}")
# limit s -> 2+ : sup_{a<1/2} a/(3-a) = 1/5
print("s=2 formula of the s>2 case, sup over a<1/2 of a/(3-a) ->", 0.5 / 2.5)

print("\n== Proposition 10.8 numerics ==")
print("log2(1/0.6)*2 =", 2 * math.log2(1 / 0.6), " 1/ln2 =", 1 / math.log(2))
print("log2(1e4) =", math.log2(1e4))
print("1.5e-8*(256+215040) =", 1.5e-8 * (256 + 215040), " 12800*16.8 =", 12800 * 16.8)
for s in [2.1, 2.5, 3, 4, 6]:
    Ap = Aprime(s)
    c2 = min(2 ** (1 - s) / 42, (2 ** (1 - s + s / (s - 1)) / (84 * Ap)) ** ((s - 1) / s))
    t1 = 3.5 * c2
    t3 = 7 * Ap * 2 ** (-s / (s - 1)) * c2 ** (s / (s - 1))
    print(f"s={s}: A'_s={Ap:.4g} c2={c2:.4g}  3.5*c2/(2^(1-s)/12)={t1/(2**(1-s)/12):.4f}  7A'2^(-s/(s-1))c2^(s/(s-1))/(2^(1-s)/12)={t3/(2**(1-s)/12):.4f}")

print("\n== Corollary 9.12 monotonicity for s=2 ==")
print("26112 - 12800/ln2 =", 26112 - 12800 / math.log(2))

print("\n== Proposition 12.1 elementary inequalities ==")
for s in [1.05, 1.5, 1.99, 2.0, 2.5, 4.0]:
    astar = min((s - 1) / 2, 1 / s)
    ok = True
    for k in range(1, 1000):
        a = astar * k / 1000
        ok &= (4 ** a <= 2) and (2 ** (2 * a + 2 - s) <= 2 + 1e-12) and (9 * 2 ** a <= 13) and (4 * 2 ** a <= 6) \
            and ((s - 1) / (s - 1 - a) <= 2 + 1e-12) and (3 ** a < 2) and (3 ** (2 * a) <= 3)
        if s > 2:
            ok &= 3 ** (a * s / (s - 1)) <= 3
    print(f"s={s}: all elementary inequalities hold for 0<a<a*: {ok}")
