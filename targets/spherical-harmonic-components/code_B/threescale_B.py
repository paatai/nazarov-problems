"""Heuristic three-scale estimate (constructor_B.md section 4); numerical evaluation of the heuristic formulas only.
Forbidden-zone rate of p_n^{mu n}: S_mu(theta) = int_theta^{arcsin mu} sqrt(mu^2/sin^2 u - 1) du (S_{1/2} = S of the paper).
A fourth term u * p_n^{m''}(theta) cos(m'' phi) can carry its own checkerboard in the polar sub-cap {theta < theta_2} where
it dominates t h ~ t exp(-n S_{mu'}(theta)), while staying below the cap resolver at the innermost cap row theta_a:
  resolver Y (even L, no extra term):        S_{mu'}(theta_2) = S(theta_a) - log 2
  resolver eps E (odd L):                    S_{mu'}(theta_2) = S(theta_a)
  dedicated resolver v p_n^M cos(M phi), M = 2k m', v ~ eps 2^-n, M/n > sin(theta_1) (cap in its forbidden zone):
                                             S_{mu'}(theta_2) = S_{M/n}(theta_a)
  reduced resolver, M/n <= sin(theta_1): p_n^M oscillates on the cap rows theta > theta_c(M) = arcsin(M/n), so v must stay
  below the cap resolver there:              S_{mu'}(theta_2) = S(theta_c(M)) + S_{M/n}(theta_a) [- log 2 if L even]
(all up to O(log n / n)). The sub-cap gain is gain(theta_2) = max_mu (2 mu/pi) G_mu(theta_2), ~ 0.1154 theta_2^2.
eta -> 0 (theta_a = arcsin mu').  Run: timeout 900 nice -n 10 python3 threescale_B.py > threescale_B.txt
"""
import mpmath as mp

mp.mp.dps = 30


def S(t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


TH1 = mp.findroot(lambda t: S(t) - mp.log(2), mp.mpf("0.097"))


def Smu(mu, th):
    a = mp.asin(mu)
    return mp.quad(lambda u: mp.sqrt(max(mp.mpf(0), mu ** 2 / mp.sin(u) ** 2 - 1)), [th, a])


def G(mu, t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.pi / 2 * (1 - mu) - mp.asin(c / mp.sqrt(1 - mu * mu)) + mu * mp.atan(mu * c / mp.sqrt(s * s - mu * mu))


def gain(th2):
    # the closed form of G loses about 2 |log10 theta_2| digits to cancellation
    with mp.workdps(30 + int(-2 * mp.log10(th2))):
        f = lambda x: -(2 * x * th2 / mp.pi) * G(x * th2, th2)
        xs = mp.mpf(min((f(mp.mpf(k) / 200), k) for k in range(1, 200))[1]) / 200
        v = -f(xs)
    return +v, xs


def theta2(mu, target):
    a = mp.asin(mu)
    lo, hi = mp.mpf("1e-300"), a
    for _ in range(400):
        mid = mp.sqrt(lo * hi)
        if Smu(mu, mid) > target:
            lo = mid
        else:
            hi = mid
    return mp.sqrt(lo * hi)


print("theta_1 = %s, sin theta_1 = %s; check 0.1154 theta_1^2 = %s vs c_0(mu*) = 0.0010859828" % (
    mp.nstr(TH1, 12), mp.nstr(mp.sin(TH1), 8), mp.nstr(0.1154 * TH1 ** 2, 8)))
summary = []
for L in (10, 11, 12, 13, 14, 15, 16):
    mu = mp.mpf(1) / (2 * L)
    ta = mp.asin(mu)
    c0 = 2 * mu / mp.pi * G(mu, TH1)
    print("\nL = %d, mu' = 1/%d, theta_a -> arcsin mu' = %s; S(theta_a) = %s; c_0 = %s" % (
        L, 2 * L, mp.nstr(ta, 8), mp.nstr(S(ta), 8), mp.nstr(c0, 10)))
    cases = []
    if L % 2 == 0:
        cases.append(("resolver Y (even L)", S(ta) - mp.log(2)))
    else:
        cases.append(("resolver eps E (odd L)", S(ta)))
    for k in range(1, 5):
        Mn = mp.mpf(2 * k) / (2 * L)
        if Mn <= mp.sin(TH1):
            thc = mp.asin(Mn)
            # p_n^M oscillates on the outer cap rows theta > theta_c(M); there the cap resolver must dominate it:
            # Y ~ exp(-n S) for even L, eps E ~ 2^-n exp(-n S) for odd L (Y = 0 on the cap meridians)
            target = S(thc) + Smu(Mn, ta) - (mp.log(2) if L % 2 == 0 else 0)
            cases.append(("reduced resolver M = %d m' (M/n = %s)" % (2 * k, mp.nstr(Mn, 5)), target))
            continue
        cases.append(("dedicated resolver M = %d m' (M/n = %s)" % (2 * k, mp.nstr(Mn, 5)), Smu(Mn, ta)))
    best = mp.mpf(0)
    for name, target in cases:
        th2 = theta2(mu, target)
        g, xs = gain(th2)
        best = max(best, g)
        print("  %-45s required S_mu'(theta_2) = %-10s theta_2 = %-12s gain ~ %s (optimal mu''/theta_2 = %s)" % (
            name, mp.nstr(target, 6), mp.nstr(th2, 4), mp.nstr(g, 4), mp.nstr(xs, 3)))
    summary.append((L, c0, best))
print("\nheuristic three-scale totals c_0 + best gain:")
for L, c0, best in summary:
    print("  L = %d: c_0 = %s, best gain = %s, total = %s" % (L, mp.nstr(c0, 10), mp.nstr(best, 4), mp.nstr(c0 + best, 10)))
