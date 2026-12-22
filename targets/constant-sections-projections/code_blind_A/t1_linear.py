# Curated by Paata Ivanisvili
"""Leading order equation  A(alpha beta) = A(alpha) A(beta)  on (0,1], where A f(R) = mean of f(R y) for the density c(1-y^2)^{(d-4)/2}.
In z=R^2, w=t^2, nu=(d-2)/2, y=w^{-1/2}beta this is  I^nu(alpha y) = abar I^nu y,  equivalently (fractional Leibniz)
   (alpha-abar) y = sum_{j>=1} binom(nu,j) abar^{(j)} I^j y .
alpha - abar = delta(z) = z (z-z0)^2 (P+Q z/z0).   Solve from z0 (flat solution) and test the original identity by quadrature."""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import gamma, binom
from numpy.polynomial import polynomial as Po


def coeffs(d, z0, P, Q):
    nu = (d - 2) / 2
    ck = np.array([gamma(k + .5) * gamma(nu + .5) / (gamma(.5) * gamma(k + nu + .5)) for k in range(5)])
    # delta in the normalized variable s=z/z0 : s(s-1)^2(P+Q s)
    dl = np.array([0, P, Q - 2 * P, P - 2 * Q, Q]) / z0 ** np.arange(5)
    ab = np.zeros(5); ab[1:] = dl[1:] * ck[1:] / (1 - ck[1:])        # abar_k = c_k alpha_k, delta_k=(1-c_k) alpha_k
    al = ab / ck
    return nu, al, ab, dl


def solve(d, z0, P, Q):
    nu, al, ab, dl = coeffs(d, z0, P, Q)
    D = [ab]
    for j in range(4):
        D.append(Po.polyder(D[-1]))
    dd = Po.polyval(z0, Po.polyder(dl, 2)); a1 = Po.polyval(z0, D[1])
    C = 2 * nu * a1 / dd
    if C <= 0:
        return nu, al, ab, dl, C, 0, None, None
    def yfun(z, V):      # V=(I^1 y, ..., I^4 y)
        return sum(binom(nu, j) * Po.polyval(z, D[j]) * V[j - 1] for j in range(1, 5)) / Po.polyval(z, dl)
    def rhs(z, V):
        return np.array([yfun(z, V), V[0], V[1], V[2]])
    h = C / 40
    # scaled start: V1 = 1 at z0+h ; the higher integrals follow from V_j ~ V_{j-1} (z-z0)^2/C
    V0 = np.array([1, h * h / C, (h * h / C) ** 2, (h * h / C) ** 3]) * np.exp(-40)
    s = solve_ivp(rhs, [z0 + h, 1], V0, method="DOP853", rtol=1e-12, atol=1e-30, dense_output=True)
    return nu, al, ab, dl, C, h, (lambda z: yfun(z, s.sol(z))), s


if __name__ == "__main__":
    print("sign condition: C>0 <=> abar'(z0) delta''(z0) > 0.  abar'(z0)=(S1 P+S2 Q)/z0, delta''(z0)=2(P+Q)/z0^2")
    for d in range(3, 14):
        nu = (d - 2) / 2
        r = [0] + [gamma(k + nu + .5) * gamma(.5) / (gamma(k + .5) * gamma(nu + .5)) - 1 for k in range(1, 5)]
        S1 = 1 / r[1] - 4 / r[2] + 3 / r[3]; S2 = 2 / r[2] - 6 / r[3] + 4 / r[4]
        print("   d=%2d  S1=%+.6f S2=%+.6f  S1-S2=%+.6f   degree 7 (Q=0) %s" % (d, S1, S2, S1 - S2, "works" if S1 > 1e-12 else "fails"), flush=True)
    for d, z0, P, Q in ((3, .7, 1, -1.05), (3, .8, 1, -1.02), (5, .7, 1, 0), (7, .7, 1, 0), (6, .7, 1, 0), (5, .7, 1, -.95)):
        nu, al, ab, dl, C, h, y, s = solve(d, z0, P, Q)
        print("d=%d z0=%.2f P=%g Q=%g: abar'(z0)=%.4g delta''(z0)=%.4g  C=%.4g" % (d, z0, P, Q, Po.polyval(z0, Po.polyder(ab)), Po.polyval(z0, Po.polyder(dl, 2)), C), flush=True)
        if C <= 0:
            print("   sign condition fails for this (P,Q)"); continue
        sgn = 1 / y(1.0)
        for z in (z0 + 3 * h * 4, .5 * (1 + z0), .95, 1.0):
            # substitution w = z - r^2 removes the endpoint singularity for d=3
            f = lambda r, g: 2 * r ** (2 * nu - 1) * sgn * y(z - r * r) * g(z - r * r)
            top = np.sqrt(z - z0 - h)
            i1 = quad(f, 0, top, args=(lambda w: Po.polyval(w, al),), epsabs=1e-12, epsrel=1e-10, limit=100)[0]
            i2 = quad(f, 0, top, args=(lambda w: 1.0,), epsabs=1e-12, epsrel=1e-10, limit=100)[0]
            print("   z=%.4f  I(alpha y)=%.12g  abar I(y)=%.12g  relative difference %.2e" % (z, i1, Po.polyval(z, ab) * i2, (i1 - Po.polyval(z, ab) * i2) / (abs(i1) + 1e-300)), flush=True)
