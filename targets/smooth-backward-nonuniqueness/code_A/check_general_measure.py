# Curated by Paata Ivanisvili
"""Check of Lemma 12.1 (constructor_A2.md, Part VII) for a nearly critical measure:
dn(u) = du/log(u)^2 on [2,infinity), discretized geometrically (the lemma holds for every positive measure,
so it holds exactly for the discrete one).  Omega(lambda) ~ lambda/log(lambda).
(1) descent inequality (VII.3): sup_s Re D(s)/min(s^2,|s|) for xi=z=0 and for small xi,z;
(2) (VII.2): log|W(tau,y)/W(tau,y')| + sqrt(r0) Im(y-y'), for real and complex tau;
(3) W(tau,y)=0 for tau<0 (relative to |W| at tau>0)."""
import mpmath as mp
import numpy as np
mp.mp.dps = 30
rho = mp.mpf("1.08")
us = [2 * rho ** j for j in range(0, 700)]
wt = [u * mp.log(rho) / mp.log(u) ** 2 for u in us]
un = np.array([float(u) for u in us]); wn = np.array([float(x) for x in wt])
delta = np.pi / 8


def Om(l):
    return mp.fsum(w * mp.log(1 + l / u) for u, w in zip(us, wt))


def dOm(r):
    return mp.fsum(w / (r + u) for u, w in zip(us, wt))


def NN(r):
    return mp.fsum(w * (r / (r + u)) ** 2 for u, w in zip(us, wt))


def Psi_parts(r0, s):
    """returns phi(w)*N0 for w = i s exp(i delta sgn s), numpy vectorized over s"""
    w = 1j * s * np.exp(1j * delta * np.sign(s))
    a = float(r0) / (float(r0) + un)
    aw = np.outer(w, a)
    return w, ((aw - np.log1p(aw)) * wn).sum(axis=1)


def logW_rel(r0, N0, xi, y, npts=200001):
    """W up to the common factor exp(r0 tau0 - Omega(r0)) r0/(2 pi i)"""
    z = np.sqrt(float(r0)) * y / float(N0)
    S = 60 / np.sqrt(float(N0))
    s = np.linspace(-S, S, npts)
    w, ph = Psi_parts(r0, s)
    E = ph + float(N0) * (xi * (1 + w) + 1j * z * np.sqrt(1 + w))
    m = E.real.max()
    f = np.exp(E - m) * 1j * np.exp(1j * delta * np.sign(s))
    I = f.sum() * (s[1] - s[0])
    return m + np.log(abs(I))


for r0 in (mp.mpf(10) ** 4, mp.mpf(10) ** 5, mp.mpf(10) ** 6):
    N0, tau0 = NN(r0), dOm(r0)
    print("r0=%s  tau0=%s  N(r0)=%s  N/sqrt(r)=%s  disc radius/eps = N/r = %s" % (mp.nstr(r0, 3), mp.nstr(tau0, 5), mp.nstr(N0, 5), mp.nstr(N0 / mp.sqrt(r0), 4), mp.nstr(N0 / r0, 4)))
    s = np.concatenate([-np.logspace(3, -5, 400), np.logspace(-5, 3, 400)])
    w, ph = Psi_parts(r0, s)
    print("   (VII.3) sup_s Re D/min(s^2,|s|) at xi=z=0: %.4f  (must be negative, c'=0.19/2)" % (ph.real / float(N0) / np.minimum(s ** 2, abs(s))).max())
    for xi in (0.0, 0.01j, 0.01 * np.exp(1j)):
        row = []
        for (y, yp) in [(2.2 + 0.45j, -0.9 + 0.15j), (3.0 + 0.6j, 0.1 + 0.0j), (-2.5 + 0.5j, 0.6 + 0.05j)]:
            v = logW_rel(r0, N0, xi, y) - logW_rel(r0, N0, xi, yp) + np.sqrt(float(r0)) * (y - yp).imag
            row.append("%.3f (relative to sqrt(r0): %.4f)" % (v, v / np.sqrt(float(r0))))
        print("   xi=%s: log ratio + sqrt(r0) Im(y-y') = %s" % (np.round(xi, 4), "; ".join(row)))

# (3) vanishing for tau<0, by direct quadrature on Re lambda = sigma
sg = mp.mpf(200)
Oms = Om(sg)


def Wdirect(tau, y):
    g = lambda v: mp.exp(mp.mpc(sg, v) * tau + mp.mpc(0, 1) * mp.sqrt(mp.mpc(sg, v)) * y - Om(mp.mpc(sg, v)) + Oms - sg * max(tau, 0))
    pts = [0, 5, 20, 60, 150, 400, 1000, 3000]
    return (mp.quad(g, pts, maxdegree=5) + mp.quad(lambda v: g(-v), pts, maxdegree=5)) / (2 * mp.pi)


mp.mp.dps = 15
tpos = dOm(sg)
print("(3) |W(tau,1)| e^{Omega(sigma)}: tau=%s: %s ; tau=-0.5: %s" % (mp.nstr(tpos, 4), mp.nstr(abs(Wdirect(tpos, 1)), 5), mp.nstr(abs(Wdirect(mp.mpf("-0.5"), 1)), 5)))
