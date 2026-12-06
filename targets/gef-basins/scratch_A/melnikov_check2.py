"""
Second version of the Melnikov check (see melnikov_check.py for the setting).
On a real-axis connection gamma from s1 to s2 (real-coefficient f), G = -X on R, so the Melnikov
integrand is  e^{-2 tau} Im(G conj(F')) dtau = e^{-2 tau(x)} Im(G conj F') dx / X
                = -e^{-2 tau(x)} Im F'(x) dx * sign  (with F = h/f),
and we compute it in the x-variable with the endpoint singularities regularised analytically:
 near s1: tau(x) = (1/lam_u) log(|x-s1|/|xp-s1|) - R1(x), R1 regular;
          substitution |x - s1| = |xp - s1| w^{1/alpha}, alpha = 1 - 2/lam_u.
 near s2: tau(x) = (1/|lam_s|) log(|xp-s2|/|x-s2|) + R2(x), R2 regular.
Compared with the finite-difference splitting derivative X(p)^Delta'(0).
Numerics are evidence only.
"""
import numpy as np
from math import factorial
from scipy.integrate import quad
import melnikov_check as mc

f, fp, fpp = mc.make(mc.coef)


def Xr(x):
    return (x - fp(x) / f(x)).real  # X on the real axis (real)


def run_pair(s1, s2, xp, results_split):
    lam_u = (1 - ((fpp(s1) * f(s1) - fp(s1) ** 2) / f(s1) ** 2)).real   # dX/dx at s1
    lam_s = (1 - ((fpp(s2) * f(s2) - fp(s2) ** 2) / f(s2) ** 2)).real   # dX/dx at s2 (negative)
    alpha = 1 - 2 / lam_u
    print(f'lam_u(s1) = {lam_u:.6f}, lam_s(s2) = {lam_s:.6f}, alpha = {alpha:.5f}')
    d1 = abs(xp - s1)
    d2 = abs(xp - s2)
    sg1 = np.sign(s1 - xp)  # direction from p toward s1
    sg2 = np.sign(s2 - xp)

    # R1(x) = int_{xp}^{x} [1/|X| - 1/(lam_u |s1-x'|)] |dx'|  for x between xp and s1
    def R1_integrand(u):  # u = distance from xp toward s1
        x = xp + sg1 * u
        return 1.0 / abs(Xr(x)) - 1.0 / (lam_u * abs(s1 - x))

    cut = 1e-5
    R1_cache = {}

    def R1(dist_from_s1):
        u = d1 - dist_from_s1
        if dist_from_s1 < cut:
            # linear extrapolation from the cut point (R1 is C^1 up to s1)
            ua = d1 - cut
            ub = d1 - 2 * cut
            Ra = quad(R1_integrand, 0, ua, limit=400, epsabs=1e-13, epsrel=1e-13)[0]
            Rb = quad(R1_integrand, 0, ub, limit=400, epsabs=1e-13, epsrel=1e-13)[0]
            slope = (Ra - Rb) / (ua - ub)
            return Ra + slope * (u - ua)
        return quad(R1_integrand, 0, u, limit=400, epsabs=1e-13, epsrel=1e-13)[0]

    def R2_integrand(u):
        x = xp + sg2 * u
        return 1.0 / abs(Xr(x)) - 1.0 / (abs(lam_s) * abs(s2 - x))

    def R2(dist_from_s2):
        u = d2 - dist_from_s2
        if dist_from_s2 < cut:
            ua = d2 - cut
            ub = d2 - 2 * cut
            Ra = quad(R2_integrand, 0, ua, limit=400, epsabs=1e-13, epsrel=1e-13)[0]
            Rb = quad(R2_integrand, 0, ub, limit=400, epsabs=1e-13, epsrel=1e-13)[0]
            slope = (Ra - Rb) / (ua - ub)
            return Ra + slope * (u - ua)
        return quad(R2_integrand, 0, u, limit=400, epsabs=1e-13, epsrel=1e-13)[0]

    for (j, split_val) in results_split:
        def ImFp(x):
            # h = i x^j ; F = h/f ; Im F'(x) = (x^j/f)'(x)
            return ((j * x ** (j - 1) if j > 0 else 0.0) / f(x) - x ** j * fp(x) / f(x) ** 2).real

        # Unstable part: tau in (-inf, 0] <-> x between s1 and xp.
        # integrand dtau = |dx|/|X|; Melnikov density e^{-2tau} Im(G conj F') with G = -X (real):
        # Im(G conj F') = -X * Im(conj F') = X * Im F'.  So e^{-2tau} X ImF' |dx|/|X| = e^{-2tau} sgn(X) ImF' |dx|.
        sX1 = np.sign(Xr(xp))

        def unst(w):
            dist = d1 * w ** (1 / alpha)
            x = s1 - sg1 * dist
            # e^{-2tau} = (dist/d1)^{-2/lam_u} e^{2 R1}
            # |dx| = d1/alpha w^{1/alpha - 1} dw ; (dist/d1)^{-2/lam_u} = w^{-(1-alpha)/alpha}
            return sX1 * ImFp(x) * np.exp(2 * R1(dist)) * d1 / alpha

        def stab(v):
            dist = d2 * v
            x = s2 - sg2 * dist
            # tau = (1/|lam_s|) log(d2/dist) + R2(dist); e^{-2tau} = (dist/d2)^{2/|lam_s|} e^{-2R2}
            if dist == 0:
                return 0.0
            return sX1 * ImFp(x) * (dist / d2) ** (2 / abs(lam_s)) * np.exp(-2 * R2(dist)) * d2

        Mu = quad(unst, 0, 1, limit=200, epsabs=1e-11, epsrel=1e-11)[0]
        Ms = quad(stab, 0, 1, limit=200, epsabs=1e-11, epsrel=1e-11)[0]
        M = Mu + Ms
        print(f'h = i z^{j}: Melnikov integral = {M:.10f}   splitting X(p)^Delta\'(0) = {split_val:.10f}   rel.diff = {abs(M - split_val) / abs(M):.2e}')


if __name__ == '__main__':
    s1, s2 = 1.945069369625159, 1.029600876748803
    U1, U2 = mc.U_of(f, complex(s1)), mc.U_of(f, complex(s2))
    ell = 0.5 * (U1 + U2)
    p0 = mc.branch_point(f, fp, fpp, complex(s1), 'u', complex(-1.0), ell)
    xp = p0.real
    print('p =', p0)
    split = [(0, -5.6900603411e+00), (1, -7.8458647287e+00), (2, -9.4601591044e+00)]
    run_pair(s1, s2, xp, split)
