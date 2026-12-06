"""E6: constants of Theorems B1/B2 (fine grids; the maximized functions are smooth on compact sets).
Multi-site windows: production <= C_L + C_R with C_L = 1 (x<=1) and
  C_R = max_{0<=z<=1} [ z (1 + sqrt(3 + 2z - 4z^2)) / 4 - z^2 ].
Single-site windows (j = i, B = A, no constraint z <= 2B^2 - B):
  max over A>=0, 0<=z<=1, w <= w(z) of  max(0, 2A-1) - A^2/2 + z (A - 2A^2) + z w / 2."""
import numpy as np

z = np.linspace(0, 1, 400001)
wz = (1 + np.sqrt(3 + 2 * z - 4 * z ** 2)) / 2
CR = z * wz / 2 - z ** 2
print("C_R = %.6f at z = %.5f (w = %.5f, B = %.5f)" % (CR.max(), z[CR.argmax()], wz[CR.argmax()],
                                                       (1 + np.sqrt(1 + 8 * z[CR.argmax()])) / 4))
cstar = 1 + CR.max()
print("c* = 1 + C_R = %.6f" % cstar)

A = np.linspace(0, 4, 4001)[:, None]
zz = np.linspace(0, 1, 2001)[None, :]
ww = (1 + np.sqrt(3 + 2 * zz - 4 * zz ** 2)) / 2
F = np.maximum(0, 2 * A - 1) - A ** 2 / 2 + zz * (A - 2 * A ** 2) + zz * ww / 2
k = np.unravel_index(F.argmax(), F.shape)
print("single-site max = %.6f at A = %.4f, z = %.4f" % (F.max(), A[k[0], 0], zz[0, k[1]]))

t = np.linspace(0, 10, 100001)
b1 = 1 + t
b2 = 0.75 + np.sqrt(9 / 16 + cstar * t)
cross = t[np.argmax(b2 < b1)]
print("B2 beats B1 for t > %.4f ; bounds at t=1,5,10,100: " % cross,
      [round(min(1 + s, 0.75 + np.sqrt(9 / 16 + cstar * s)), 4) for s in (1, 5, 10, 100)])
print("A's bound 6.62(1+t) at t=5: %.2f" % (6.62 * 6))
