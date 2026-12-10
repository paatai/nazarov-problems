"""Locate the maximum of |theta|/(delta*Lambda_i) in B2's Lemma 4.1 (evidence only):
coarse grid in double precision, then the maximiser is re-evaluated at 30 digits."""
import numpy as np, mpmath as mp
def ratio_np(a, z, d):
    y = a + z
    Fy = np.sign(y) * np.abs(y) ** (1 - d)
    small = np.abs(a) <= 2
    th_s = Fy - a - z
    lam_s = 1 + (2 + np.abs(z)) * np.log(3 + np.abs(z))
    Fa = np.sign(a) * np.abs(a) ** (1 - d); Fpa = (1 - d) * np.abs(a) ** (-d)
    th_l = Fy - Fa - Fpa * z
    lam_l = 8 + z**2 / 2 + 2 * np.abs(z) * np.log(3 + np.abs(z))
    return np.where(small, np.abs(th_s) / (d * lam_s), np.abs(th_l) / (d * lam_l))
best = (0, None)
A, Zg = np.meshgrid(np.linspace(-8, 8, 3201), np.linspace(-12, 12, 4801), indexing="ij")
for d in [0.5, 0.45, 0.4, 0.3, 0.2, 0.1, 0.01, 0.001, 1e-6]:
    with np.errstate(divide="ignore", invalid="ignore"):
        R = ratio_np(A, Zg, d)
    R = np.nan_to_num(R)
    i = np.unravel_index(np.argmax(R), R.shape)
    print(f"delta={d:g}: max ratio {R[i]:.6f} at a={A[i]:.4f}, z={Zg[i]:.4f}")
    if R[i] > best[0]: best = (R[i], (d, A[i], Zg[i]))
mp.mp.dps = 30
d, a, z = [mp.mpf(str(t)) for t in best[1]]
y = a + z
th = mp.sign(y) * abs(y) ** (1 - d) - a - z if abs(a) <= 2 else None
lam = 1 + (2 + abs(z)) * mp.log(3 + abs(z))
print("overall max (double):", best[0], "at", best[1])
if th is not None:
    print("30-digit value at the maximiser:", mp.nstr(abs(th) / (d * lam), 12))
