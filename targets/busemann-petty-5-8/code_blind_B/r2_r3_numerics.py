"""R2/R3 numerical evidence (mpmath, 30 digits). Evidence only.

1. Ellipsoids E_{R,Z} satisfy (BP5) through the section formula of Lemma lem:section, for n = 3..12 and non-integer n:
   max_s |H_E(s) A_n[g_E](s) / C - 1|, C = Z kappa_{n-1} R^{n-1}.
2. The comparison family u_b(s) = (R^-2 + b s^2)^(-1/2) solves the reduced equation
       int_0^1 u(sx)^{n-1} dm_n(x) = R^{n-2} u(s)
   on its whole domain, including b < -R^-2 (s < 1/(R sqrt(-b))).
3. R2(a) on ellipsoids: (n-4) R (mu'/mu - 1) = Z^2/R for n = 5..14 (mu, mu' as in R2), and H_E'(1) = R(n-3) - R(n-4) mu'/mu.
4. R2(b) on ellipsoids: r_e r_p = R Z with r_e = Z^2/R, r_p = R^2/Z (trivial) and the polar expansion
   H(s) = Z [1 - (1 - R kappa_e) s^2 / 2] + o(s^2) derived from (BP5) and the equatorial jet.
"""
import mpmath as mp

mp.mp.dps = 30


def m_weight_norm(n):
    return mp.quad(lambda x: (1 - x * x) ** (mp.mpf(n - 4) / 2), [0, 1])


def kappa(m):
    return mp.pi ** (mp.mpf(m) / 2) / mp.gamma(mp.mpf(m) / 2 + 1)


def c_n(n):
    # c_n = 2 |S^{n-3}| / (n-1), |S^m| = 2 pi^{(m+1)/2} / Gamma((m+1)/2)
    return 2 * (2 * mp.pi ** (mp.mpf(n - 2) / 2) / mp.gamma(mp.mpf(n - 2) / 2)) / (n - 1)


def A_n(g, s, n):
    return c_n(n) * mp.quad(lambda x: g(s * x) * (1 - x * x) ** (mp.mpf(n - 4) / 2), [0, 1])


print("1. ellipsoids, (BP5) residual via Lemma lem:section")
for (R, Z) in [(mp.mpf(1), mp.mpf(2)), (mp.mpf('1.7'), mp.mpf('0.45'))]:
    for n in [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, mp.mpf('3.5'), mp.mpf('6.25')]:
        b = Z ** -2 - R ** -2
        g = lambda z, n=n, b=b: (R ** -2 + b * z * z) ** (-(mp.mpf(n) - 1) / 2)
        H = lambda s: mp.sqrt(Z ** 2 * (1 - s * s) + R ** 2 * s * s)
        C = Z * kappa(n - 1) * R ** (n - 1)
        worst = max(abs(H(s) * A_n(g, s, n) / C - 1) for s in [mp.mpf(j) / 10 for j in range(0, 11)])
        print(f"  R={mp.nstr(R,3)} Z={mp.nstr(Z,3)} n={mp.nstr(n,4):>5s}: max |H A/C - 1| = {mp.nstr(worst, 3)}")

print("2. u_b solves the reduced equation, all b (domain R^-2 + b s^2 > 0)")
R = mp.mpf('1.3')
for n in [3, 4, 5, 6, mp.mpf('7.5'), 10]:
    norm = m_weight_norm(n)
    for b in [mp.mpf(-3) / R ** 2, mp.mpf('-1.5') / R ** 2, mp.mpf('-0.5') / R ** 2, mp.mpf('0.7'), mp.mpf(5)]:
        smax = mp.mpf(1) if b > -R ** -2 else min(mp.mpf(1), 0.999 / (R * mp.sqrt(-b)))
        worst = 0
        for j in range(1, 11):
            s = smax * j / 10
            u = lambda z: (R ** -2 + b * z * z) ** mp.mpf(-0.5)
            lhs = mp.quad(lambda x: u(s * x) ** (n - 1) * (1 - x * x) ** (mp.mpf(n - 4) / 2), [0, 1]) / norm
            rhs = R ** (n - 2) * u(s)
            worst = max(worst, abs(lhs / rhs - 1))
        print(f"  n={mp.nstr(n,3):>4s} b*R^2={mp.nstr(b*R**2,3):>5s} s<= {mp.nstr(smax,4):>6s}: max rel. error {mp.nstr(worst,3)}")

print("3. R2(a) on ellipsoids: (n-4) R (mu'/mu - 1) vs Z^2/R")
for (R, Z) in [(mp.mpf(1), mp.mpf(2)), (mp.mpf('1.7'), mp.mpf('0.45')), (mp.mpf(2), mp.mpf(3))]:
    b = Z ** -2 - R ** -2
    for n in range(5, 15):
        p = mp.mpf(n - 4) / 2
        g = lambda z: (R ** -2 + b * z * z) ** (-(mp.mpf(n) - 1) / 2)
        mu = mp.quad(lambda z: g(z) * (1 - z * z) ** p, [0, 1])
        mup = mp.quad(lambda z: g(z) * (1 - z * z) ** (p - 1), [0, 1])
        re = (n - 4) * R * (mup / mu - 1)
        Hp1 = R * (n - 3) - R * (n - 4) * mup / mu
        print(f"  R={mp.nstr(R,3)} Z={mp.nstr(Z,3)} n={n:2d}: r_e={mp.nstr(re,15)}  Z^2/R={mp.nstr(Z**2/R,15)}"
              f"  H'(1) formula - (R^2-Z^2)/R = {mp.nstr(Hp1 - (R**2 - Z**2)/R, 3)}")

print("4. R2(b) polar expansion on ellipsoids: [H_E(s) - Z(1 - (1 - R k_e) s^2/2)]/s^2 -> 0, k_e = R/Z^2")
for (R, Z) in [(mp.mpf(1), mp.mpf(2)), (mp.mpf('1.7'), mp.mpf('0.45'))]:
    ke = R / Z ** 2
    for s in [mp.mpf('1e-2'), mp.mpf('1e-3'), mp.mpf('1e-4')]:
        H = mp.sqrt(Z ** 2 * (1 - s * s) + R ** 2 * s * s)
        print(f"  R={mp.nstr(R,3)} Z={mp.nstr(Z,3)} s={mp.nstr(s,2)}: {mp.nstr((H - Z*(1 - (1 - R*ke)*s*s/2))/s**2, 5)}")
