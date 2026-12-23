"""Theorem 4 for N = 4,...,7: base weights (2,1,N-3) at p1 = t^2 d - it, p2 = t^2 d + 2it, infinity; then p1 is split into two points and
infinity into N-3 points (zeros of w^n - 1, slightly perturbed), so that both edges of the digon go to the same points.  Input for driver.cpp."""
import sys
import numpy as np
for N in (4, 5, 6, 7):
    psi = 0.75 * min(np.pi / 6, np.pi / N); rs = np.sqrt(3 / (N - 3)); d = 4 * np.cos(psi) / rs; t = {4: 0.03, 5: 0.02, 6: 0.01, 7: 0.006}[N]
    p1, p2 = t * t * d - 1j * t, t * t * d + 2j * t; e = 0.05 * t; n = N - 3
    for split in (0, 1):
        pts = [(p1, 2), (p2, 1)] if not split else [(p1 + e * np.exp(1j * np.pi / 4), 1), (p1 - e * np.exp(1j * np.pi / 4), 1), (p2, 1)]
        if n == 1: pts.append((None, 1))
        elif not split: pts.append((None, n))
        else:                                                      # directions +-psi at infinity: choose a zero at w = tau > 0 (its basin has the width 2 pi/n)
            tau = 0.05 * t * t; w = tau * np.exp(2j * np.pi * np.arange(n) / n) * (1 + 0.05 * np.arange(n)); pts += [(1 / x, 1) for x in w]
        print(len(pts)); [print("inf 0 %d" % w if z is None else "%.17g %.17g %d" % (z.real, z.imag, w)) for z, w in pts]
        print(f"N={N} {'simple points' if split else 'weighted base'}: t={t}, psi={psi:.4f} < min(pi/6, pi/N)", file=sys.stderr)
