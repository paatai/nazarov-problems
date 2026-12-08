"""Independent recomputation of the constants of constructor_B (audit B). Single-threaded, mpmath only.

Differences from code_B/constants_B.py:
  * p_alpha(x) = int_0^x (1+t^2)^(-alpha) dt is computed from the regularized incomplete beta function,
        p_alpha(x) = (1/2) B(u; 1/2, alpha - 1/2),  u = x^2/(1+x^2)   (substitution u = t^2/(1+t^2)),
    not from 2F1;
  * the integral int_1^oo Psi''(x) b(x) dx is computed twice: directly (with the substitution x = e^y), and after an
    integration by parts, int_1^oo Psi'' b = -Psi'(1) b(1) - int_1^oo Psi'(x) b'(x) dx, with b' written out by hand.
Also recomputes Lemma B.4's lambda_0/Y bookkeeping identity, Remark B.8's numbers and Prop. B.10's constants.
"""
import mpmath as mp

mp.mp.dps = 30
half = mp.mpf(1) / 2


def consts(a):
    a = mp.mpf(a)
    m = half * mp.beta(half, a - half)
    p = lambda x: half * mp.betainc(half, a - half, 0, x * x / (1 + x * x))
    dp = lambda x: (1 + x * x) ** (-a)
    q1 = mp.quad(lambda t: (1 - t) * (1 + t * t) ** (-a), [0, 1])
    A1 = 1 / (2 * q1)
    b = lambda x: 2 * m ** 2 / (p(x) ** 2 * x)
    db = lambda x: -2 * m ** 2 / (p(x) ** 2 * x) * (2 * dp(x) / p(x) + 1 / x)
    B1 = b(mp.mpf(1))
    Psi1 = lambda x: 2 * a * x * (1 + x * x) ** (a - 1)
    Psi2 = lambda x: 2 * a * (1 + x * x) ** (a - 2) * (1 + (2 * a - 1) * x * x)
    # direct, x = e^y
    I_direct = mp.quad(lambda y: Psi2(mp.e ** y) * b(mp.e ** y) * mp.e ** y, [0, 1, 3, 10, 30, 100, mp.inf])
    # integration by parts (boundary term at infinity vanishes since Psi' b ~ 4 a x^(2a-2) -> 0)
    I_parts = -Psi1(mp.mpf(1)) * B1 - mp.quad(lambda y: Psi1(mp.e ** y) * db(mp.e ** y) * mp.e ** y,
                                              [0, 1, 3, 10, 30, 100, mp.inf])
    sig = (2 ** a - 1) * A1 + (1 - (1 - a) * 2 ** a) * min(A1, B1) + I_direct
    C = 2 * m * mp.sqrt(2 * sig)
    return dict(m=m, p1=p(mp.mpf(1)), q1=q1, A1=A1, B1=B1, I_direct=I_direct, I_parts=I_parts, sigma=sig, C=C,
                s_opt=mp.sqrt(2 * sig), nonunif=m * mp.sqrt(2 * sig))


def main():
    a = mp.mpf(3) / 4
    d = consts(a)
    # cross-check p against plain quadrature
    p_q = mp.quad(lambda t: (1 + t * t) ** (-a), [0, 1])
    print("alpha = 3/4")
    for k in ["m", "p1", "q1", "A1", "B1", "I_direct", "I_parts", "sigma", "s_opt", "C", "nonunif"]:
        print(f"  {k:9s} = {mp.nstr(d[k], 15)}")
    print(f"  p(1) by plain quadrature = {mp.nstr(p_q, 15)}; m closed form (sqrt(pi)/2)G(a-1/2)/G(a) = "
          f"{mp.nstr(mp.sqrt(mp.pi)/2*mp.gamma(a-half)/mp.gamma(a), 15)}")
    # optimization over alpha
    f = lambda al: consts(al)["C"]
    print("\nC(alpha) = 2 m sqrt(2 sigma) on a grid:")
    for al in [0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.82, 0.84, 0.86, 0.88, 0.9, 0.95, 0.98]:
        print(f"  alpha = {al:.2f}: sigma = {mp.nstr(consts(al)['sigma'], 10)}, C = {mp.nstr(f(al), 10)}")
    lo, hi = mp.mpf("0.80"), mp.mpf("0.88")
    for _ in range(60):
        x1, x2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(x1) < f(x2):
            hi = x2
        else:
            lo = x1
    ao = (lo + hi) / 2
    do = consts(ao)
    print(f"\noptimum alpha = {mp.nstr(ao, 10)}, sigma = {mp.nstr(do['sigma'], 12)}, m = {mp.nstr(do['m'], 12)}, "
          f"C = {mp.nstr(do['C'], 12)}, check alpha=0.8407: C = {mp.nstr(f(mp.mpf('0.8407')), 12)}")
    # Lemma B.4 bookkeeping: with Y >= 8m/(p1 theta b0) and sqrt(lam0) = 3 theta^2 b0^2 s p1 Y/(128 sqrt 2):
    th, b0, s = mp.mpf("0.3"), mp.mpf("0.07"), d["s_opt"]
    Y = max(mp.sqrt(2) * s, 8 * d["m"] / (d["p1"] * th * b0))
    lam0 = (3 * th ** 2 * b0 ** 2 * s * d["p1"] * Y / (128 * mp.sqrt(2))) ** 2
    defect = 16 * d["m"] ** 2 / (d["p1"] ** 2 * Y ** 2) + 32 * mp.sqrt(2) * mp.sqrt(lam0) / (s * d["p1"] * Y)
    print(f"\nLemma B.4 defect bound at lam = lam0 (theta=0.3, b0=0.07): {mp.nstr(defect, 12)} vs theta^2 b0^2 = "
          f"{mp.nstr(th**2*b0**2, 12)}")
    # Remark B.8
    t20 = mp.atan(20)
    lhs = mp.pi ** 2 / (40 * t20 ** 2) + 8 * mp.sqrt(mp.mpf("9e-8")) / t20
    print(f"Remark B.8: bound {mp.nstr(mp.pi**2/(40*t20**2), 8)} + {mp.nstr(8/t20, 8)} sqrt(lam) = {mp.nstr(lhs, 8)} "
          f"at lam = 9e-8, vs 1/pi - 20*0.0105 = {mp.nstr(1/mp.pi - 20*mp.mpf('0.0105'), 8)}")
    # Remark B.6 constant
    c1 = mp.pi / 4 - mp.log(2) / 2
    c2 = 1 / (2 * c1)
    print(f"Remark B.6: 2 pi (33 + 2 c2) = {mp.nstr(2*mp.pi*(33+2*c2), 8)}, 2 pi * 32 = {mp.nstr(64*mp.pi, 8)}")
    # Prop. B.10
    print(f"Prop. B.10: 3/(sqrt2 pi) = {mp.nstr(3/(mp.sqrt(2)*mp.pi), 8)}, sqrt2/pi = {mp.nstr(mp.sqrt(2)/mp.pi, 8)}")


if __name__ == "__main__":
    main()
