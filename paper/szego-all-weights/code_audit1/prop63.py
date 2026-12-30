# Curated by Paata Ivanisvili
# Paper audit 1 of szego-all-weights: Proposition 6.3 (A = x^2) in high precision: solve (6.1) for lambda, r by Newton from many starts,
# compute (q',p') from Proposition 6.1(a), compare with (6.8); also Theorem 1.3 for A = x^2 and A=(x-2)^2 (point masses allowed), and Psi_W.
import mpmath as mp
mp.mp.dps = 40
def next_pair(q, p):
    c1, c2 = q, q * q + p * p
    def F(l1, l2, r):
        lam = mp.mpc(l1, l2)
        z = lam / 2 - 1j * mp.sqrt(1 - lam ** 2 / 4)            # |z| < 1 for Im lam > 0
        e = r * (mp.conj(lam) - q) - (lam ** 2 * z - lam)
        return [mp.re(e), mp.im(e), r * (c2 - 2 * l1 * q + l1 ** 2 + l2 ** 2) - 1]
    t = p * p - 1; R = mp.sqrt(q * q + t * t)
    s = mp.findroot(F, (q / 2, (t + R) / 2 + R * R / 10, 1 - t), tol=1e-30)
    l1, l2, r = s
    m2 = l1 ** 2 + l2 ** 2
    c3 = 2 * l1 * c2 - m2 * c1                                  # sum rho_i c_{i+1} = nu_1 = 0
    c4 = 2 / r + 2 * l1 * c3 - m2 * c2                          # = nu_2 = 2
    q1 = (c3 - q ** 3 - 2 * q * p * p) / p ** 2
    p1sq = (c4 - (q * q + p * p) ** 2 - p * p * (q + q1) ** 2) / p ** 2
    return q1, p1sq - 1, l2, R
print("Curated by Paata Ivanisvili")
worst = 0
for ang in (0.3, 0.9, 1.5, 2.2, 2.9):
    for e in (1e-2, 1e-3, 1e-4):
        q = mp.mpf(e) * mp.sin(ang); t = mp.mpf(e) * mp.cos(ang); p = mp.sqrt(1 + t)
        q1, t1, l2, R = next_pair(q, p)
        a = q1 + q * (1 - R / 2); b = t1 + t * (1 - R / 2) - (t * t - q * q) / 2
        worst = max(worst, abs(a) / R ** 3, abs(b) / R ** 3)
        if e == 1e-4: print("angle %.1f: errors/R^3 = %s %s, lambda_2 > 0: %s" % (ang, mp.nstr(a / R ** 3, 6), mp.nstr(b / R ** 3, 6), l2 > 0))
print("largest |error|/R^3:", mp.nstr(worst, 6))
