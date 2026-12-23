"""Curated by Paata Ivanisvili
Program for Section 5.5 (Theorem 1.2 for 7 <= d <= 20), n = d-1 = 6,...,19; interval arithmetic (mpmath iv, 25 digits), some seconds.
U(eta) = min(gamma_n eta, E(eta zeta)/(2 zeta)), zeta = 1-eta-eta/n, E(e1 e2) = -e1 log e1 - e2 log e2 for e1+e2 = 1; D0 = exp(-n U).
(A) the inequality D0 (Q-1-n eta) > eta log(2-exp(-n lambda_n eta)) for all eta <= n/(n+1) with exp(n gamma_n eta) >= (n+1)/2;
(B) M(M-n)k > (1+1/n)^2 for k = D0/(2-D0) and log 2/(n gamma_n) <= eta <= n/(n+1);
(C) the case (n+1)q < 1: f_n > 2 at the two ends of [(n+1)^n, Q1], and r_0 > t with t^n (Q1-1-n) > 2.
Monotonicity used on an interval [x,y]: U is increasing; (Q-1-n eta)/eta^2 is increasing; log(2-exp(-n lambda eta))/eta is decreasing;
M is increasing in eta and in k.  Without arguments the program treats n = 6,...,19; "20" as an argument shows where it stops for n = 20."""
import sys
from mpmath import iv, mp, mpf, nstr
iv.dps = 25; mp.dps = 25
I = lambda s: iv.mpf(s) if not isinstance(s, str) else iv.mpf(s)
L2 = iv.log(I(2)); PI = iv.pi
def constants(n, N=3000):
    Ig = {2: L2, 3: I(1) / 2}; B = {2: I(1), 3: PI / 4}
    for j in range(4, n + 1):
        Ig[j] = ((j - 3) * Ig[j - 2] + I(1) / (j - 2)) / (j - 1); B[j] = I(j - 2) / (j - 1) * B[j - 2]
    # upper Riemann sum for lambda_n = n/V(pi/2) int V^2/V' (V^2/V' is increasing), V bounded above by an upper Riemann sum
    h = PI / 2 / N; V = I(0); S = I(0)
    for i in range(1, N + 1):
        s = iv.sin(h * i) ** (n - 1) if i < N else I(1)
        V = V + h * s; S = S + h * V ** 2 / s
        V = I(V.b); S = I(S.b)
    return n * Ig[n], I((n * S / B[n]).b)
def ent(p4):                                              # entropy with e1 e2 = p4 (p4 < 1/4)
    r = iv.sqrt(1 - 4 * p4); a, b = (1 + r) / 2, 2 * p4 / (1 + r)
    return -a * iv.log(a) - b * iv.log(b)
def run(n):
    g, lam = constants(n); top = I(n) / (n + 1); w2 = (1 + I(1) / n) ** 2
    def U(x):
        u = (g * x).b; z = 1 - x - x / n
        if z.a > 0.001: u = min(u, (ent(x * z) / (2 * z)).b)
        return I(u)
    def okA(x, y):
        x, y = I(x), I(y)
        lo = iv.exp(-n * U(y)) * ((1 - x) ** (-n) - 1 - n * x) / x ** 2; up = iv.log(2 - iv.exp(-n * lam * x)) / x
        return lo.a > up.b, lo.a / up.b
    def okB(x, y):
        x, y = I(x), I(y)
        D = I(iv.exp(-n * U(y)).a); k = D / (2 - D); s = x * (1 + k) / (1 - x); M = sum(((1 + s) ** j for j in range(2, n + 1)), 1 + s)
        v = M * (M - n) * k
        return v.a > w2.b, v.a / w2.b
    def cover(test, x, end):
        cnt, worst, step = 0, mpf(10) ** 9, mpf("0.01")
        while x < end:
            while True:
                y = min(x + step, end); t, r = test(x, y)
                if t: break
                step /= 2
                if step < mpf(10) ** -7: return False, x, cnt
            worst = min(worst, r); cnt += 1; x = y; step *= mpf("1.6")
        return True, worst, cnt
    eta0 = (iv.log(I(n + 1) / 2) / (n * g)).a * (1 - mpf(10) ** -12)          # below eta0: exp(-n gamma eta)(n+1)/2 > 1
    a = cover(okA, eta0, top.b); b = cover(okB, (L2 / (n * g)).a, top.b)
    # (C)
    beta = {0: I(1), 1: I(2)}
    for j in range(2, n + 1): beta[j] = beta[j - 2] * 2 * PI / j
    f = lambda Q: (I(Q) - 1 - n) * iv.exp(-g * (n - 1 + I(Q) / (n + 1) ** (n + 1)))
    best = None
    for K in [mpf(v) / 10 for v in range(1, 200)]:                             # Q1 = K (n+1)^(n+1)
        Q1 = K * mpf(n + 1) ** (n + 1)
        if f(Q1).a <= 2.05: continue
        t = (I("2.05") / (I(Q1) - 1 - n)) ** (I(1) / n)                         # r_0 > t is needed
        for y in [mpf(v) / 100 for v in range(4, 60)]:
            left = (1 - I(y) ** 2) ** (I(n) / 2) * (2 - (t / y) ** n); right = 1 + beta[n - 1] / beta[n] * I(2) ** (I(n - 1) / n) * t
            if left.a > right.b and (best is None or (left.a - right.b) > best[3]): best = (K, t.b, y, left.a - right.b)
    c = best is not None and f((n + 1) ** n).a > 2.05
    s = lambda v, d=5: nstr(mpf(v.mid) if hasattr(v, "mid") else mpf(v), d)
    print("n=%2d d=%2d gamma=%s lambda<=%s | (A) %s, %s %s, %d intervals | (B) %s, least quotient %s, %d | (C) %s: Q1=%s(n+1)^(n+1), r_0>%s with y=%s, margin %s"
          % (n, n + 1, s(g, 7), s(lam.b, 6), a[0], "least quotient" if a[0] else "stopped at eta =", s(a[1], 7), a[2], b[0], s(b[1]), b[2], c, *([s(v, 4) for v in best] if best else ["-"] * 4)), flush=True)
    return a[0] and b[0] and c
if __name__ == "__main__":
    ns = [int(v) for v in sys.argv[1:]] or range(6, 20)
    print("ALL TRUE" if all([run(n) for n in ns]) else "NOT ALL TRUE")
