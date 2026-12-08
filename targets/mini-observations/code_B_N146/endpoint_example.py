"""Endpoint balayage example for N146 (evidence only).

u(z) = g_K(z) - m*G_K(z,0),  K = [x0,1], x0 = m^2  (critical case),
Riesz measure  mu = omega_K - m*omega_0 + m*delta_0  (a probability measure).

On [0,x0), with y = (1+x0-2x)/(1-x0) = cosh(alpha), cosh(A) = (1+x0)/(1-x0), the identity
cosh A - cosh alpha = 2 sinh((A+alpha)/2) sinh((A-alpha)/2) gives the stable form
  u(x) = m log x + alpha - m log(1-x0) - 2 m log sinh((A+alpha)/2).

Checks:
 (1) closed form of u against a direct quadrature of U^mu + C (C fixed by u = 0 at an interior point of K);
 (2) u <= 0 on [0,1] (sampled);
 (3) sublevel sets {u<=-t} = [0,x_t]; ratio x_{c delta}/x_delta^c versus (4 e^-2 m^2)^(1-c) and log(1/|E|).
"""
import mpmath as mp

mp.mp.dps = 60


def params(m):
    x0 = mp.mpf(m) ** 2
    A = mp.acosh((1 + x0) / (1 - x0))
    return x0, A


def u_closed(x, m):
    x0, A = params(m)
    x = mp.mpf(x)
    if x >= x0:
        return mp.mpf(0)
    if x == 0:
        return -mp.inf
    al = mp.acosh((1 + x0 - 2 * x) / (1 - x0))
    return m * mp.log(x) + al - m * mp.log(1 - x0) - 2 * m * mp.log(mp.sinh((A + al) / 2))


def U_mu(z, m):
    """int log|z-t| d(omega_K - m omega_0)(t) + m log|z|, by quadrature in t = x0+(1-x0) sin^2 th."""
    x0, _ = params(m)
    z = mp.mpf(z)
    T = lambda th: x0 + (1 - x0) * mp.sin(th) ** 2
    f = lambda th: mp.log(abs(z - T(th))) * (1 - m * mp.sqrt(x0) / T(th)) * 2 / mp.pi
    pts = [0, mp.pi / 2]
    if x0 < z < 1:
        pts = [0, mp.asin(mp.sqrt((z - x0) / (1 - x0))), mp.pi / 2]
    return mp.quad(f, pts) + m * mp.log(abs(z))


def u_quad(x, m):
    x0, _ = params(m)
    zstar = (x0 + 1) / 2
    return U_mu(x, m) - U_mu(zstar, m)


def x_level(t, m):
    """solve u(x) = -t on (0,x0); u is increasing there. Bisection in log x."""
    x0, _ = params(m)
    lo, hi = mp.log(x0) - 10 * t / m - 50, mp.log(x0)
    for _ in range(300):
        mid = (lo + hi) / 2
        if u_closed(mp.e ** mid, m) <= -t:
            lo = mid
        else:
            hi = mid
    return mp.e ** lo


if __name__ == "__main__":
    print("(1) closed form vs quadrature")
    for m in [mp.mpf("0.1"), mp.mpf("0.3")]:
        x0, _ = params(m)
        for x in [x0 / 1000, x0 / 10, x0 / 2, 0.9 * x0, (1 + x0) / 3, mp.mpf("0.7")]:
            a, b = u_closed(x, m), u_quad(x, m)
            print(f"  m={mp.nstr(m, 2)} x={mp.nstr(x, 6):>10s} closed={mp.nstr(a, 14):>20s} "
                  f"quad={mp.nstr(b, 14):>20s} diff={mp.nstr(a - b, 3)}")

    print("(2) max of u on a grid of (0,x0) (should be <= 0; u = 0 on [x0,1])")
    for m in [mp.mpf("0.2"), mp.mpf("0.05"), mp.mpf("0.01")]:
        x0, _ = params(m)
        mx = max(u_closed(x0 * k / 4000, m) for k in range(1, 4000))
        print(f"  m={mp.nstr(m, 3)}: max u = {mp.nstr(mx, 6)}")

    print("(3) ratio R = |{u<=-c d}|/|E|^c")
    for c, d in [(mp.mpf("0.5"), mp.mpf(1)), (mp.mpf("0.25"), mp.mpf(1)), (mp.mpf("0.5"), mp.mpf(4))]:
        print(f"  c={c}, delta={d}")
        for m in [mp.mpf(s) for s in ["0.1", "0.03", "0.01", "0.003", "0.001", "0.0003"]]:
            xd, xcd = x_level(d, m), x_level(c * d, m)
            R = xcd / xd ** c
            L = mp.log(1 / xd)
            pred = (4 * mp.e ** -2 * m ** 2) ** (1 - c)
            print(f"   m={mp.nstr(m, 3):6s} log(1/|E|)={mp.nstr(L, 6):>9s} R={mp.nstr(R, 6):>12s} "
                  f"R/(4e^-2m^2)^(1-c)={mp.nstr(R / pred, 6):>8s} "
                  f"R*L^(1-c)={mp.nstr(R * L ** (1 - c), 5):>9s} "
                  f"R*L^(2(1-c))={mp.nstr(R * L ** (2 * (1 - c)), 5):>8s}")
