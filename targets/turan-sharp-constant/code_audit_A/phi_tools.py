# Curated by Paata Ivanisvili
# phi_0, v and their Poisson averages (Lemma 2 of constructor_A.md) in double precision.
# Averages int F(s-x')P_beta(x')dx' are computed with x' = beta*tan(theta), P_beta(x')dx' = dtheta/pi, by Gauss-Legendre
# panels graded geometrically towards the points x' = Re s, Re s +- 1 (logarithmic / square-root singularities of phi_0, v
# when Im s is small) and towards theta = +-pi/2 (logarithmic growth of v).
import math
import numpy as np

_gx, _gw = np.polynomial.legendre.leggauss(12)
_gx = (_gx + 1) / 2
_gw = _gw / 2
_LEV = 44
# graded nodes on (0,1): dyadic panels towards 0 on (0,1/2) and towards 1 on (1/2,1)
_n, _w = [], []
for _k in range(1, _LEV):
    a, b = 2.0 ** (-_k - 1), 2.0 ** (-_k)
    _n.append(a + (b - a) * _gx)
    _w.append((b - a) * _gw)
_n.append(2.0 ** (-_LEV) * _gx)
_w.append(2.0 ** (-_LEV) * _gw)
_LO = np.concatenate(_n)          # distances from an endpoint, relative to the length of the interval
_LW = np.concatenate(_w)


def v_np(z):
    w = np.sqrt(1 - z * z)
    return w.real - np.log(np.abs(1 + w))


def phi0_np(z):
    w = np.sqrt(1 - z * z)
    return w.real - np.log(np.abs(1 + w)) + np.log(np.abs(z))


def average(fun, s, beta):
    """int fun(s - x') P_beta(x') dx' for a complex number s, beta > 0.
    All angles and differences are formed without cancellation, so |Re s|/beta may be arbitrarily large or small."""
    xs, y = s.real, s.imag
    t = (xs - 1.0, xs, xs + 1.0)                     # break points
    off = (1.0, 0.0, -1.0)                           # xs - t_k
    lens = (math.atan2(beta, -t[0]), math.atan2(beta * (t[1] - t[0]), beta * beta + t[0] * t[1]),
            math.atan2(beta * (t[2] - t[1]), beta * beta + t[1] * t[2]), math.atan2(beta, t[2]))
    tot = 0.0
    for i in range(4):
        d = _LO * lens[i]
        sd, cd = np.sin(d), np.cos(d)
        for sg in (1.0, -1.0):                       # from the left end (theta = end + d), from the right end (theta = end - d)
            if i == 0 and sg > 0:
                z = xs + beta * cd / sd              # theta = -pi/2 + d
            elif i == 3 and sg < 0:
                z = xs - beta * cd / sd              # theta = pi/2 - d
            else:
                k = i - 1 if sg > 0 else i           # break point t_k at this end
                # beta*tan(theta) - t_k = sg*sin d*(beta^2+t_k^2)/(beta*cos d - sg*t_k*sin d)
                z = off[k] - sg * sd * (beta * beta + t[k] * t[k]) / (beta * cd - sg * t[k] * sd)
            tot += lens[i] * float(np.sum(_LW * fun(z + 1j * y)))
    return tot / math.pi


def vbeta(s, beta):
    return float(v_np(np.array([s]))[0]) if beta == 0 else average(v_np, s, beta)


def phibeta(s, beta):
    return math.log(abs(s - 1j * beta)) + vbeta(s, beta)


def Phi(s, lam):
    """Phi(s) of Section 2 for the N points in lam"""
    N = len(lam)
    t = 0.0
    for z in lam:
        z = complex(z)
        t += phibeta((s - z.real) / N, z.imag / N)
    return t


def V(s, lam):
    N = len(lam)
    t = -N * math.log(N)
    for z in lam:
        z = complex(z)
        t += vbeta((s - z.real) / N, z.imag / N)
    return t
