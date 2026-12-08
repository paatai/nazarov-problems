"""Paper audit 1 scratch checks (evidence only).

(a) Remark 6.1: mu_k(alpha) = cos(alpha) - sin(k alpha)/(k sin(alpha)), alpha = pi/2 - beta.
    Claims: k = 2 mod 4: mu_k = (k^2-4) beta^3/6 + O(k^4 beta^5); k = 0 mod 4: mu_k = 2 beta + O(k^2 beta^3),
    absolute constants for k*beta <= 1; c(alpha) <= mu_6^2 = (256/9) beta^6 (1 + O(beta^2)); 1/2 - D = (beta + sin b cos b)/pi.
(b) Section 6.4 body: h_1(s) = 1 + 0.05 sin^4(2s)(1 + 0.7 cos 2s) on [0, pi/2], completed by rotated polarity
    (Example 4.5 with c = 1): h_K = h_1 on [0, pi/2], h_K(nu) = 1/rho_1(nu - pi/2) on [pi/2, pi], h_K(nu + pi) = h_K(nu).
    Both pieces are real-analytic near the junctions nu = pi/2 and nu = pi, so the order of contact is read off from
    one-sided derivatives.
"""
import mpmath as mp

mp.mp.dps = 40


def mu(k, beta):
    a = mp.pi / 2 - beta
    return mp.cos(a) - mp.sin(k * a) / (k * mp.sin(a))


print("(a) Remark 6.1 remainders, normalised by k^4 beta^5 (k=2 mod 4) and k^2 beta^3 (k=0 mod 4), k*beta <= 1")
worst2 = worst0 = mp.mpf(0)
for k in range(2, 201, 2):
    for j in range(1, 41):
        beta = mp.mpf(j) / (40 * k)
        m = mu(k, beta)
        if k % 4 == 2:
            worst2 = max(worst2, abs((m - (k * k - 4) * beta ** 3 / 6) / (k ** 4 * beta ** 5)))
        else:
            worst0 = max(worst0, abs((m - 2 * beta) / (k ** 2 * beta ** 3)))
print("   sup |remainder|/(k^4 beta^5), k=2 mod 4:", mp.nstr(worst2, 6))
print("   sup |remainder|/(k^2 beta^3), k=0 mod 4:", mp.nstr(worst0, 6))
for beta in (mp.mpf("0.1"), mp.mpf("0.01"), mp.mpf("0.001")):
    a = mp.pi / 2 - beta
    r = mu(6, beta) ** 2 / (mp.mpf(256) / 9 * beta ** 6)
    D = (a - mp.sin(a) * mp.cos(a)) / mp.pi
    print("   beta=%s: mu_6^2/((256/9)beta^6) = %s ; (1/2-D) - (beta+sin b cos b)/pi = %s ; mu_2 = %s"
          % (mp.nstr(beta, 3), mp.nstr(r, 12), mp.nstr(mp.mpf(1) / 2 - D - (beta + mp.sin(beta) * mp.cos(beta)) / mp.pi, 3),
             mp.nstr(mu(2, beta), 3)))
cmin = min(mu(k, mp.mpf("0.01")) ** 2 for k in range(4, 400, 2))
print("   beta=0.01: min over even 4<=k<400 of mu_k^2 =", mp.nstr(cmin, 8), " mu_6^2 =", mp.nstr(mu(6, mp.mpf("0.01")) ** 2, 8))

print("\n(b) one-sided derivatives of h_K at the junctions of the Section 6.4 body")


def h1(s):
    return 1 + mp.mpf("0.05") * mp.sin(2 * s) ** 4 * (1 + mp.mpf("0.7") * mp.cos(2 * s))


def dh1(s):
    return mp.diff(h1, s)


def phi1(s):
    return s + mp.atan(dh1(s) / h1(s))


def rho1(phi):
    s = mp.findroot(lambda u: phi1(u) - phi, phi, tol=mp.mpf(10) ** (-36))
    return mp.sqrt(h1(s) ** 2 + dh1(s) ** 2)


def B(nu):
    return 1 / rho1(nu - mp.pi / 2)


for name, left, right, x_l, x_r in (("nu = pi/2", h1, B, mp.pi / 2, mp.pi / 2),
                                    ("nu = pi = 0", B, h1, mp.pi, mp.mpf(0))):
    dl = [mp.diff(left, x_l, j) for j in range(5)]
    dr = [mp.diff(right, x_r, j) for j in range(5)]
    print("   %-11s left  h^(0..4) = %s" % (name, [mp.nstr(v, 8) for v in dl]))
    print("   %-11s right h^(0..4) = %s" % ("", [mp.nstr(v, 8) for v in dr]))
print("   expected 4th derivatives: 24*0.24 = 5.76 (h_1 at pi/2), -24*1.36 = -32.64 (1/rho_1 at 0), "
      "-24*0.24 = -5.76 (1/rho_1 at pi/2), 24*1.36 = 32.64 (h_1 at 0)")
mr = min(h1(s) + mp.diff(h1, s, 2) for s in mp.linspace(0, mp.pi / 2, 801))
print("   min r_1 on [0, pi/2] (801 points):", mp.nstr(mr, 8))
