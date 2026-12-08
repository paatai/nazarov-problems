"""Certified one-dimensional constants used in the paper.

Reproduces: theta_1, sigma_1, arcsin(1/28), the cap integral I(eta), c_0(1/28),
c_0(1/(4k)) for odd k, and the numbers in Lemma A*, Lemma A(ii), Lemma P*.
Closed forms (Lemma 4.11 of the paper):
  S(t)    = (1/2) artanh( sqrt(1-4 sin^2 t)/cos t ) - arccosh( 2 cos t/sqrt 3 ),
  G_mu(t) = int_{arcsin mu}^t sqrt(1-mu^2/sin^2) = (pi/2)(1-mu) - arcsin(cos t/sqrt(1-mu^2))
                                                 + mu arctan( mu cos t/sqrt(sin^2 t - mu^2) ).
Interval arithmetic (mpmath.iv) is used for every certified bracket; arcsin/arctan are
enclosed by checking candidate endpoints with interval sin/tan.  mu = 1/28 is the exact
interval 1/28.  An independent certified Riemann-sum lower bound for c_0(1/28) does not
use the closed form for G.
Run:  nice -n 10 python3 constants.py > constants.txt
"""
import mpmath as mp

mp.mp.dps = 60
iv = mp.iv
iv.dps = 50
MU = mp.mpf(1) / 28
LOG2 = mp.log(2)
TINY = mp.mpf(10) ** -45


def I(x):
    return iv.mpf(x)


MU_IV = I(1) / 28


def lo(x):
    return mp.mpf(x.a)


def hi(x):
    return mp.mpf(x.b)


def iv_asin(y):
    a, b = mp.asin(lo(y)) - TINY, mp.asin(hi(y)) + TINY
    assert hi(iv.sin(I(a))) <= lo(y) and lo(iv.sin(I(b))) >= hi(y)
    return iv.mpf([a, b])


def iv_atan(y):
    a, b = mp.atan(lo(y)) - TINY, mp.atan(hi(y)) + TINY
    assert hi(iv.tan(I(a))) <= lo(y) and lo(iv.tan(I(b))) >= hi(y)
    return iv.mpf([a, b])


def iv_acosh(x):
    return iv.log(x + iv.sqrt(x * x - 1))


def iv_atanh(x):
    return iv.log((1 + x) / (1 - x)) / 2


def S_iv(t):
    t = I(t)
    s, c = iv.sin(t), iv.cos(t)
    return iv_atanh(iv.sqrt(1 - 4 * s * s) / c) / 2 - iv_acosh(2 * c / iv.sqrt(3))


def S_quad(t):
    return mp.quad(lambda u: mp.sqrt(1 / (4 * mp.sin(u) ** 2) - 1), [t, mp.pi / 6])


def S_float(t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


def G_iv(mu, t):
    t = I(t)
    s, c = iv.sin(t), iv.cos(t)
    return (iv.pi / 2 * (1 - mu) - iv_asin(c / iv.sqrt(1 - mu * mu))
            + mu * iv_atan(mu * c / iv.sqrt(s * s - mu * mu)))


def G_float(mu, t):
    s, c = mp.sin(t), mp.cos(t)
    return (mp.pi / 2 * (1 - mu) - mp.asin(c / mp.sqrt(1 - mu * mu))
            + mu * mp.atan(mu * c / mp.sqrt(s * s - mu * mu)))


def G_quad(mu, t):
    return mp.quad(lambda u: mp.sqrt(1 - mu ** 2 / mp.sin(u) ** 2), [mp.asin(mu), t])


def p(x, d=22):
    return mp.nstr(x, d)


def sig(t):
    return mp.sqrt(1 / (4 * mp.sin(t) ** 2) - 1)


print("== theta_1: S(theta_1) = log 2 (S is decreasing) ==")
th1 = mp.findroot(lambda t: S_float(t) - LOG2, mp.mpf("0.097"))
TH1_LO, TH1_HI = th1 - mp.mpf(10) ** -40, th1 + mp.mpf(10) ** -40
assert lo(S_iv(TH1_LO)) > LOG2 and hi(S_iv(TH1_HI)) < LOG2
print("theta_1 in [", p(TH1_LO, 44), ",", p(TH1_HI, 44), "]  (certified)")
print("theta_1 =", p(th1, 30))
print("check S by quadrature at theta_1: S_quad(theta_1) - log 2 =", p(S_quad(th1) - LOG2, 5))
for t in ["0.02", "0.05", "0.2", "0.4"]:
    t = mp.mpf(t)
    print("  t = %s: closed form - quadrature = %s ; d/dt closed form + sigma(t) = %s"
          % (t, p(S_float(t) - S_quad(t), 4), p(mp.diff(S_float, t) + sig(t), 4)))
s1 = (iv.sqrt(1 / (4 * iv.sin(I(TH1_HI)) ** 2) - 1), iv.sqrt(1 / (4 * iv.sin(I(TH1_LO)) ** 2) - 1))
SIG1_LO = lo(s1[0])
print("sigma_1 = |S'(theta_1)| in [", p(lo(s1[0]), 30), ",", p(hi(s1[1]), 30), "]  (certified)")
print("sin(theta_1) =", p(mp.sin(th1), 20), " ; theta_1 < 0.1:", TH1_HI < mp.mpf("0.1"))

print()
print("== mu' = 1/28 ==")
a_mu = iv_asin(MU_IV)
print("arcsin(1/28) in [", p(lo(a_mu), 30), ",", p(hi(a_mu), 30), "]")
print("theta_1 - arcsin(1/28) =", p(th1 - mp.asin(MU), 15))
print("cot(arcsin(1/28)) = sqrt(783) =", p(mp.sqrt(783), 15))

print()
print("== cap integral I(0) = G(theta_1) and c_0(1/28) = (2 mu/pi) I(0) ==")
G_lo, G_hi = G_iv(MU_IV, TH1_LO), G_iv(MU_IV, TH1_HI)
print("I(0) in [", p(lo(G_lo), 30), ",", p(hi(G_hi), 30), "]  (certified; G increasing in t)")
print("I(0) by quadrature:", p(G_quad(MU, th1), 30))
for t in ["0.05", "0.09"]:
    t = mp.mpf(t)
    print("  t = %s: closed form - quadrature = %s" % (t, p(G_float(MU, t) - G_quad(MU, t), 4)))
c0_lo = lo(2 * MU_IV / iv.pi * G_lo)
c0_hi = hi(2 * MU_IV / iv.pi * G_hi)
print("c_0(1/28) in [", p(c0_lo, 30), ",", p(c0_hi, 30), "]  (certified)")
print("1/4 + c_0(1/28) in [", p(mp.mpf(1) / 4 + c0_lo, 30), ",", p(mp.mpf(1) / 4 + c0_hi, 30), "]")
print("c_0(1/28) by quadrature:", p(2 * MU / mp.pi * G_quad(MU, th1), 30))

print()
print("== independent certified lower bound for c_0(1/28) (left Riemann sum, increasing integrand) ==")
iv.dps = 25
Nsum = 100000
a_hi = I(hi(a_mu))
b_lo = I(TH1_LO)
h = (b_lo - a_hi) / Nsum
acc = I(0)
for k in range(1, Nsum):
    x = a_hi + k * h
    sx = iv.sin(x)
    v = 1 - MU_IV ** 2 / (sx * sx)
    assert lo(v) > 0
    acc += iv.sqrt(v)
low = lo(2 * MU_IV / iv.pi * h * acc)
print("Riemann-sum lower bound (N = %d): c_0(1/28) >= %s" % (Nsum, p(low, 12)))
iv.dps = 50

print()
print("== I(eta) = G(theta_1) - G(arcsin(1/28) + eta) (Proposition C), certified lower bounds ==")
for eta in ["0.01", "0.005", "0.002", "0.001"]:
    ta = I(hi(a_mu)) + I(eta)
    Ilo = lo(G_iv(MU_IV, TH1_LO)) - hi(G_iv(MU_IV, ta))
    print("eta = %-6s I(eta) >= %s   (float: %s)" % (eta, p(Ilo, 15),
          p(G_float(MU, th1) - G_float(MU, mp.asin(MU) + mp.mpf(eta)), 15)))

print()
print("== c_0(1/(4k)) for odd k (other order ratios m' = n/(4k)) ==")
for k in [3, 5, 7, 9, 11, 13]:
    mu = mp.mpf(1) / (4 * k)
    print("k = %2d  mu = 1/%-3d  c_0 = %s" % (k, 4 * k, p(2 * mu / mp.pi * G_float(mu, th1), 12)))
c0f = lambda x: 2 * x / mp.pi * G_float(x, th1)
best = mp.findroot(lambda x: mp.diff(c0f, x), mp.mpf("0.035"))
print("max over real mu in (0, sin theta_1): mu* =", p(best, 10), " c_0(mu*) =", p(c0f(best), 12),
      " (1/mu* =", p(1 / best, 6), ")")

print()
print("== Lemma A*: Delta_n = Delta_n(arcsin(1/28)) ==")


def Delta(n, th):
    n = mp.mpf(n)
    return ((1 + 1 / (4 * n)) * mp.log(mp.sqrt(3)) + mp.acosh(mp.cot(th) / mp.sqrt(3)) / (2 * n)
            + n * mp.sqrt(4 * n + 5) / (2 * mp.sqrt(3) * mp.sqrt(n * n - 1) * (2 * n - 1)))


for n in [1008, 2128, 2268, 6188]:
    print("n = %5d  Delta_n = %s" % (n, p(Delta(n, mp.asin(MU)), 8)))
print("check 1/2 - sin(theta_c) <= 1/(2(2n-1)) for n = 2..10^4:",
      all(mp.mpf(1) / 2 - mp.sqrt(n * n - 1) / (2 * n + 1) <= 1 / mp.mpf(2 * (2 * n - 1)) for n in range(2, 10001)))
print("int_0^{pi/6} dt/sigma: quad =", p(mp.quad(lambda t: 1 / sig(t), [0, mp.pi / 6]), 20),
      " ; log sqrt 3 =", p(mp.log(mp.sqrt(3)), 20))
t = mp.mpf("0.05")
print("int_t^{pi/6} dt/(4 sin^2 sigma) - (1/2) arccosh(cot t/sqrt 3) at t = 0.05:",
      p(mp.quad(lambda u: 1 / (4 * mp.sin(u) ** 2 * sig(u)), [t, mp.pi / 6]) - mp.acosh(mp.cot(t) / mp.sqrt(3)) / 2, 5))

print()
print("== Lemma A(ii): f(n) = n^2/4 - 1/4 - 0.02 (n+1/2)^2 - n/2 > 0 for n >= 4 ==")
f = lambda n: mp.mpf(n) ** 2 / 4 - mp.mpf(1) / 4 - mp.mpf("0.02") * (n + mp.mpf(1) / 2) ** 2 - mp.mpf(n) / 2
print("f(4) =", p(f(4), 8), "; f(n) > 0 for 4 <= n < 5000:", all(f(n) > 0 for n in range(4, 5000)))

print()
print("== Lemma P*.1: sqrt(K) (pi/4 - arcsin 0.6) > pi, K = (n+1/2)^2 - (n^2-1)/1.44 ==")
for n in [40, 41, 1008]:
    K = (n + mp.mpf(1) / 2) ** 2 - (n * n - 1) / mp.mpf("1.44")
    print("n = %4d  sqrt(K)(pi/4 - arcsin 0.6) = %s" % (n, p(mp.sqrt(K) * (mp.pi / 4 - mp.asin(mp.mpf("0.6"))), 8)))
print("arcsin 0.6 =", p(mp.asin(mp.mpf("0.6")), 10), "; pi =", p(mp.pi, 10))
print("(1 - 1/(2 pi))/pi =", p((1 - 1 / (2 * mp.pi)) / mp.pi, 10))
print("sqrt(1-0.49^2)/0.49 (bound for |cot| where sin >= 0.49) =", p(mp.sqrt(1 - mp.mpf("0.49") ** 2) / mp.mpf("0.49"), 8))
