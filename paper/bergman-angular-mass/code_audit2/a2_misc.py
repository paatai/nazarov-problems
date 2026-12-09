"""Auditor 2: small floating-point checks (evidence only).
 (1) Remark 2.6, blind route: sup_x (alpha+1)(2G(x)+(1-x)^alpha) at alpha = 0.786 (claimed 5.358, attained at x = 0).
 (2) Where the crude bound 2G(x)+(1-x)^alpha alone is <= 2G(1) for alpha = 1.14 (so B is only needed below that point).
 (3) Remark 2.12: first-order expansion of ||f_t||/||Re f_t|| for f_t = i(z - t z^3), by quadrature.
"""
import numpy as np
import mpmath as mp

a = 0.786
xs = np.linspace(0, 1 - 1e-9, 20001)
G = lambda al, x: float(mp.hyp2f1(1 - al / 2, 1 - al / 2, 2, x))
vals = np.array([(a + 1) * (2 * G(a, x) + (1 - x) ** a) for x in xs[::20]])
i = vals.argmax()
print(f"(1) alpha=0.786: max over x of (a+1)(2G+(1-x)^a) = {vals.max():.6f} at x = {xs[::20][i]:.4f}; "
      f"value at x=0: {vals[0]:.6f}; limit at 1 (= g(0.786)): {(a + 1) * 2 * float(mp.gamma(a) / mp.gamma(1 + a / 2) ** 2):.6f}")

al = 1.14
G1 = float(mp.gamma(al) / mp.gamma(1 + al / 2) ** 2)
f = lambda x: 2 * G(al, x) + (1 - x) ** al - 2 * G1
lo, hi = 0.5, 0.95
assert f(lo) > 0 > f(hi)
for _ in range(50):
    m = 0.5 * (lo + hi)
    lo, hi = (m, hi) if f(m) > 0 else (lo, m)
xc = 0.5 * (lo + hi)
print(f"(2) alpha=1.14: crude bound 2G(x)+(1-x)^a <= 2G(1) for x >= {xc:.5f} (checked: f(0.95)={f(0.95):.2e} < 0, "
      f"f({xc - 0.01:.3f})={f(xc - 0.01):.2e} > 0)")

# (3)
xg, wg = np.polynomial.legendre.leggauss(400)
r = 0.5 * (xg + 1)
wr = 0.5 * wg * r
nt = 4096
t = (np.arange(nt) + 0.5) * 2 * np.pi / nt
Z = r[:, None] * np.exp(1j * t[None, :])
W = wr[:, None] * (2 * np.pi / nt)
for tt in [0.0, 0.01, 0.02, 0.04]:
    ft = 1j * (Z - tt * Z ** 3)
    R = (np.abs(ft) * W).sum() / (np.abs(ft.real) * W).sum()
    print(f"(3) t={tt:<5} ratio={R:.7f}  (pi/2)(1+t/5)={np.pi / 2 * (1 + tt / 5):.7f}")
