"""Hostile audit, W001-Q6: the T2 lower bound is attained by Chebyshev approximants Q(u_eps), Q(t)=T_{n-1}(2t/(1-x)-1),
u_eps(t)=(e^{i eps t}-1)/(i eps)=t e^{i eps t/2} sinc(eps t/2) (frequencies k*eps), as eps -> 0.  Evidence only."""
import numpy as np

t = np.linspace(0, 1, 400001)
lines = ["n  x  eps | R(best E)/T_{n-1}((1+x)/(1-x))  R(E=end interval)/T  | spread (n-1)eps"]


def cheb(m, z):
    a, b = np.ones_like(z), z.copy()
    for _ in range(m - 1):
        a, b = b, 2 * z * b - a
    return b if m else a


for n in (8, 16, 32, 64):
    for x in (0.001, 0.01, 0.04):
        eps = 1e-3 / n ** 2
        u = t * np.exp(1j * eps * t / 2) * np.sinc(eps * t / (2 * np.pi))
        a = np.abs(cheb(n - 1, 2 * u / (1 - x) - 1))
        k = int(round(x * len(t)))
        R = np.sort(a)[::-1][0] / np.sort(a)[::-1][k]
        Rend = a.max() / a[t <= 1 - x].max()
        T = np.cosh((n - 1) * np.arccosh((1 + x) / (1 - x)))
        lines.append(f"{n:2d} {x:.3f} {eps:.1e} | {R/T:.5f}  {Rend/T:.5f} | {(n-1)*eps:.1e}")
print("\n".join(lines))
open(__file__.replace(".py", "_out.txt"), "w").write("\n".join(lines) + "\n")
