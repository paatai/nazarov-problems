"""Auditor 2: independent re-implementation of the certificate for Theorem 1(b),
   sup_{0<=x<1} Phi_alpha(x) <= 2 G_alpha(1),  hence  C_0 <= g(alpha).
Ball arithmetic (Arb via python-flint).  Written from the formulas in the paper,
without reading the paper's scripts.

On [0, x2]: Phi <= B_{alpha,beta}(x) (Cauchy-Schwarz with weight |1-zeta|^beta),
evaluated on balls of an adaptive cover (and, separately, on the paper's uniform cover).
On [x2, 1): Phi <= 2G(x) + (1-x)^alpha <= 2G(1), checked by two sufficient conditions:
  (P) (1-x2)^(alpha-1) <= 2 G'(x2)            (the paper's Lemma 2.5, convexity route)
  (A) alpha (1-x2)^(alpha-1) <= 2 G'(x2)      (auditor's route: h' >= 0 integrated)
"""
import sys
from flint import arb, ctx

ctx.prec = 128


def ball(lo, hi):
    lo, hi = arb(lo), arb(hi)
    return (lo + hi) / 2 + arb(0, (hi - lo) / 2)


def F(p, q, x):
    return x.hypgeom_2f1(p, q, arb(2))


def B(alpha, beta, x):
    c = 2 + alpha - beta / 2
    h = beta / 2
    inner = F(h, h, x) * (4 * F(c, c, x) - 4 * F(c, -h, x) + F(-h, -h, x))
    return (1 - x) ** alpha * inner.sqrt()


def G(alpha, x):
    a = 1 - alpha / 2
    return F(a, a, x)


def G1(alpha):
    return alpha.gamma() / ((1 + alpha / 2).gamma() ** 2)


def Gp(alpha, x):
    a = 1 - alpha / 2
    return a * a / 2 * x.hypgeom_2f1(a + 1, a + 1, arb(3))


def g(alpha):
    return 2 * (alpha + 1) * G1(alpha)


def adaptive(alpha, beta, x2, target, n0=32):
    stack = [(arb(x2) * k / n0, arb(x2) * (k + 1) / n0) for k in range(n0)]
    done, worst = 0, arb(0)
    while stack:
        u, v = stack.pop()
        b = B(alpha, beta, ball(u, v))
        if b.upper() < target:
            done += 1
            if b.upper() > worst:
                worst = b.upper()
            continue
        if (v - u) < arb("1e-9"):
            return None, done, u
        m = arb(((u + v) / 2).mid())
        stack += [(u, m), (m, v)]
    return worst, done, None


def uniform(alpha, beta, x2, n):
    worst = arb(0)
    for k in range(n):
        b = B(alpha, beta, ball(arb(x2) * k / n, arb(x2) * (k + 1) / n))
        if b.upper() > worst:
            worst = b.upper()
    return worst


def certify(alpha_s, beta_s, x2_s, n_uniform=None):
    alpha, beta, x2 = arb(alpha_s), arb(beta_s), arb(x2_s)
    T = 2 * G1(alpha)
    target = T.lower()
    worst, n, fail = adaptive(alpha, beta, x2, target)
    lhsP = (1 - x2) ** (alpha - 1)
    lhsA = alpha * lhsP
    rhs = 2 * Gp(alpha, x2)
    print(f"alpha={alpha_s} beta={beta_s} x2={x2_s}: 2G(1)={T.str(8)}  g(alpha)={g(alpha).str(10)}")
    if worst is None:
        print(f"   [0,x2]: FAILED near x={fail.str(6)}")
    else:
        print(f"   [0,x2]: adaptive cover of {n} balls, max upper end of B = {worst.str(8)} < 2G(1)")
    if n_uniform:
        wu = uniform(alpha, beta, x2, n_uniform)
        print(f"   [0,x2]: uniform cover of {n_uniform} balls, max upper end of B = {wu.str(8)}  (< 2G(1): {wu < target})")
    print(f"   tail: (1-x2)^(alpha-1) = {lhsP.str(8)}, alpha*(...) = {lhsA.str(8)}, 2G'(x2) = {rhs.str(8)}; "
          f"(P) {lhsP < rhs}  (A) {lhsA < rhs}  alpha>=1: {alpha >= 1}")
    ok = worst is not None and lhsP < rhs and alpha >= 1
    print(f"   => certificate {'HOLDS' if ok else 'FAILS'}: C_0 <= g(alpha) = {g(alpha).str(12)}")
    return ok


print("== sanity: B at a few points, against the crude bounds 2G(x) -+ (1-x)^alpha ==")
al, be = arb("1.14"), arb("3.1")
for xs in ["0", "0.3", "0.6", "0.9", "0.95", "0.99", "0.999"]:
    x = arb(xs)
    print(f" x={xs:6s} B={B(al, be, x).str(8)}  2G(x)-(1-x)^a={(2 * G(al, x) - (1 - x) ** al).str(8)}"
          f"  2G(x)+(1-x)^a={(2 * G(al, x) + (1 - x) ** al).str(8)}")
for xs in ["0.9999", "0.99999"]:
    print(f" x={xs:7s} B={B(al, be, arb(xs)).str(8)}")
cc = 2 + al - be / 2
lim = (4 * (be - 2).gamma() * (2 * cc - 2).gamma() / ((be / 2).gamma() ** 2 * cc.gamma() ** 2)).sqrt()
print(f" B(1-) = sqrt(4 Gamma(beta-2)Gamma(2c-2)/(Gamma(beta/2)^2 Gamma(c)^2)) = {lim.str(8)} > 2G(1) = "
      f"{(2 * G1(al)).str(8)}: {lim > 2 * G1(al)}  (so the tail lemma is needed near 1)")

print("\n== the paper's three certificates ==")
okA = certify("1.14", "3.1", "0.95", n_uniform=4000)
okB = certify("1", "2.9", "0.95", n_uniform=4000)
okC = certify("1.140780061", "3.1", "0.95")

print("\n== robustness (other beta, x2) ==")
for b, x2 in [("3.0", "0.95"), ("3.2", "0.95"), ("3.1", "0.9"), ("3.1", "0.97"), ("2.6", "0.95")]:
    certify("1.14", b, x2)

print("\nsummary: C_0 <= g(1.14) < 5.0543:", okA and g(arb("1.14")) < arb("5.0543"),
      "; C_0 <= 16/pi:", okB, "; C_0 <= g(alpha_*) < 5.0542264:", okC and g(arb("1.140780061")) < arb("5.0542264"))
