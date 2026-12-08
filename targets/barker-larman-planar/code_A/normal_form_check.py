"""Phase 2, check of the leading-order normal form [numerical]. For a computed body (hp_gn coefficients, used in binary64):
r(theta) = tan(theta - a) is the backward tangent length on chord theta, u = r - 1 = v + w (R-even + R-odd), lambda = ell - 2.
Prediction from T_ell^2 ~ time-1 map of H = eps*lambda(theta) - eps^3/3 on {H = 0}: lambda = w^2/3 + O(delta^3), and
v = w^2/6 - (w^2)'/4 + O(delta^3). Prints the sup norms of the leading terms and of the two remainders.
Usage: python normal_form_check.py coeff_file1.txt coeff_file2.txt ...
"""
import sys
import numpy as np

G = 4096
th = np.pi * np.arange(G) / G
for f in sys.argv[1:]:
    c = {int(p[0]): float(p[1]) for p in (ln.split() for ln in open(f) if not ln.startswith("#")) if len(p) == 2}
    kk = np.array(sorted(c))
    cf = np.array([c[k] for k in kk])
    g = lambda p: (np.cos(np.outer(p, kk)) @ cf) * np.cos(p - th) - 1
    ends = []
    for side in (-1, 1):
        lo, hi = th.copy(), th + side * np.pi / 2
        for _ in range(60):
            mid = (lo + hi) / 2
            pos = g(mid) > 0
            lo, hi = np.where(pos, mid, lo), np.where(pos, hi, mid)
        ends.append((lo + hi) / 2)
    a, b = ends
    r = np.tan(th - a)
    lam = r + np.tan(b - th) - 2
    u = r - 1
    uR = np.roll(u, -G // 2)
    w, v = (u - uR) / 2, (u + uR) / 2
    m = np.fft.fftfreq(G, d=1.0 / G) * 2
    dw2 = np.real(np.fft.ifft(1j * m * np.fft.fft(w * w)))
    sup = lambda x: np.max(np.abs(x))
    print(f"{f}: delta={c[2]:.3g}  sup|w|={sup(w):.4f}  sup|lambda|={sup(lam):.3e}  sup|lambda - w^2/3|={sup(lam - w * w / 3):.3e}"
          f"  sup|v|={sup(v):.3e}  sup|v - w^2/6 + (w^2)'/4|={sup(v - w * w / 6 + dw2 / 4):.3e}"
          f"  sup|lambda(theta+pi/2)-lambda|={sup(np.roll(lam, -G // 2) - lam):.1e}")
