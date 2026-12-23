"""q = 0, spectrum [-2,2]: Dp in l^2 does not imply (S-1) alpha in l^2.
   p^2 = 1 - t_k^2 and p = 1 on alternate blocks of length 5/t_k, t_k = 0.5 k^-0.3."""
import numpy as np

al = -0.4
prev_p2 = 1 - 0.16
sDp = sDa = 0.0
lo = hi = al
for k in range(1, 20001):
    t = 0.5 * k ** (-0.3)
    for p2 in (1 - t * t, 1.0):
        for _ in range(int(5 / t)):
            new = p2 / (1 - al) - 1            # p_{n+1}^2 = (1 - alpha_{n-1})(1 + alpha_n)
            sDa += (new - al) ** 2
            sDp += (np.sqrt(p2) - np.sqrt(prev_p2)) ** 2
            prev_p2, al = p2, new
            lo, hi = min(lo, al), max(hi, al)
    if k in (20, 200, 2000, 20000):
        print(f'k={k}: sum |Dp|^2 = {sDp:.5f}, sum |D alpha|^2 = {sDa:.5f}, range of alpha [{lo:.3f},{hi:.4f}]')
