"""Evidence only: orthonormal Legendre polynomials of L^2(1_{[-1,2]}), q_n(x) = sqrt((2n+1)/3) P_n((2x-1)/3),
are bounded by 1 on I = [0,1] (|t| <= 1/3). Compares with the Bernstein-Szego bound |q_n|^2 < (2n+1)/(sqrt2 pi n)."""
import numpy as np

t = np.linspace(-1 / 3, 1 / 3, 20001)
P0, P1 = np.ones_like(t), t.copy()
worst, worst_n = 1 / np.sqrt(3), 0
ratio_max = 0
for n in range(1, 20001):
    if n > 1:
        P0, P1 = P1, ((2 * n - 1) * t * P1 - (n - 1) * P0) / n
    q2 = (2 * n + 1) / 3 * np.max(P1 ** 2)
    ratio_max = max(ratio_max, q2 / ((2 * n + 1) / (np.sqrt(2) * np.pi * n)))
    if np.sqrt(q2) > worst:
        worst, worst_n = np.sqrt(q2), n
print(f"max_(n<=20000) sup_I |q_n| = {worst:.6f} at n = {worst_n}")
print(f"max ratio |q_n|^2 / ((2n+1)/(sqrt2 pi n)) = {ratio_max:.6f} (Bernstein-Szego predicts < 1)")
