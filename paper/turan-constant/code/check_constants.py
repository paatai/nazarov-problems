"""Rigorous (Arb ball arithmetic) checks of the numerical constants used in the proofs
(Sections 1, 4, 6, 7 and Appendix A).

Every line prints a claimed inequality and whether it is certified by ball arithmetic.
Run: python3 -B check_constants.py > check_constants.txt
"""
from fractions import Fraction

from flint import arb, ctx, fmpq

ctx.prec = 128
PI = arb.pi()


def Q(s):
    f = Fraction(s)
    return arb(fmpq(f.numerator, f.denominator))


def show(label, lhs, rhs):
    ok = bool(lhs < rhs)
    print(f"[{'OK' if ok else 'FAIL'}] {label}:  {lhs.str(10)}  <  {rhs.str(10)}")
    return ok


results = []
print("Theorem A")
results.append(show("3 sqrt(pi) + 1 < 6.4", 3 * PI.sqrt() + 1, Q("6.4")))
results.append(show("(log 4 + 3)/pi + 3/(2 sqrt(pi)) < 2.3",
                    (arb(4).log() + 3) / PI + 3 / (2 * PI.sqrt()), Q("2.3")))
print("   (Corollary A1: 6.4 + 2.3 = 8.7.)")


def A_exponent(kappa, theta):
    """6.4 theta + kappa (2.3 + (2/pi) log(1 + 1/(4 theta)))."""
    return Q("6.4") * theta + kappa * (Q("2.3") + 2 / PI * (1 + 1 / (4 * theta)).log())


k, th = Q("0.057"), Q("0.00555")
e = A_exponent(k, th)
results.append(show("kappa = 0.057, theta = 0.00555: exponent < 1 - log 2", e, 1 - arb(2).log()))
results.append(show("4 exp(exponent) < 5.431", 4 * e.exp(), Q("5.431")))
results.append(show("5.431 < 2e", Q("5.431"), 2 * arb(1).exp()))
k = Q("0.105")
results.append(show("A(0.105) < 4e  [A(kappa) = 4 exp(kappa(8.7 + (2/pi) log(1 + 1/(4 kappa))))]",
                    4 * (k * (Q("8.7") + 2 / PI * (1 + 1 / (4 * k)).log())).exp(), 4 * arb(1).exp()))

print("\nProposition H, sup_J |p_h| <= 1 for 0 < h <= 0.0065 (s = 2/3 - h, G = (3/4) h^(2/3), Omega = 5 h^(-2/3))")
h = Q("0.0065")
s = Fraction(2, 3) - Fraction("0.0065")
s_arb = Q(str(s.numerator) + "/" + str(s.denominator))
results.append(show("15/(4s) <= 5.681 for s >= 2/3 - 0.0065", 15 / (4 * s_arb), Q("5.681")))
results.append(show("5.681 < 2 pi", Q("5.681"), 2 * PI))
results.append(show("(9/2)(3/4 - pi s/5) h^(2/3) at h = 0.0065  <  1 - cos(5.681)",
                    Q("4.5") * (Q("0.75") - PI * s_arb / 5) * (h.log() * 2 / 3).exp(), 1 - Q("5.681").cos()))
results.append(show("27/8 < 50/pi^2", Q("27/8"), 50 / PI ** 2))

print("\nProposition H, comparison with T_2(1 + h) = 1 + 4h + 2h^2")
g = lambda x: Q("0.75") * (x.log() * 2 / 3).exp() - 4 * x - 2 * x * x
results.append(show("4h + 2h^2 < (3/4) h^(2/3) at h = 0.0065", 4 * h + 2 * h * h, Q("0.75") * (h.log() * 2 / 3).exp()))
lo, hi = Q("0.0065"), Q("0.0066")
for _ in range(60):
    mid = (lo + hi) / 2
    if bool(g(mid) > 0):
        lo = mid
    elif bool(g(mid) < 0):
        hi = mid
    else:
        break
print(f"   root h_1 of (3/4) h^(2/3) = 4h + 2h^2 lies in [{lo.str(12)}, {hi.str(12)}]")
print("   (the bracket (3/4) - 4 h^(1/3) - 2 h^(4/3) is decreasing, so (3/4) h^(2/3) > T_2(1 + h) - 1 exactly for h < h_1)")

print("\nProposition H, all n >= 3 (m = n - 1 >= 2, 0 < h < 0.16 m^(-6))")
results.append(show("m sqrt(2h) < sqrt(0.32)/m^2 <= sqrt(0.32)/4 < 0.1415", Q("0.32").sqrt() / 4, Q("0.1415")))
results.append(show("cosh(0.1415) < 1.0101", Q("0.1415").cosh(), Q("1.0101")))
results.append(show("0.16 < (0.75/1.0101)^3, so 1.0101 m^2 h < (3/4) h^(2/3)", Q("0.16"), (Q("0.75") / Q("1.0101")) ** 3))

print("\nExample 6.2, p(t) = t + c e^{i Omega (t - 1.4)}, c = 0.04, Omega = 15 pi/2")
c, Om = Q("0.04"), 15 * PI / 2
results.append(show("-2 + 4c + 2 c^2 Omega^2 < 0", -2 + 4 * c + 2 * c * c * Om * Om, arb(0)))
print("   e^{-0.4 i Omega} = e^{-3 pi i} = -1 and e^{-2.4 i Omega} = e^{-18 pi i} = 1 (exact).")


def A_of(kappa):
    return 4 * (kappa * (Q("8.7") + 2 / PI * (1 + 1 / (4 * kappa)).log())).exp()


print("\nSection 1.3 and Remark 4.2: comparison with 2e")
E2 = 2 * arb(1).exp()
results.append(show("A(0.0303) < 2e", A_of(Q("0.0303")), E2))
print(f"   (information: A(0.0304) = {A_of(Q('0.0304')).str(10)} > 2e = {E2.str(10)}: "
      f"{bool(A_of(Q('0.0304')) > E2)})")


def c_const(n):
    """c_n = 2^(n/(n-1)) (n-1) / ((n-1)!)^(1/(n-1)), via log Gamma."""
    k = arb(n - 1)
    return (arb(2).log() * n / k + k.log() - arb(n).lgamma() / k).exp()


print("\nAppendix A: c_n = 2^(n/(n-1)) (n-1)/((n-1)!)^(1/(n-1))")
results.append(show("c_2 = 4 is < 4.0000001", c_const(2), Q("4.0000001")))
results.append(show("c_3 = 4 is < 4.0000001", c_const(3), Q("4.0000001")))
results.append(show("c_10 < 4.69", c_const(10), Q("4.69")))
results.append(show("c_100 < 5.30", c_const(100), Q("5.30")))
print(f"   (information: c_10 = {c_const(10).str(8)}, c_100 = {c_const(100).str(8)}, "
      f"c_1000 = {c_const(1000).str(8)})")
bad = [n for n in range(2, 4308) if not bool(c_const(n) < Q("5.431"))]
ok = not bad
results.append(ok)
print(f"[{'OK' if ok else 'FAIL'}] c_n < 5.431 for 2 <= n <= 4307  (exceptions: {bad[:5]})")
print(f"   (information: c_4308 = {c_const(4308).str(10)} > 5.431: {bool(c_const(4308) > Q('5.431'))})")


def P(m, n):
    """Makai--de Bruijn factor P_{m,n} = sum_{j<n} 2^j binom(m+j, j) (exact integer)."""
    from math import comb
    return sum(2 ** j * comb(m + j, j) for j in range(n))


ok = all(P(m, 2) == 2 * m + 3 and P(m, 3) == 2 * (m + 2) ** 2 - 1 for m in range(0, 2001))
results.append(ok)
print(f"[{'OK' if ok else 'FAIL'}] P_(m,2) = 2m + 3 and P_(m,3) = T_2(m + 2) = 2(m + 2)^2 - 1 for 0 <= m <= 2000 "
      "(exact integers; both are polynomial identities)")

print("\nAppendix A, ratios r <= 2 (information: the proof is analytic). On (1 + m/K, 1 + (m+1)/K] the bound")
print("   (A.3) is P_(m,n); check P_(m,n) <= e (4 (1 + m/K))^K for 0 <= m <= K - 1, K = n - 1, 2 <= n <= 80.")
ok = True
for n in range(2, 81):
    K = n - 1
    for m in range(0, K):
        if not bool(arb(P(m, n)) <= arb(1).exp() * (4 * (1 + Q(f"{m}/{K}"))) ** K):
            ok = False
print(f"   holds: {ok}")
rho = lambda r: 2 * r - 1 + 2 * (r * r - r).sqrt()
results.append(show("rho(2) = 3 + 2 sqrt 2 < 5.83", rho(arb(2)), Q("5.83")))
print("   information: rho(r) < 2 r^r/(r-1)^(r-1) (proved in Appendix A); values at a few r:")
for rs in ["1.001", "1.01", "1.1", "1.5", "2", "3", "10"]:
    r = Q(rs)
    cl = 2 * (r * r.log() - (r - 1) * (r - 1).log()).exp()
    print(f"     r = {rs:>5}: rho(r) = {rho(r).str(6)},  2r^r/(r-1)^(r-1) = {cl.str(6)},  rho(r)^4 = {(rho(r) ** 4).str(6)}")

print("\nAll certified:", all(results))
