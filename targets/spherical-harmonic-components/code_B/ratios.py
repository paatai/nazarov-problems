"""c_0(mu) for the order ratios L = m/m' (mu' = 1/(2L)), in high precision, plus the real maximiser.

c_0(mu) = (2 mu/pi) G_mu(theta_1),  G_mu(t) = int_{arcsin mu}^t sqrt(1 - mu^2/sin^2 u) du
closed form (paper Lemma 4.12(d)):
  G_mu(t) = (pi/2)(1-mu) - arcsin(cos t/sqrt(1-mu^2)) + mu*arctan(mu cos t/sqrt(sin^2 t - mu^2)),
theta_1: S(theta_1) = log 2,  S(t) = (1/2) artanh(sqrt(1-4 sin^2 t)/cos t) - arccosh(2 cos t/sqrt 3).
Floating point with 50 digits, cross-checked by quadrature.  Interval brackets are in certify_B.py.
Run: nice -n 10 python3 ratios.py > ratios.txt
"""
import mpmath as mp

mp.mp.dps = 50


def S(t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


theta1 = mp.findroot(lambda t: S(t) - mp.log(2), mp.mpf('0.097'))


def G(mu, t):
    s, c = mp.sin(t), mp.cos(t)
    return (mp.pi / 2 * (1 - mu) - mp.asin(c / mp.sqrt(1 - mu * mu))
            + mu * mp.atan(mu * c / mp.sqrt(s * s - mu * mu)))


def c0(mu, t=None):
    t = theta1 if t is None else t
    return 2 * mu / mp.pi * G(mu, t)


def c0_quad(mu):
    f = lambda u: mp.sqrt(max(mp.mpf(0), 1 - mu ** 2 / mp.sin(u) ** 2))
    return 2 * mu / mp.pi * mp.quad(f, [mp.asin(mu), (mp.asin(mu) + theta1) / 2, theta1])


print("theta_1 =", mp.nstr(theta1, 40))
print("sin theta_1 =", mp.nstr(mp.sin(theta1), 30), " (cap nonempty iff mu < sin theta_1, i.e. L >= 6)")
print()
print(" L  mu'=1/(2L)   c_0(1/(2L))                      quad check (diff)   parity / resolver")
best = None
for L in range(6, 41):
    mu = mp.mpf(1) / (2 * L)
    v = c0(mu)
    d = v - c0_quad(mu)
    kind = "odd: eps*E (Y=0 on cap meridians)" if L % 2 else (
        "even, L=2k, k odd: Y+eps*E same sign (<0)" if (L // 2) % 2 else "even, L=2k, k even: Y dominates (>0)")
    print("%2d  1/%-3d  %s  %9.1e   %s" % (L, 2 * L, mp.nstr(v, 25), float(d), kind))
    if best is None or v > best[1]:
        best = (L, v)
print()
print("best integer ratio: L =", best[0], " c_0 =", mp.nstr(best[1], 30))
mu_star = mp.findroot(lambda mu: mp.diff(lambda x: c0(x), mu), mp.mpf(1) / 26)
print("real maximiser mu* =", mp.nstr(mu_star, 30), " = 1/", mp.nstr(1 / mu_star, 20))
print("c_0(mu*) =", mp.nstr(c0(mu_star), 30))
print("c_0(1/26) - c_0(1/28) =", mp.nstr(c0(mp.mpf(1) / 26) - c0(mp.mpf(1) / 28), 20))
print("c_0(mu*) - c_0(1/26)  =", mp.nstr(c0(mu_star) - c0(mp.mpf(1) / 26), 20))
print("relative gain of 1/26 over 1/28:", mp.nstr((c0(mp.mpf(1) / 26) / c0(mp.mpf(1) / 28) - 1) * 100, 6), "%")
print()
print("best ratio within each admissible family:")
for name, Ls in [("L odd", range(7, 41, 2)), ("L = 2 mod 4 (k odd)", range(6, 41, 4)), ("L = 0 mod 4 (k even)", range(8, 41, 4))]:
    Lb = max(Ls, key=lambda L: c0(mp.mpf(1) / (2 * L)))
    print("  %-22s L = %2d, c_0 = %s" % (name, Lb, mp.nstr(c0(mp.mpf(1) / (2 * Lb)), 20)))
