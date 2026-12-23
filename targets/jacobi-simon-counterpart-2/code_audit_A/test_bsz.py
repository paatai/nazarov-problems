"""Theorem 3: q = 0, spectrum [-2,2], A = x^4.  alpha_n = 0.4 (-1)^n n^-s + 0.4 n^-t,
   p_{n+1}^2 = (1 - alpha_{n-1})(1 + alpha_n).  (8.2) holds iff s > 1/6 and t > 1/4;
   (r2) for p holds iff t > 1/4."""
import numpy as np
from jacobi_lib import *

A = weight([(0, 4)])
L = 300000
n = np.arange(1, L + 1).astype(float)
cut = (4000, 16000, 64000, 256000)
for s, t in ((0.20, 0.30), (0.20, 0.28), (0.18, 0.35), (0.20, 0.20), (0.20, 0.15), (0.13, 0.40), (0.10, 0.40)):
    al = 0.4 * (-1.0) ** n * n ** (-s) + 0.4 * n ** (-t)
    p = np.sqrt((1 - al[:-1]) * (1 + al[1:]))
    q = np.zeros_like(p)
    x = 2 * (p - 1)
    r2 = np.cumsum((x[2:] + 2 * x[1:-1] + x[:-2]) ** 2)
    H = [H_two_sided(A, p[:m], q[:m]) for m in cut]
    inc = np.diff(H)
    print(f's={s:.2f} t={t:.2f}: H = ' + ' '.join(f'{h:.5f}' for h in H) + ' | increments ' + ' '.join(f'{i:.5f}' for i in inc)
          + ' | sum (r2)^2 ' + ' '.join(f'{r2[m - 3]:.4f}' for m in cut)
          + ('  [hypotheses of Theorem 3 hold]' if s > 1 / 6 and t > 1 / 4 else ''))
