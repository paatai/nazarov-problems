# Curated by Paata Ivanisvili
# Hostile audit of constructor_A3.md: the explicit case x_0 = 0, multiplicity 6 (w = pi/2), with R(z) = (z - z^3)/4: R s = sin^2(phi) = 1 + O(xi^2).
# Then Q(x)_{2n} = -((q_n-q_{n-1})^2 + (p_{n+1}-p_{n-1})^2)/16, Q(x)_{2n+1} = -(p_{n+1}-p_n)(q_{n+1}-q_{n-1})/8.
# Same test as correction_line.py: amplitude L^{-4/3}, complex envelope; H_A / (D sum ||z'''||^2 + ||alpha||_6^6) must stay bounded for y + Q(y).
import numpy as np, mpmath as mp
from correction_line import dens, setup, _sh as sh
w = mp.pi / 2; A, Phi, a0 = setup(w); D = 4 * mp.mpf(2) ** 6 * mp.mpf("1.3")
f = lambda t: (mp.mpf("0.8") + mp.mpc(0, "0.7") * t) * mp.exp(-t * t / 2); I3 = mp.quad(lambda t: abs(mp.diff(f, t, 3)) ** 2, [-9, -3, 0, 3, 9])
print("    L    Gamma(a)   explicit Q   Q without its odd part   q_n^2/4 only")
for L in (16, 32, 64, 128):
    amp = mp.mpf(L) ** (-mp.mpf(4) / 3); T = 7 * L + (7 * L) % 2; ns = range(-T, T + 1); p = 16; off = -T - p
    a = np.array([mp.mpf(0)] * p + [2 * mp.re(amp * f(mp.mpf(n) / L) * mp.expj(w * n)) for n in ns] + [mp.mpf(0)] * p, object)
    ev = np.arange(off, off + len(a)) % 2 == 0; y = sh(a, -1) - sh(a, -3)
    G = np.where(ev, np.array([2 * (mp.sqrt(v) - 1) for v in (1 - sh(a, -3)) * (1 - sh(a, -2) ** 2) * (1 + sh(a, -1))], object), (1 - sh(a, -2)) * sh(a, -1) - (1 + sh(a, -2)) * sh(a, -3))
    d1, d2 = sh(y, 1) - sh(y, -1), sh(y, 2) - sh(y, -2)                 # x_{2n} = 2(p_n - 1), x_{2n+1} = q_n
    Qe, Qo = -d1 ** 2 / 16 - d2 ** 2 / 64, -d1 * d2 / 16; q2 = -sh(y, 1) ** 2 / 4
    den = 2 * D * amp ** 2 * I3 / mp.mpf(L) ** 5 + sum(abs(v) ** 6 for v in a)
    print(f"{L:5d} " + " ".join(f"{float(dens(x, off, Phi, a0) / den):14.4f}" for x in (G, y + np.where(ev, Qe, Qo), y + np.where(ev, Qe, Qe * 0), y + np.where(ev, q2, q2 * 0))), flush=True)
