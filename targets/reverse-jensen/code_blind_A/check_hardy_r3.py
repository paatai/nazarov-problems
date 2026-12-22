"""Evidence (not proof) for P2 with Brownian motion itself: a closed-form example with sup of the mean = infinity.

R^3, generator Delta, q(z) = eps |z|^{-2}, |y| = 1, |x| = r -> 0, cos(angle(x,y)) = c.  Hardy's inequality gives ||T|| = 4 eps.
In spherical harmonics the Green function of -Delta - eps|z|^{-2} is
    G_eps(x,y) = sum_l (2l+1)/(4 pi) P_l(c) r^{a_l - 1/2} / (2 a_l),   a_l = sqrt((l+1/2)^2 - eps),
so E_{x,y}[exp A] = G_eps/G_0 and E_{x,y}[A] = eps * (d/d eps G_eps at eps = 0)/G_0 = G_2/G.
"""
import mpmath as mp

mp.mp.dps = 25


def moments(eps, r, c, lmax=400):
    g0 = 1 / mp.sqrt(1 + r * r - 2 * r * c) / (4 * mp.pi)
    g_eps = g_2 = mp.mpf(0)
    for l in range(lmax):
        a0 = l + mp.mpf(1) / 2
        a = mp.sqrt(a0 ** 2 - eps)
        weight = (2 * l + 1) / (4 * mp.pi) * mp.legendre(l, c)
        term = weight * r ** (a - mp.mpf(1) / 2) / (2 * a)
        g_eps += term
        g_2 += weight * (-1 / (2 * a0)) * r ** l * (mp.log(r) / (2 * a0) - 1 / (2 * a0 ** 2))
        if l > 5 and abs(term) < mp.mpf(10) ** -20:
            break
    return g_eps / g0, eps * g_2 / g0


if __name__ == "__main__":
    for eps in ("0.05", "0.15", "0.24"):
        for r in ("1e-1", "1e-3", "1e-6", "1e-12", "1e-24"):
            expo, mean = moments(mp.mpf(eps), mp.mpf(r), mp.mpf("0.3"))
            assert expo >= mp.exp(mean)      # Jensen
            print(f"||T||={float(4 * mp.mpf(eps)):4.2f}  |x|={r:>6s}  E[A]={mp.nstr(mean, 6):>9s}  E[exp A]={mp.nstr(expo, 7):>12s}  "
                  f"log E[exp A]/E[A]={mp.nstr(mp.log(expo) / mean, 5)}")
