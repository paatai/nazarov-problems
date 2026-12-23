"""Numbers of the report.  Part 1: the final inequalities of Section 2.4 with all constants evaluated for each n (not rounded as in the text),
eta = eta_n = min(1/(7n), 1.6 log(n)/n^2).  Part 2: the rounded numbers quoted in Sections 2-4."""
from math import exp, expm1, log, log1p, sqrt

eta_n = lambda n: min(1 / (7 * n), 1.6 * log(n) / n ** 2)
R_n = lambda n: .025 if n == 3 else min(1 / (11 * n), 4 / n ** 2)            # R_n - 1 of the statement
eps_n = lambda n: .009 if n == 3 else min(1 / (4 * n * (n + 6)), 10 / n ** 3)


def data(n, eta):
    L = log1p(eta); Q = exp((n - 1) * L); th = expm1((n - 1) * L)
    A1 = ((n - 2) / 2 * eta) ** 2 * exp((2 * n - 6) * L) + th * Q / 2        # (2.3): p^2 <= A1 x^2 + A2 chi
    A2 = th * (1 + eta) / (n - 1)
    tp = (n + 1) * th; C = (expm1(tp) - tp) / tp ** 2; kap = 9 * eta * C * Q ** 2
    a, b, c = 1 - A1 - A2 * kap, A2 * (3 * Q + 2 * kap), A1 + A2 * (15 * Q / (n + 3) + kap)
    if a <= 0: return None
    v = (b + sqrt(b * b + 4 * a * c)) / (2 * a)                              # largest v allowed by (2.7)
    return dict(A1=A1, nA2=n * A2, Q=Q, etaC=eta * C, v=v, need=3 * Q * v + kap * (1 + v) ** 2, room=3 * (n + 3) / (n - 1),
                absorb=2 * n + 16 - 15 * (n - 1) * Q / (n + 3), y0=A1 + A2 * kap)


def ok(n, eta):
    try: r = data(n, eta)
    except OverflowError: return False
    return r is not None and r['need'] < r['room'] and r['absorb'] >= 0 and r['y0'] < 1


print("PART 1")
worst = (0, 0); mx = dict(A1=0, nA2=0, etaC=0, Q=0)
for n in list(range(3, 20001)) + [10 ** 5, 10 ** 6]:
    assert R_n(n) < eta_n(n) and ok(n, eta_n(n)), n
    r = data(n, eta_n(n)); worst = max(worst, (r['need'] / r['room'], n))
    for k in mx: mx[k] = max(mx[k], r[k])
print("n = 3..20000, 10^5, 10^6: R_n - 1 < eta_n, and (2.7), (2.8) are incompatible; largest (right side)/(left side) of (2.8) and its n:", worst)
print("maxima over n:", {k: round(v, 4) for k, v in mx.items()}, "(text: 0.096, 0.162, 0.052, 1.154)")
print("largest eta for which the same inequalities give a contradiction (numerical evaluation, not used):")
for n in (3, 4, 5, 6, 8, 10, 20, 42, 100, 1000):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if ok(n, mid) else (lo, mid)
    print(f"  n={n:5d}: statement {R_n(n):.6f}, eta_n {eta_n(n):.6f}, largest {lo:.6f}")

print("PART 2")
Q = 1.154
print("7(e^(1/7)-1) =", 7 * expm1(1 / 7), "< 1.0755; e^(1/7) =", exp(1 / 7), "< 1.154")
print("(2.3):", (Q / 14) ** 2, "+", .154 * Q / 2, "=", (Q / 14) ** 2 + .154 * Q / 2, "< 0.096;", 1.0755 * (22 / 21) / 7, "< 0.162")
psi = lambda s: (expm1(s) - s) / s ** 3
print("eta C, n <= 41:", .15365 / 7 * max(psi(.15365 * 3), psi(.15365 * 41)), "; ends of the range:", psi(.15365 * 3), psi(.15365 * 41))
print("eta C, n >= 42:", 1.6 / 1.7208 ** 2 * 42 ** -.2792 / log(42), "< 0.052; 11.2 log 41, 11.2 log 42:", 11.2 * log(41), 11.2 * log(42))
print("9 Q^2 0.052 =", 9 * Q * Q * .052, "< 0.63")
for A2, z, V in ((.054, 15 * Q / 6, .74), (.0162, 15 * Q / 13, .43)):
    a, b, c = 1 - .096 - A2 * .63, A2 * (3 * Q + 1.26), .096 + A2 * (z + .63)
    print(f"(2.7) with A2 = {A2}: {a:.5f} v^2 <= {b:.5f} v + {c:.5f}, v <= {(b + sqrt(b * b + 4 * a * c)) / (2 * a):.5f} < {V}; right side of (2.8) at v = {V}: {3 * Q * V + .63 * (1 + V) ** 2:.4f}")
cf = lambda s: (1 + s * s) * exp(7 * s + .25 * exp(2 * s) * s * s)
s = cf(.1) / (27 * sqrt(2)); it = [s]
for _ in range(3): s = cf(s) / (54 * sqrt(2)); it.append(s)
print("Lemma 3: c(0.1) =", cf(.1), "; |H_0| successively <", it, "; c(0.0151)/2 =", cf(.0151) / 2)
z = lambda n, e: e * (.556 * n + 1.556)
rng = range(3, 100001)
print("(b): eps_n (n+1) <= 1/27:", all(eps_n(n) * (n + 1) <= 1 / 27 for n in rng), "; e^zeta - 1 < eta_n:", all(expm1(z(n, eps_n(n))) < eta_n(n) for n in rng),
      "; largest quotient:", max((expm1(z(n, eps_n(n))) / eta_n(n), n) for n in rng))
e2 = lambda n: min(1 / (4 * n * (n + 6)), 2.65 * log(n) / n ** 3)
print("Theorem B: eps_n <= eps'_n:", all(eps_n(n) <= e2(n) for n in rng), "; eps'_n (n+1) <= 1/27:", all(e2(n) * (n + 1) <= (1 + 1e-12) / 27 for n in rng), "; e^zeta - 1 < eta_n:", all(expm1(z(n, e2(n))) < eta_n(n) for n in rng), "; largest quotient:", max((expm1(z(n, e2(n))) / eta_n(n), n) for n in rng), "; last n with eps'_n = 1/(4n(n+6)):", max(n for n in range(3, 500) if 1 / (4 * n * (n + 6)) <= 2.65 * log(n) / n ** 3))
