"""Curated by Paata Ivanisvili
Paper audit 2, check 3: the table of Section 6.3 and facts (i)-(iv), by interval arithmetic on a subdivision of each Q-interval (own code; the
monotonicity statements of the text are not used).  Also the constants of Lemma 6.1 and of Section 6.2 in interval arithmetic."""
from mpmath import iv, mpf, mp
iv.dps = 20; mp.dps = 20
I = lambda a, b=None: iv.mpf([str(a), str(a if b is None else b)])
r = I('0.2189'); L4 = iv.log(4)
lo, hi = (lambda x: mpf(x.a)), (lambda x: mpf(x.b))
def cc(Q, small): return 1 - 1 / iv.sqrt(Q) if small else I('0.5') + Q / 54
def aQ(Q, small):
    v = iv.exp(-L4 * cc(Q, small)); a = max(lo(v), lo(r)); b = max(hi(v), hi(r)); return iv.mpf([a, b])
def Int(m): return (1 - iv.exp((1 - m) * iv.log(2))) / (m - 1)
def Lam(c): return 1 - 2 * Int(2 * c) + Int(4 * c) + c / 2 * (1 - Int(4 * c))
Theta = lambda x: (2 - x) ** 2 + 4 * x * (2 - x) / iv.pi
rows = [('4.9', '7', '1', 2.1432, 1.8997, 2.7412, 2.6672), ('7', '9', '1', 2.4952, 2.4311, 3.0443, 2.7391), ('9', '10.5', '1', 2.8348, 2.7657, 3.2871, 2.7844), ('10.5', '20', '1.3', 6.7275, 4.5581, 3.1052, 3.0757),
        ('20', '28', '1.3', 7.3046, 5.8570, 3.5352, 3.3225), ('28', '36', '1.3', 6.7743, 6.6088, 3.6488, 3.5666), ('36', '45', '1.3', 7.5797, 6.8430, 3.9008, 3.6688), ('45', '2000', '1.3', 9.4746, 8.8268, 4.3320, 3.6688)]
ok = True
for q0, q1, m, L, R, T, U in rows:
    a, b = mpf(q0), mpf(q1); N = 3000; mu = I(m); small = b <= 9; minL = minT = mpf(10) ** 9; maxR = mpf(-9)
    for i in range(N):
        g = (b / a) ** (mpf(1) / N); Q = iv.mpf([a * g ** i * (1 - mpf(10) ** -15), a * g ** (i + 1) * (1 + mpf(10) ** -15)]); A = aQ(Q, small); q = 1 / iv.sqrt(Q)
        first = Q * A ** 2; sec = (2 - A) ** 4 * (3 * mu - 2 + q * A) / (4 * mu ** 3); J = (2 - 3 * q) * (1 - A) - q * A ** 2 / 4
        minL = min(minL, lo(2 * mu ** 3 * first)); maxR = max(maxR, hi((2 - A) ** 3 * J)); minT = min(minT, lo(first + sec))
        # (i): J decreasing in a; (ii): lower bound of a dT/da at a >= a_Q, on a grid of intervals in a
    up = min(hi(2 + 2 * Lam(cc(I(q1), small))), hi(Theta(r)))
    good = minL > maxR and minT > up and minT >= T - 0.02 and minL >= L - 0.02 and maxR <= R + 0.02 and up <= U + 1e-4
    ok &= bool(good); print("%5s %5s mu=%3s  min L %.4f (table %.4f)  max R %.4f (%.4f)  min T_mu(Q,a_Q) %.4f (>= %.4f)  upper %.5f (%.4f)  %s" % (q0, q1, m, minL, L, maxR, R, minT, T, up, U, "ok" if good else "FAILS"))
# (ii) directly: dT/da > 0 for a in [a_Q, 1]
bad = 0; worst = mpf(9)
for (q0, q1, m) in [('4.9', '9', '1'), ('9', '10.5', '1'), ('10.5', '45', '1.3')]:
    a, b = mpf(q0), mpf(q1); N = 150; mu = I(m)
    for i in range(N):
        g = (b / a) ** (mpf(1) / N); Q = iv.mpf([a * g ** i * (1 - mpf(10) ** -15), a * g ** (i + 1) * (1 + mpf(10) ** -15)]); q = 1 / iv.sqrt(Q); a0 = lo(aQ(Q, b <= 9)); 
        for k in range(150):
            A = iv.mpf([a0 + (1 - a0) * k / 150, a0 + (1 - a0) * (k + 1) / 150]); d = 2 * Q * A + (-4 * (2 - A) ** 3 * (3 * mu - 2 + q * A) + (2 - A) ** 4 * q) / (4 * mu ** 3); worst = min(worst, lo(d)); bad += lo(d) <= 0
print("(ii) dT/da > 0 on [a_Q,1] for 4.9 <= Q <= 45: smallest lower bound %.3f, failures %d" % (worst, bad)); ok &= bad == 0
print("Q_* =", 54 * (-iv.log(r) / L4 - I('0.5')), " Theta(r_*) <=", hi(Theta(r)))
u = iv.exp(iv.log(r / 2) * 2 / 3); print("Lemma 6.1(c): left - right at r_*  =", 4 * (1 - u) ** 3 - Theta(r) / 2, " derivative of the left side at r_*:", -4 * (1 - u) ** 2 * iv.exp(-iv.log(r / 2) / 3))
print("Lemma 6.1(d): limit at 0:", 4 * (2 * iv.log(2) ** 2 - 4 * iv.log(2) + 2) + 2 * (2 * iv.log(2) - 1), "  Lambda(2/3)*9/4:", Lam(I('2') / 3) * 9 / 4)
# Section 6.2: difference of the closed form and of the upper bound on [0.002, 0.549], subdivided
mn = mpf(9); N = 4000
for i in range(N):
    e = iv.mpf([mpf('0.549') * i / N, mpf('0.549') * (i + 1) / N]); d = (2 - e ** 2) * (1 + e ** 2) - (I('1.526') - I('1.041') * e) * (1 + e ** 2 + 2 * e * (1 - e ** 2) ** 2); mn = min(mn, lo(d))
print("Section 6.2: minimum of the difference on [0, 0.549] >= %.4f" % mn); print("ALL OK" if ok and mn > 0 else "SOMETHING FAILS")
