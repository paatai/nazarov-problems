"""Check of the Geronimus construction for arithmetic progressions (constructor_A §5).

For step delta in (0, 2pi/3): beta = 3 delta/2, a = cos(beta/2), alpha_n = -a.
Claimed weight (w.r.t. dtheta/2pi) on the arc |theta - pi| < beta:
    w(theta) = sqrt(sin^2(theta/2) - a^2) / ((1 - a) sin(theta/2)).
Checks: total mass 1, Gram matrix of recursion-generated phi_n equals identity,
max |phi_n| on the middle third, bounds on W(x) = (delta/2pi) w(pi + delta (x - 1/2)).
"""
import numpy as np

def nodes(beta, m=4000):
    # theta = pi + beta*cos(phi), phi in (0, pi); Gauss-Legendre in phi
    g, gw = np.polynomial.legendre.leggauss(m)
    phi = (g + 1) * np.pi / 2
    dphi = gw * np.pi / 2
    theta = np.pi + beta * np.cos(phi)
    dtheta = beta * np.sin(phi) * dphi
    return theta, dtheta

def weight(theta, a):
    s = np.sin(theta / 2)
    return np.sqrt(np.maximum(s**2 - a**2, 0)) / ((1 - a) * s)

def phis(z, a, n):
    rho = np.sqrt(1 - a * a)
    p, ps = np.ones_like(z), np.ones_like(z)
    out = [p]
    for _ in range(n - 1):
        p, ps = (z * p + a * ps) / rho, (ps + a * z * p) / rho
        out.append(p)
    return np.array(out)

for delta in [1e-3, 0.01, 0.1, 0.5, 1.0, 1.5, 2.0, 2.09]:
    beta = 1.5 * delta
    a = np.cos(beta / 2)
    th, dth = nodes(beta)
    w = weight(th, a)
    mass = np.sum(w * dth) / (2 * np.pi)
    n = 40
    P = phis(np.exp(1j * th), a, n)
    Gm = (P * (w * dth / (2 * np.pi))) @ P.conj().T
    err = np.max(np.abs(Gm - np.eye(n)))
    # middle third: x in [0,1] <-> theta = pi + delta (x - 1/2)
    x = np.linspace(0, 1, 2001)
    thx = np.pi + delta * (x - 0.5)
    Pm = phis(np.exp(1j * thx), a, 400)
    supmid = np.max(np.abs(Pm))
    Wx_I = (delta / (2 * np.pi)) * weight(thx, a)
    xx = np.linspace(-1, 2, 6001)[1:-1]
    Wx_all = (delta / (2 * np.pi)) * weight(np.pi + delta * (xx - 0.5), a)
    print(f"delta={delta:7.3g} mass={mass:.12f} |Gram-I|={err:.2e} "
          f"max|phi_n| on I (n<400)={supmid:.4f}  W on I in [{Wx_I.min():.4f},{Wx_I.max():.4f}]  max W on 3I={Wx_all.max():.4f}")
