"""Symbolic (exact) verification of the algebraic identities used in the paper.

Run: python3 check_identities.py > check_identities.txt
The absolute value |xy| is handled by checking both signs: |xy| = sg * x * y with sg = +1 and sg = -1.
"""
import sympy as sp

a, b, m, eta, h, Q, T, Ts = sp.symbols("a b m eta h Q T Ts", positive=True)
x, y, d, f1, f2, tau, tm, tp = sp.symbols("x y d f1 f2 tau tm tp", real=True)
s = a * b
results = []
group = "Sections 2-4"


def check(name, expr):
    e = sp.expand(expr)
    e = sp.powsimp(sp.expand_power_exp(e))
    e = sp.expand_log(e, force=True)
    ok = sp.simplify(e) == 0
    results.append((group, name, ok))
    print(("OK    " if ok else "FAIL  ") + name)
    return ok


def B(aa, bb, KK):
    return aa * bb ** 2 - bb * KK / 2 + KK ** 2 / (4 * aa)


print("== Section 2-3: Bellman function and one-step inequality (Lemma 3.1)")
for sg in (1, -1):
    axy = sg * x * y                      # = |xy| on the region sg * x * y >= 0
    K = 4 * axy * s + m                   # K_I = 4|xy|s + (K_- + K_+)/2, children K_{I-+} = m(1 +- d)
    ell = 16 * x ** 2 * y ** 2 * s + 4 * axy * (2 * m)
    # the three pieces of the computation in the proof of Lemma 3.1
    p1 = (a * (1 + x) * (b * (1 + y)) ** 2 + a * (1 - x) * (b * (1 - y)) ** 2) / 2 - a * b ** 2
    check(f"piece (1), sg={sg}", p1 - b * s * (y ** 2 + 2 * x * y))
    p2 = (b * (1 + y) * m * (1 + d) + b * (1 - y) * m * (1 - d)) / 2 - b * K
    check(f"piece (2), sg={sg}", p2 - b * (m * y * d - 4 * axy * s))
    p3 = ((m * (1 + d)) ** 2 / (a * (1 + x)) + (m * (1 - d)) ** 2 / (a * (1 - x))) / 2 - K ** 2 / a
    check(f"piece (3), sg={sg}",
          p3 - (b * m ** 2 / s * (d - x) ** 2 / (1 - x ** 2) - 8 * axy * b * m - 16 * x ** 2 * y ** 2 * b * s))
    lhs = (B(a * (1 + x), b * (1 + y), m * (1 + d)) + B(a * (1 - x), b * (1 - y), m * (1 - d))) / 2 - B(a, b, K)
    rho = (sp.Rational(1, 4) * (y * s * (1 - x ** 2) - m * (d - x)) ** 2 / (s * (1 - x ** 2))
           + sp.Rational(5, 4) * x ** 2 * y ** 2 * s + 2 * s * (x * y + axy) + m * (axy - x * y) / 2)
    rhs = sp.Rational(3, 16) * (2 * b * y) ** 2 * a - sp.Rational(5, 16) * b * ell + b * rho
    check(f"Lemma 3.1 exact identity  (1/2)(B_- + B_+) - B = (3/16)(D w)^2 a - (5/16) b ell + b rho, sg={sg}", lhs - rhs)
    # the M-recursion: f_I^2 a + f_I (K_- + K_+) = b ell with f_I = 4|xy| b
    fI = 4 * axy * b
    check(f"Lemma 2.1(b): f^2 a + f (K_- + K_+) = b ell, sg={sg}", fI ** 2 * a + fI * 2 * m - b * ell)
    check(f"(D_I v)(D_I w)-term: |D v||D w| = 4|xy| s, sg={sg}", (2 * a * x) * (2 * b * y) * sg - 4 * axy * s)

Kf = sp.symbols("Kf", nonnegative=True)
check("B(a,b,K) = b(3s/4 + (K - s)^2/(4s))", B(a, b, Kf) - b * (sp.Rational(3, 4) * s + (Kf - s) ** 2 / (4 * s)))
check("(1.2) increment: (D_I w)^2 <v>_I = 4 y^2 s b", (2 * b * y) ** 2 * a - 4 * y ** 2 * s * b)
check("constant of Theorem 3.2: (16/3)(Q + T/4 + 5T/16) = (16/3)Q + 3T",
      sp.Rational(16, 3) * (Q + T / 4 + sp.Rational(5, 16) * T) - (sp.Rational(16, 3) * Q + 3 * T))
check("Corollary 3.3 (Ts = strict (T1) constant): (16/3)Q + 3(sqrt Ts + 4 sqrt Q)^2 = (160/3)Q + 24 sqrt(Q Ts) + 3Ts",
      sp.Rational(16, 3) * Q + 3 * (sp.sqrt(Ts) + 4 * sp.sqrt(Q)) ** 2
      - (sp.Rational(160, 3) * Q + 24 * sp.sqrt(Q * Ts) + 3 * Ts))

print("== Section 4: the dyadic logarithm")
i, j, k, n = sp.symbols("i j k n", integer=True, nonnegative=True)
check("<W>_{J_k} = sum_{i>=0} (k+1+i) 2^(-i-1) = k+2",
      sp.summation((k + 1 + i) * sp.Rational(1, 2) ** (i + 1), (i, 0, sp.oo)) - (k + 2))
check("int_0^1 W = sum_{k>=0} (k+1) 2^(-k-1) = 2", sp.summation((k + 1) * sp.Rational(1, 2) ** (k + 1), (k, 0, sp.oo)) - 2)
check("(1.2) at J_n: 2^n sum_{k>=n} 4(k+2)2^-k = 8n+24",
      sp.simplify(sp.summation(4 * (n + 2 + i) * sp.Rational(1, 2) ** i, (i, 0, sp.oo)) - (8 * n + 24)))
check("strict (1.2) at J_n: 2^n sum_{k>=n+1} 4(k+2)2^-k = 4n+16",
      sp.simplify(sp.summation(4 * (n + 3 + i) * sp.Rational(1, 2) ** (i + 1), (i, 0, sp.oo)) - (4 * n + 16)))
check("K_{J_k} = 2^k sum_{j>=k} 4 * 2^-j = 8", sp.summation(4 * sp.Rational(1, 2) ** i, (i, 0, sp.oo)) - 8)
check("(T1) at J_0: 24 sum_{i>=0} 2^-i/(i+2) = 96 ln 2 - 48",
      sp.summation(24 * sp.Rational(1, 2) ** i / (i + 2), (i, 0, sp.oo)) - (96 * sp.log(2) - 48))
check("strict (T1) at J_0: 12 sum_{i>=0} 2^-i/(i+3) = 96 ln 2 - 60",
      sp.summation(12 * sp.Rational(1, 2) ** i / (i + 3), (i, 0, sp.oo)) - (96 * sp.log(2) - 60))
check("strict (T1) at [0,2) (= half of the value at J_0, the right half [1,2) being inactive) = 48 ln 2 - 24",
      sp.summation(24 * sp.Rational(1, 2) ** i / (i + 2), (i, 0, sp.oo)) / 2 - (48 * sp.log(2) - 24))
print("   numerical values: 96 ln 2 - 48 =", sp.N(96 * sp.log(2) - 48, 20), "; 48 ln 2 - 24 =", sp.N(48 * sp.log(2) - 24, 20),
      "; 96 ln 2 - 60 =", sp.N(96 * sp.log(2) - 60, 20))

print("== Section 4: the spine block S_{L,eta}")
bk, ak = sp.symbols("b_k a_k", positive=True)   # b_k = (2-eta)^k, a_k = (2-eta)^-k
bk1, ak1 = bk * (2 - eta), ak / (2 - eta)
check("w-averages: (b_{k+1} + eta b_k)/2 = b_k", (bk1 + eta * bk) / 2 - bk)
check("v-averages: (a_{k+1} + a_k(3-2eta)/(2-eta))/2 = a_k", (ak1 + ak * (3 - 2 * eta) / (2 - eta)) / 2 - ak)
check("jump of w: b_{k+1} - eta b_k = 2(1-eta) b_k", bk1 - eta * bk - 2 * (1 - eta) * bk)
check("jump of v: a_{k+1} - a_k(3-2eta)/(2-eta) = -2(1-eta)a_k/(2-eta)",
      ak1 - ak * (3 - 2 * eta) / (2 - eta) + 2 * (1 - eta) * ak / (2 - eta))
check("ring product: 2 - eta - eta(3 - 2eta) = 2(1-eta)^2", (2 - eta) - eta * (3 - 2 * eta) - 2 * (1 - eta) ** 2)
r = 1 - eta / 2
Lm = sp.symbols("Lm", integer=True, positive=True)
check("(1.2) at J_n: 4(1-eta)^2 sum_{i<L-n} (1-eta/2)^i = 8(1-eta)^2(1-(1-eta/2)^(L-n))/eta",
      sp.simplify(4 * (1 - eta) ** 2 * (1 - r ** Lm) / (1 - r) - 8 * (1 - eta) ** 2 * (1 - r ** Lm) / eta))
check("(1.3) series bound: 4(1-eta)^2(2-eta)^-2 / (1 - 1/(2(2-eta))) = 8(1-eta)^2/((2-eta)(3-2eta))",
      sp.simplify(4 * (1 - eta) ** 2 / (2 - eta) ** 2 / (1 - 1 / (2 * (2 - eta)))
                  - 8 * (1 - eta) ** 2 / ((2 - eta) * (3 - 2 * eta))))
check("(T2) series: 4(1-eta)^2/(2-eta) * sum_j (2-eta)^-j = 4(1-eta)",
      sp.simplify(4 * (1 - eta) ** 2 / (2 - eta) / (1 - 1 / (2 - eta)) - 4 * (1 - eta)))
check("(T1) diagonal: 16(1-eta)^4/(2-eta)^2 * (3-2eta)/(2-eta) * (1/2) * sum_m (1-eta/2)^m"
      " = 16(1-eta)^4(3-2eta)(2-eta)^-3 (1-(1-eta/2)^L)/eta",
      sp.simplify(16 * (1 - eta) ** 4 / (2 - eta) ** 2 * (3 - 2 * eta) / (2 - eta) / 2 * (1 - r ** Lm) / (1 - r)
                  - 16 * (1 - eta) ** 4 * (3 - 2 * eta) * (2 - eta) ** (-3) * (1 - r ** Lm) / eta))

print("== Section 7: identities")
group = "Section 7"
check("(7.1): E_w f(child) - E_v f(child) = ((y-x)/2)(f(I-) - f(I+))",
      (1 + y) / 2 * f1 + (1 - y) / 2 * f2 - (1 + x) / 2 * f1 - (1 - x) / 2 * f2 - (y - x) / 2 * (f1 - f2))
for sg in (1, -1):
    axy = sg * x * y
    K = 4 * axy * s + m
    ell = 16 * x ** 2 * y ** 2 * s + 8 * axy * m
    G = K ** 2 / s
    Gm = (m * (1 + d)) ** 2 / (s * (1 + x) * (1 + y))
    Gp = (m * (1 - d)) ** 2 / (s * (1 - x) * (1 - y))
    D = m ** 2 / s * (d - x) ** 2 / (1 - x ** 2)
    Dp = m ** 2 / s * (d - y) ** 2 / (1 - y ** 2)
    check(f"Lemma 7.3: E_w Phi(child) - Phi = D - ell, sg={sg}", (1 + y) / 2 * Gm + (1 - y) / 2 * Gp - G - (D - ell))
    check(f"Lemma 7.3: E_v Phi(child) - Phi = D' - ell, sg={sg}", (1 + x) / 2 * Gm + (1 - x) / 2 * Gp - G - (Dp - ell))
    check(f"Proposition 7.7: 8|xy|K - ell = 16 x^2 y^2 s, sg={sg}", 8 * axy * K - ell - 16 * x ** 2 * y ** 2 * s)
beta = tau - ((1 + y) / 2 * tm + (1 - y) / 2 * tp)
Ew = (1 + y) / 2 * tm + (1 - y) / 2 * tp
check("Proposition 7.5, variance identity: E_w tau(child)^2 - tau^2 = ((1-y^2)/4)(D tau)^2 - beta (tau + E_w tau(child))",
      (1 + y) / 2 * tm ** 2 + (1 - y) / 2 * tp ** 2 - tau ** 2 - ((1 - y ** 2) / 4 * (tm - tp) ** 2 - beta * (tau + Ew)))
u = a / b
um, up = a * (1 + x) / (b * (1 + y)), a * (1 - x) / (b * (1 - y))
check("Remark 7.6: v(I)/w(I) is a w-martingale: E_w[u(child)] = u", (1 + y) / 2 * um + (1 - y) / 2 * up - u)
check("its w-variance: E_w[(u(child)/u - 1)^2] = (x-y)^2/(1-y^2)",
      (1 + y) / 2 * (um / u - 1) ** 2 + (1 - y) / 2 * (up / u - 1) ** 2 - (x - y) ** 2 / (1 - y ** 2))
check("Example 7.1: int_0^h (3/4 t^(-1/4))^2 dt = (9/8) h^(1/2)",
      sp.integrate((sp.Rational(3, 4) * h ** 0 * sp.Symbol("t", positive=True) ** sp.Rational(-1, 4)) ** 2,
                   (sp.Symbol("t", positive=True), 0, h)) - sp.Rational(9, 8) * sp.sqrt(h))
check("Example 7.1: <w>_[0,h) = h^(-1/4)",
      sp.integrate(sp.Rational(3, 4) * sp.Symbol("t", positive=True) ** sp.Rational(-1, 4),
                   (sp.Symbol("t", positive=True), 0, h)) / h - h ** sp.Rational(-1, 4))
check("Example 7.1: 4((9/8) h^(1/2) - h <w>^2) / (h <w>) = (1/2) h^(-1/4)",
      4 * (sp.Rational(9, 8) * sp.sqrt(h) - h * h ** sp.Rational(-1, 2)) / (h * h ** sp.Rational(-1, 4))
      - sp.Rational(1, 2) * h ** sp.Rational(-1, 4))

print()
for g in ("Sections 2-4", "Section 7"):
    oks = [ok for gg, _, ok in results if gg == g]
    print(f"{g}: {sum(oks)} of {len(oks)} identities verified exactly")
print(f"total: {sum(ok for _, _, ok in results)} of {len(results)} identities verified exactly")
