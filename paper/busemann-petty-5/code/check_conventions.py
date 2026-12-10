#!/usr/bin/env python3
"""Convention check: for the ellipsoid E_{R,Z} in R^{2k+2} (a (BP5) body), with psi measured from the axis,
   g(z) = rho(arccos z)^{n-1},  H(s) = h(arcsin s),  I_k(s) = int_0^s g(z) (s^2 - z^2)^{k-1} dz
must equal C' s^{2k-1} / H(s) with C' = beta_k R^{n-1} Z (B (0.1)).  Uses 30-digit quadrature."""
import mpmath as mp
mp.mp.dps = 30
for k in (2, 3, 4):
    n = 2 * k + 2
    beta = mp.quad(lambda x: (1 - x * x) ** (k - 1), [0, 1])
    for (R, Z) in ((1, mp.mpf('0.6')), (mp.mpf('1.3'), mp.mpf('2.1'))):
        rho = lambda psi: 1 / mp.sqrt(mp.sin(psi) ** 2 / R ** 2 + mp.cos(psi) ** 2 / Z ** 2)
        h = lambda al: mp.sqrt(R ** 2 * mp.sin(al) ** 2 + Z ** 2 * mp.cos(al) ** 2)
        g = lambda z: rho(mp.acos(z)) ** (n - 1)
        Cp = beta * R ** (n - 1) * Z
        err = 0
        for s in (mp.mpf('0.2'), mp.mpf('0.55'), mp.mpf('0.9'), mp.mpf(1)):
            I = mp.quad(lambda z: g(z) * (s * s - z * z) ** (k - 1), [0, s])
            err = max(err, abs(I - Cp * s ** (2 * k - 1) / h(mp.asin(s))) / I)
        print("k=%d n=%d R=%s Z=%s  max rel. error %s" % (k, n, mp.nstr(R, 3), mp.nstr(Z, 3), mp.nstr(err, 3)))
