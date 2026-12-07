"""Exact-arithmetic checks of the lemmas of the paper (evidence only; the lemmas are proved in the text).

  [1] Lemma 2.1: degree elevation is exact on polynomials, hypergeometric identity, dual formula for y^i.
  [2] Lemma 4.1: two formulas for mu_{n,j}(k) agree; mu_0 = 1, mu_1 = 0, closed forms of mu_2, mu_3;
      the bound |mu_{n,j}(k)| <= 2^(j-1) j! Delta_n(k/n)^j for 2 <= j <= 8 and n >= 2(j-1), checked on squares.
  [3] Lemma 5.2(R): lambda_{n,k}(y^d) = C(k,d)/C(n,d) for d <= q; norms of the functionals versus Lambda_q.
  [4] Lemma 3.3 (log-free local approximation) for f = G_r, f^(r) = g, M = 32/5; and the logarithmic
      growth of the naive Taylor remainder at x = 0.
  [5] Lemma 6.1 (barrier): sum_j H_{2m,m}(k,j) phi_m(j/m) >= (1+gamma) phi_{2m}(k/2m), with directed
      rational rounding of the square roots (rigorous), alpha = 1..4, theta = 1 and theta = ceil(theta_0)+1.
  [6] Remark 7.4: consecutive-degree consistency fails for f = 1/2 + |y-1/2|/4 (r = 0, f_n = B_n f),
      while the dyadic defect stays O(Delta) (exact scan of all m <= 512).
  [7] Remark 8.1: for r = 1 the Bernstein operator loses a logarithm at x = 1/2 (f = G_1), the
      quasi-interpolant does not.
usage: python3 check_lemmas.py > check_lemmas.txt
"""
import random
import time
from fractions import Fraction as Fr
from math import comb, factorial, isqrt, ceil, log2

from bfexact import (delta2, delta_float, mu, mu_dual, bern_coeffs_of_poly, elevate_coeffs, lambda_nodes_weights,
                     lag, G, M_G, binom_eval, lambdas)

T0 = time.time()


def section(s):
    print(f"\n[{s}]", flush=True)


# ----------------------------------------------------------------------------------------------
section("1 Lemma 2.1: elevation, hypergeometric identity, dual formula")
for n in (3, 5, 8, 13):
    for i in range(0, n + 1):
        coef = [Fr(0)] * (n + 1)
        for k in range(n + 1):
            ck = Fr(comb(k, i), comb(n, i))
            for t in range(n - k + 1):
                coef[k + t] += ck * comb(n, k) * comb(n - k, t) * (-1) ** t
        assert coef == [Fr(1) if d == i else Fr(0) for d in range(n + 1)], (n, i)
print("y^i = sum_k C(k,i)/C(n,i) p_{n,k}: verified exactly (power-basis expansion) for n = 3,5,8,13, all i <= n")
random.seed(1)
cnt = 0
for (m, n) in [(3, 7), (5, 16), (8, 16), (6, 13), (10, 31), (16, 32)]:
    for trial in range(3):
        P = [Fr(random.randint(-9, 9), random.randint(1, 9)) for _ in range(m + 1)]
        cm, cn = bern_coeffs_of_poly(P, m), bern_coeffs_of_poly(P, n)
        assert elevate_coeffs(cm, n) == cn
        cnt += 1
    for k in range(n + 1):
        for j in range(m + 1):
            lhs = Fr(comb(m, j) * comb(n - m, k - j), comb(n, k)) if 0 <= k - j <= n - m else Fr(0)
            rhs = Fr(comb(k, j) * comb(n - k, m - j), comb(n, m)) if (j <= k and m - j <= n - k) else Fr(0)
            assert lhs == rhs
print(f"E_(m->n) c^(m)(P) = c^(n)(P): verified exactly for {cnt} random rational P in Pi_m, (m,n) in "
      "{(3,7),(5,16),(8,16),(6,13),(10,31),(16,32)}")
print("H_{n,m}(k,j) = C(m,j)C(n-m,k-j)/C(n,k) = C(k,j)C(n-k,m-j)/C(n,m): verified exactly for the same (m,n)")

# ----------------------------------------------------------------------------------------------
section("2 Lemma 4.1: mu_{n,j}(k)")
JM = 8
ns = list(range(1, 65)) + [100, 127, 128, 255, 256]
worst = {j: 0.0 for j in range(2, JM + 1)}
at256 = {j: 0.0 for j in range(2, JM + 1)}
nchk = 0
for n in ns:
    for k in range(n + 1):
        x = Fr(k, n)
        d2 = delta2(n, x)
        for j in range(0, min(JM, n) + 1):
            a = mu(n, k, j)
            assert a == mu_dual(n, k, j), (n, k, j)
            if j == 0:
                assert a == 1
            if j == 1:
                assert a == 0
            if j == 2 and n >= 2:
                assert a == -x * (1 - x) / (n - 1)
            if j == 3 and n >= 3:
                assert a == 2 * x * (1 - x) * (1 - 2 * x) / ((n - 1) * (n - 2))
            if j >= 2 and n >= 2 * (j - 1):
                A = 2 ** (j - 1) * factorial(j)
                assert a * a <= A * A * d2 ** j, ("Lemma 4.1 bound fails", n, k, j)
                nchk += 1
                rat = (float(a * a) / float(d2 ** j)) ** 0.5
                worst[j] = max(worst[j], rat)
                if n == 256:
                    at256[j] = max(at256[j], rat)
print(f"formula (4.3) == dual formula, mu_0 = 1, mu_1 = 0, mu_2 = -x(1-x)/(n-1), mu_3 = 2x(1-x)(1-2x)/((n-1)(n-2)):"
      f" exact, n in 1..64,100,127,128,255,256, all k, j <= min(8,n)")
print(f"bound mu^2 <= (2^(j-1) j!)^2 Delta^(2j) for 2 <= j <= 8 and n >= 2(j-1): {nchk} exact checks, all passed")
print("  j : 2^(j-1) j! | max |mu|/Delta^j over these n | at n = 256")
for j in range(2, JM + 1):
    print(f"  {j} : {2 ** (j - 1) * factorial(j):7d} | {worst[j]:9.3f} | {at256[j]:9.3f}")

# ----------------------------------------------------------------------------------------------
section("3 Lemma 5.2: reproduction (R) and the norm (Lambda)")
for q in (1, 2, 3, 4):
    L = lag(q)
    A = [sum(abs(L[i][j]) for i in range(q + 1)) for j in range(q + 1)]
    Lam = 1 + sum(2 ** (j - 1) * (4 * q) ** j * A[j] for j in range(2, q + 1))
    mx = 0
    for n in (2 * q, 8, 16, 33, 64, 128):
        if n < 2 * q:
            continue
        for k in range(n + 1):
            z, w = lambda_nodes_weights(n, k, q)
            for d in range(q + 1):
                val = sum(wi * zi ** d for wi, zi in zip(w, z))
                assert val == Fr(comb(k, d), comb(n, d)), (q, n, k, d)
            mx = max(mx, float(sum(abs(wi) for wi in w)))
    lam_str = str(Lam) if Fr(Lam).denominator == 1 else f"{Lam} = {float(Lam):.2f}"
    print(f"q = {q}: lambda_(n,k)(y^d) = C(k,d)/C(n,d) exactly for d <= q, n in {{2q,8,16,33,64,128}}, all k;"
          f" max_k sum_i |w_(k,i)| = {mx:.2f} <= Lambda_q = {lam_str}")
    assert mx <= Lam

# ----------------------------------------------------------------------------------------------
section("4 Lemma 3.3 (log-free local approximation), f = G_r, f^(r) = g, M = 32/5")


def taylor_P(r, x, Dl):
    """P_{x,Delta}: degree-r Taylor polynomial of G_r at x plus chord slope s of g over I_{x,Delta}."""
    if x + Dl <= 1:
        c, d = x, x + Dl
    else:
        c, d = x - Dl, x
    s = (G(0, d) - G(0, c)) / (d - c)
    der = [G(r - i, x) for i in range(r + 1)]  # f^(i)(x) = G_{r-i}(x)

    def P(y):
        t = y - x
        return sum(der[i] * t ** i / factorial(i) for i in range(r + 1)) + s * t ** (r + 1) / factorial(r + 1)
    return P


xs = [Fr(0), Fr(1, 2), Fr(1, 3), Fr(5, 7), Fr(1, 1024), 1 - Fr(1, 2 ** 20), Fr(1)]
for r in (0, 1, 2):
    worst = 0.0
    nck = 0
    for x in xs:
        for e in range(2, 25, 2):
            Dl = Fr(1, 2 ** e)
            P = taylor_P(r, x, Dl)
            ys = set()
            for i in range(-12, 13):
                for sgn in (1, -1):
                    y = x + sgn * Dl * Fr(2) ** i
                    if 0 <= y <= 1:
                        ys.add(y)
            ys.update([Fr(0), Fr(1)])
            for y in ys:
                R = G(r, y) - P(y)
                bound = M_G / factorial(r) * Dl ** (r + 1) * (1 + abs(y - x) / Dl) ** (r + 2)
                assert abs(R) <= bound, ("Lemma 3.3 fails", r, x, Dl, y)
                nck += 1
                worst = max(worst, float(abs(R) / bound))
    print(f"r = {r}: |f(y) - P_(x,Delta)(y)| <= (M/r!) Delta^(r+1) (1+|y-x|/Delta)^(r+2): {nck} exact checks passed;"
          f" max ratio = {worst:.4f}")
print("naive Taylor remainder at x = 0: |f(y) - T_r(y)| / ((M/r!) y^(r+1)), y = 2^-m (grows like m: the logarithm)")
for r in (0, 1, 2):
    vals = []
    for mm in (2, 6, 10, 14, 18, 22, 26):
        y = Fr(1, 2 ** mm)
        T = sum(G(r - i, 0) * y ** i / factorial(i) for i in range(r + 1))
        vals.append(float(abs(G(r, y) - T) / (M_G / factorial(r) * y ** (r + 1))))
    print(f"  r = {r}, m = 2,6,...,26: " + ", ".join(f"{v:.3f}" for v in vals))

# ----------------------------------------------------------------------------------------------
section("5 Lemma 6.1 (barrier), rigorous directed rounding")


def theta0(alpha):
    a = alpha / 2
    C1 = a * abs(a - 1) + alpha
    c2 = max(8 ** (2 - a), 3 ** (a - 2))
    ca = max(4.0, 2 * C1 * c2)
    eta = (1 - 2 ** (-a)) / 2
    Ks = 2 * ca / eta
    return max(1.0, 2 * ca * (Ks / 2) ** a / eta)


PP = 160


def phi_lo_hi(n, k, alpha, theta):
    """integers lo, hi with lo <= 2^PP phi_n(k/n) <= hi."""
    S = 1 << PP
    base = Fr(theta) * S / n ** alpha
    w = (Fr(k * (n - k), n ** 3)) ** alpha * S * S  # (2^PP sqrt(x(1-x)/n)^alpha)^2
    t = w.numerator // w.denominator
    s = isqrt(t)
    exact = (s * s == w)
    blo = base.numerator // base.denominator
    bhi = -((-base.numerator) // base.denominator)
    return blo + s, bhi + (s if exact else s + 1)


def one_plus_gamma_hi(alpha):
    """integer G with (1+gamma) 2^PP <= G, 1+gamma = (1+2^(alpha/2))/2."""
    S = 1 << PP
    v = 2 ** alpha * S * S  # (2^(alpha/2) 2^PP)^2
    s = isqrt(v)
    if s * s != v:
        s += 1
    tot = S + s
    return (tot + 1) // 2


ms = list(range(1, 97)) + [128, 192, 256]
print("Lemma 6.1 is proved for theta >= theta_0(alpha); with theta = 1 it can fail for small m, which is reported.")
for alpha in (1, 2, 3, 4):
    th0 = theta0(alpha)
    for theta in (ceil(th0) + 1, 1):
        Gh = one_plus_gamma_hi(alpha)
        S = 1 << PP
        minrat, minrat16 = 10.0, 10.0
        nck, bad = 0, set()
        for m in ms:
            crow = [comb(m, j) for j in range(m + 1)]
            lo = [phi_lo_hi(m, j, alpha, theta)[0] for j in range(m + 1)]
            for k in range(2 * m + 1):
                lhs = sum(crow[j] * crow[k - j] * lo[j] for j in range(max(0, k - m), min(k, m) + 1))
                hi = phi_lo_hi(2 * m, k, alpha, theta)[1]
                c2 = comb(2 * m, k)
                ok = lhs * S >= Gh * hi * c2
                if theta > th0:
                    assert ok, ("Lemma 6.1 fails", alpha, theta, m, k)
                if not ok:
                    bad.add(m)
                nck += 1
                rat = lhs / (hi * c2)
                minrat = min(minrat, rat)
                if m >= 16:
                    minrat16 = min(minrat16, rat)
        tag = "all passed" if not bad else f"fails exactly for m in {sorted(bad)}, passes for all other tested m"
        print(f"alpha = {alpha}, theta = {theta:>8d} (theta_0 = {th0:.4g}): {nck} exact inequalities, {tag};"
              f" min ratio = {minrat:.4f} (over m >= 16: {minrat16:.4f}), 1+gamma = {(1 + 2 ** (alpha / 2)) / 2:.4f}",
              flush=True)

# ----------------------------------------------------------------------------------------------
section("6 Remark 7.4: consecutive versus dyadic consistency, f = 1/2 + |y-1/2|/4, f_n = B_n f, alpha = 1")
c = Fr(1, 4)


def fabs(y):
    return Fr(1, 2) + c * abs(y - Fr(1, 2))


print("odd n = 2m-1: m-th coefficient of f_(n+1) - E f_n (exact) | barrier increment (theta = 1) | D needed >=")
for n in (15, 63, 255, 1023, 4095, 16383):
    m = (n + 1) // 2
    d = fabs(Fr(1, 2)) - (fabs(Fr(m - 1, n)) + fabs(Fr(m, n))) / 2
    assert d == -c / (2 * n)
    # (E phi_n)_m - phi_{n+1}(1/2) = phi_n(m/n) - phi_{n+1}(1/2); upper bound via directed rounding
    hi_n = phi_lo_hi(n, m, 1, 1)[1]
    lo_n1 = phi_lo_hi(n + 1, m, 1, 1)[0]
    incr_hi = Fr(hi_n - lo_n1, 1 << PP)
    Dneed = (-d) / incr_hi
    print(f"  n = {n:6d}: {str(d):>12s} = -c/(2n) | <= {float(incr_hi):.3e} | {float(Dneed):9.2f}"
          f"  (= {float(Dneed) / (n + 1) ** 0.5:.3f} sqrt(n+1))")
print("dyadic defect: max_k |f(k/2m) - sum_j H_(2m,m)(k,j) f(j/m)| / Delta_(2m)(k/2m), exact numerators")
worst2 = {}
for m in (8, 32, 128, 512):
    fv = [fabs(Fr(j, m)) for j in range(m + 1)]
    worst = 0.0
    worst2[m] = Fr(0)
    for k in range(2 * m + 1):
        e = sum(comb(m, j) * comb(m, k - j) * fv[j] for j in range(max(0, k - m), min(k, m) + 1)) / comb(2 * m, k)
        worst = max(worst, float(abs(fabs(Fr(k, 2 * m)) - e)) / delta_float(2 * m, Fr(k, 2 * m)))
        worst2[m] = max(worst2[m], (fabs(Fr(k, 2 * m)) - e) ** 2 / delta2(2 * m, Fr(k, 2 * m)))
    print(f"  m = {m:4d}: {worst:.4f}")


def defect_ratio2(m):
    """Exact max_k (d_(2m,k) / Delta_(2m)(k/2m))^2 and a maximizing k <= m (the defect is symmetric in k <-> 2m-k).
    Here d_(2m,k) = c (|k-m| C(2m,k) - S_k) / (2m C(2m,k)) with S_k = sum_j C(m,j) C(m,k-j) |2j-m|."""
    row = [comb(m, j) for j in range(m + 1)]
    w = [row[j] * abs(2 * j - m) for j in range(m + 1)]
    best, kbest = Fr(-1), None
    for k in range(m + 1):
        C = comb(2 * m, k)
        S = sum(w[j] * row[k - j] for j in range(k + 1))
        r2 = (c * Fr(abs(k - m) * C - S, 2 * m * C)) ** 2 / delta2(2 * m, Fr(k, 2 * m))
        if r2 > best:
            best, kbest = r2, k
    return best, kbest


MS = 512
R2, KB = {}, {}
for m in range(1, MS + 1):
    R2[m], KB[m] = defect_ratio2(m)
for m in worst2:
    assert R2[m] == worst2[m], ("scan disagrees with the direct computation", m)
mmin = min(R2, key=lambda m: R2[m])
mmax = max(R2, key=lambda m: R2[m])
assert (mmin, R2[mmin]) == (2, Fr(1, 36)) and (mmax, R2[mmax]) == (1, Fr(1, 16))
big = [m for m in R2 if R2[m] >= Fr(1, 25)]
print(f"exact scan of all m <= {MS} (the squared ratio is rational, so every comparison is exact):")
print("  it reproduces the four values above exactly")
print(f"  min = {float(R2[mmin]) ** 0.5:.4f} (= 1/6 exactly) at m = {mmin};"
      f" max = {float(R2[mmax]) ** 0.5:.4f} (= 1/4 exactly) at m = {mmax}")
print(f"  the maximum over k is attained at k = m for {sum(1 for m in KB if KB[m] == m)} of the {MS} values of m")
print(f"  ratio >= 1/5 for {len(big)} values of m: "
      + ("all odd m <= 235 and no other m" if big == list(range(1, 236, 2)) else str(big)))
print("  m = 2^i: " + ", ".join(f"{2 ** i}: {float(R2[2 ** i]) ** 0.5:.4f}" for i in range(10)))

# ----------------------------------------------------------------------------------------------
section("7 Remark 8.1: B_n versus the quasi-interpolant for r = 1 at x = 1/2, f = G_1")
print("  n   | (B_n f - f)(1/2) / Delta_n(1/2)^2 | (f_n - f)(1/2) / Delta_n(1/2)^2   (exact rationals, printed as floats)")
half = Fr(1, 2)
f1 = lambda y: G(1, y)
for e in range(4, 12):
    n = 2 ** e
    bn = sum(comb(n, k) * f1(Fr(k, n)) for k in range(n + 1)) / 2 ** n - f1(half)
    lam = lambdas(f1, n, 2)
    qn = binom_eval(lam, half) - f1(half)
    d2 = delta2(n, half)
    print(f"  {n:5d} | {float(bn / d2):10.4f} | {float(qn / d2):10.4f}", flush=True)

print(f"\ntotal time {time.time() - T0:.1f} s")
