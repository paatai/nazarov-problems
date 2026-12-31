# Curated by Paata Ivanisvili
# Audit test 4: the intermediate estimates of Sections 3-5 of constructor_A.md, with the true minimal-norm multiplier k.
#   Q1 = ||kappa||^2 eps/(n^2 log 2n)                      (Lemma 4 claims Q1 <= C)
#   Q2 = exp(-2NE) * int |f|^2 exp(-2 Phi) dA              ((4.2) claims Q2 <= C n^C, uniformly in R and in the frequencies)
#   Q3 = exp(-V(a)-NE) * (1/pi) int_{D(a,2)} |f|/(|omega| |a-z|) dA(z)     (first term in Lemma 6: Q3 <= C n^C)
#   Q4 = exp(Phi(a)) / dist(e^{iat}, span{e^{i lam_j t}, j<=N})_{L^2(-1,1)}    (consequence of Lemma 7: Q4 <= C n^C; here a = lam_n)
# kappa: representer of p -> p(0) on span{e^{i lam_j t}} in L^2(-eps,0), eps = n^{-2} (python-flint).
# chi' = (sqrt(N)/eta_0)(1-cos 2 pi u), u in (0,1) the relative depth in the strip S (so |chi'| <= 2 sqrt(N)/eta_0).
import math
import random
import sys
import numpy as np
from scipy.special import spherical_jn
from flint import ctx, arb, acb, acb_mat
from extremal import to_acb, dist2_certified
from phi_tools import phi0_np, average, V

print("Curated by Paata Ivanisvili")
print("Audit test 4: intermediate estimates with the true multiplier")
random.seed(77)
np.seterr(all='ignore')


def Phi_line(x, y, lam, N):
    """Phi(x-iy) on an array x, y>0"""
    s = np.zeros_like(x)
    for z in lam[:N]:
        z = complex(z)
        if z.imag == 0:
            s += phi0_np((x - z.real) / N - 1j * y / N)
        else:
            s += np.array([average(phi0_np, complex((t - z.real) / N, -y / N), z.imag / N) for t in x])
    return s


def multiplier(lam, eps):
    """coefficients d_j of kappa(t)=sum d_j conj(e^{i lam_j t}) on (-eps,0); returns (d, ||kappa||^2)"""
    n = len(lam)
    prec = 400
    while True:
        ctx.prec = prec
        L = [to_acb(z) for z in lam]
        e = arb(eps[0]) / eps[1]

        def I(mu):               # int_{-eps}^0 e^{i mu t}dt
            return e * (acb(0, -1) * mu * e / 2).exp() * (mu * e / 2).sinc()
        G = acb_mat([[I(L[k] - L[j].conjugate()) for j in range(n)] for k in range(n)])
        try:
            d = G.solve(acb_mat([[1]] * n))
            nrm = sum((d[j, 0].conjugate() for j in range(n)), acb(0)).real
            if nrm.is_finite() and nrm > 0 and arb(nrm.rad()) / arb(nrm.mid()) < arb('1e-20'):
                return [d[j, 0] for j in range(n)], nrm, L, e, prec
        except ZeroDivisionError:
            pass
        prec *= 2
        if prec > 60000:
            raise RuntimeError


_GU, _GW = np.polynomial.legendre.leggauss(64)
_PM = np.array([np.polynomial.legendre.Legendre.basis(m)(_GU) for m in range(48)])


def legendre_coefficients(d, L, e):
    """kappa(t), t = -eps/2 + (eps/2)u, is evaluated at Gauss nodes in high precision, then expanded: kappa = sum_m c_m P_m(u)"""
    val = []
    for u in _GU:
        t = e * (arb(float(u)) - 1) / 2
        z = acb(0)
        for j in range(len(L)):
            z += d[j] * (acb(0, -1) * L[j].conjugate() * t).exp()
        val.append(complex(float(z.real.mid()), float(z.imag.mid())))
    val = np.array(val)
    return np.array([(2 * m + 1) / 2 * np.sum(_GW * val * _PM[m]) for m in range(48)])


def k_val(s, c, eps):
    """k(s) = int_{-eps}^0 kappa(t)e^{ist}dt = eps e^{-i s eps/2} sum_m c_m i^m j_m(s eps/2)"""
    z = np.asarray(s, dtype=complex) * eps / 2
    out = np.zeros_like(z)
    for m in range(48):
        out += c[m] * (1j ** m) * spherical_jn(m, z)
    return eps * np.exp(-1j * z) * out


def k_abs(xs, y, c, eps):
    return np.abs(k_val(xs - 1j * y, c, eps))


def run(n, lam, Rm1, label):
    """lam: list with lam[-1] real; R = 1+Rm1"""
    N = n - 1
    eps = 1.0 / n ** 2
    d, nrm, L, e, prec = multiplier(lam, (1, n * n))
    Q1 = float(nrm.mid()) * eps / (n * n * math.log(2 * n))
    c = legendre_coefficients(d, L, e)
    global KERR
    KERR = max(KERR, float(np.max(np.abs(k_val(np.array([complex(z) for z in lam]), c, eps) - 1))))
    s2 = Rm1 * (2 + Rm1)                      # R^2-1
    x0 = 1 / math.sqrt(s2)
    eta0 = N * x0
    R = 1 + Rm1
    En = math.asinh(math.sqrt(s2))
    a = float(complex(lam[-1]).real)
    # integration nodes in depth
    cplx = any(complex(z).imag > 0 for z in lam)
    m = 6 if cplx else 12
    un, wn = np.polynomial.legendre.leggauss(m)
    un = (un + 1) / 2
    wn = wn / 2
    cent = []
    for t in sorted(complex(z).real for z in lam):          # merge centres closer than eta0/2
        if not cent or t - cent[-1] > 0.5 * min(eta0, 1.0):
            cent.append(t)
    # x-nodes: sinh grids centred at every cluster of frequencies, combined by a partition of unity
    v = np.linspace(-1, 1, 101 if cplx else 241)
    Q2 = 0.0
    Q3 = 0.0
    Va = V(complex(a, 0.0), lam[:N])
    for uu, ww in zip(un, wn):
        th = uu / math.sqrt(N)
        y = eta0 * (1 + th)
        chi1 = math.sqrt(N) / eta0 * (1 - math.cos(2 * math.pi * uu))
        g0 = N * float(phi0_np(np.array([-1j * y / N]))[0])
        pref = N * (R * x0 * (1 + th)) - g0 - N * En      # exponent R|y| - N phi_0(-iy/N) - N E, should be <= 1/2
        # Q2: x integral over the line
        U = math.asinh((1e7 * n * n + 10 * max(abs(c) for c in cent)) / min(y, 1.0))
        tot = 0.0
        for ce in cent:
            x = ce + min(y, 1.0) * np.sinh(v * U)
            jac = min(y, 1.0) * np.cosh(v * U) * U * (v[1] - v[0])
            pu = np.zeros_like(x)
            for c2 in cent:
                pu += 1 / (min(y, 1.0) ** 2 + (x - c2) ** 2)
            part = (1 / (min(y, 1.0) ** 2 + (x - ce) ** 2)) / pu
            Ph = Phi_line(x, y, lam, N) - g0
            kk = k_abs(x, y, c, eps)
            tot += np.sum(part * jac * np.exp(-2 * Ph) * kk ** 2)
        Q2 += ww * eta0 / math.sqrt(N) * 0.25 * chi1 ** 2 * math.exp(2 * pref) * tot
        # Q3: x integral over |z-a|<2
        if y < 2:
            X = math.sqrt(4 - y * y)
            U = math.asinh(X / y)
            x = a + y * np.sinh(v * U)
            jac = y * np.cosh(v * U) * U * (v[1] - v[0])
            Ph = Phi_line(x, y, lam, N) - g0
            # V(z)-V(a) <= 2 on D(a,2); use the exact value of V = Phi - log|omega|
            lom = np.zeros_like(x)
            for z in lam[:N]:
                lom += np.log(np.abs(x - 1j * y - complex(z)))
            kk = k_abs(x, y, c, eps)
            integrand = 0.5 * chi1 * kk * np.exp(pref + g0 - lom - Va) / np.abs(x - a - 1j * y)
            # exp(R|y|)/|omega| = exp(R|y| - log|omega|); pref + g0 = R|y| - N E
            Q3 += ww * eta0 / math.sqrt(N) * np.sum(jac * integrand) / math.pi
    # Q4
    dd = dist2_certified(lam[:N], a)
    lomega = sum(math.log(abs(a - complex(z))) for z in lam[:N])
    ctx.prec = 200
    Q4 = math.exp(lomega + Va - 0.5 * float(arb(dd).log()))
    print("n=%2d R-1=%-8.2g eta0=%-9.3g %-28s Q1=%.3f Q2=%.4g Q3=%.4g Q4=%.4g" % (n, Rm1, eta0, label, Q1, Q2, Q3, Q4))
    sys.stdout.flush()
    return Q1, Q2, Q3, Q4


KERR = 0.0
mx = {}
NS = [int(t) for t in sys.argv[1:]] or [2, 3, 5, 8, 12, 16]
for n in NS:
    N = n - 1
    for Rm1 in (1.0 / n ** 2, 0.5, 1e3, 1e12):
        e0 = N / math.sqrt(Rm1 * (2 + Rm1))
        sets = [
            ("spacing 0.01 eta0/n", [0.01 * e0 / n * j for j in range(n)]),          # confluent on the scale of S
            ("spacing eta0/n", [e0 / n * j for j in range(n)]),
            ("random, scale 3 eta0", [random.random() * 3 * e0 for _ in range(n)]),
            ("cluster eta0/100, a at eta0", [0.01 * e0 / n * j for j in range(N)] + [e0]),
            ("spacing 0.3", [0.3 * j for j in range(n)]),
            ("random, scale n", [random.random() * n for _ in range(n)]),
            ("two clusters, distance n", [1e-2 * j for j in range(n // 2)] + [n + 1e-2 * j for j in range(n - n // 2)]),
            ("far apart", [50.0 * j for j in range(n)]),
        ]
        if n <= 5:
            sets += [("complex, scale eta0", [complex(random.random() * e0, random.random() * e0) for _ in range(N)] + [0.5 * e0]),
                     ("complex, scale n", [complex(random.random() * n, random.random() * n) for _ in range(N)] + [0.0])]
        for label, lam in sets:
            q = run(n, lam, Rm1, label)
            for i in range(4):
                key = (n, i + 1)
                mx[key] = max(mx.get(key, 0), q[i])
print("max |k(lam_j)-1| over all sets: %.2g" % KERR)
print("maxima by n:")
for n in NS:
    print("   n=%2d  Q1=%.3f  Q2=%.4g  Q3=%.4g  Q4=%.4g   (exponents log Q/log n: Q2 %.2f, Q3 %.2f, Q4 %.2f)"
          % (n, mx[(n, 1)], mx[(n, 2)], mx[(n, 3)], mx[(n, 4)], math.log(mx[(n, 2)]) / math.log(n), math.log(mx[(n, 3)]) / math.log(n), math.log(mx[(n, 4)]) / math.log(n)))
