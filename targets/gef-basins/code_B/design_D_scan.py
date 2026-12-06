import numpy as np
from design_D import L, Lp, grad, Ufun, saddle_y, rotated_curve, C
ys = saddle_y()
side = 1.3579552325289994 + 0.434456664040768j
for dx in [0.005, 0.01]:
    for dy in [0.01, 0.02, 0.03, 0.05]:
        for th in [0.01, 0.02, 0.03, 0.05, 0.07]:
            P0 = dx + 1j * (ys + dy)
            W, ok = rotated_curve(P0, th, 0.15, ds=5e-4)
            if not ok:
                print("dx=%.3f dy=%.3f th=%.3f : escapes" % (dx, dy, th)); continue
            d = np.diff(W); mid = 0.5 * (W[1:] + W[:-1]); n = -1j * d / np.abs(d)
            marg = ((-grad(mid)) * np.conj(n)).real
            print("dx=%.3f dy=%.3f th=%.3f : ok end %s  min margin %.2e  maxImag %.3f  dist side %.3f" % (
                dx, dy, th, np.round(W[-1], 3), marg.min(), W.imag.max(), np.abs(W - side).min()))
