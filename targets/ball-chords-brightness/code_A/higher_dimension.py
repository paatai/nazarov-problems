"""Curated by Paata Ivanisvili
Floating point tests for higher dimension (not part of any proof). n = d-1, p = k.
Part 1: the lower bound Phi of (7.6) near the ball, against n(1+p) and n(1+n-p).
Part 2: p = n under the hypothesis min rho^n >= 4(n+1)/(n+2)^2.
Part 3: p = n without any hypothesis, for Q <= (n+1)^n: lower bound of 2 varrho - 2 (Minkowski's determinant inequality instead of the trace,
        min rho from the level set argument) divided by the upper bound eta log(2-exp(-n eta))."""
import numpy as np, warnings
from scipy.integrate import quad
warnings.filterwarnings("ignore")
def Phi(al, x, eta, n, p):
    m = n / p; a = 1 - al; b = 1 + al; k = a / b; q = 1 - eta; t = 1 + k * k * x; A = 2 - b * t ** (-p / 2)
    W2 = 2 + 2 * (1 + p) / n * k * x - q * a * (1 + (n + 1) / n * x)
    return np.where(A < 1, q ** (-n) * np.abs(A) ** m + b ** (n + m) * t ** ((n + 2) / 2) / W2 ** n, np.inf)
print("Part 1: min (Phi-2)/eta^2")
for eps in (0.05, 0.01, 0.002):
    al = np.linspace(0, eps, 401)[:, None]; x = np.concatenate([[0], np.geomspace(1e-9, eps, 200)])[None, :]
    for n, p in ((2, 2), (3, 2), (3, 3), (4, 3), (5, 3), (5, 4), (6, 4), (9, 5)):
        r = min((Phi(al, x, eta, n, p).min() - 2) / eta ** 2 for eta in np.geomspace(1e-4, 1 - 3 ** (-1 / n), 40))
        print("eps=%.3f n=%d p=%d: %.3f  n(1+p)=%d  n(1+n-p)=%d" % (eps, n, p, r, n * (1 + p), n * (1 + n - p)))
print("Part 2: min (Phi-2)/(n eta^2) and the proved lower bound 2(n+1)^2/(n^2+2n+2)")
for n in (2, 3, 4, 5, 8, 15, 40):
    al = np.linspace(0, 1 - 4 * (n + 1) / (n + 2) ** 2, 500)[:, None]; x = np.concatenate([[0], np.geomspace(1e-7, 50, 400)])[None, :]
    r = min((np.nanmin(Phi(al, x, 1 - Q ** (-1 / n), n, n)) - 2) / (n * (1 - Q ** (-1 / n)) ** 2) for Q in np.geomspace(1.0001, (n + 2) ** 2 / (n + 1), 60))
    print(n, "%.3f %.3f" % (r, 2 * (n + 1) ** 2 / (n * n + 2 * n + 2)))
print("Part 3: worst ratio lower/upper (> 1 means contradiction)")
for n in range(2, 8):
    f = lambda t: quad(lambda s: np.sin(s) ** (n - 1), 0, t)[0] / np.sin(t) ** (n - 1)
    c = n * quad(f, 1e-9, np.pi / 2, limit=200)[0]; worst = (9,)
    for y in np.geomspace(0.02, n * np.log(n + 1.0), 160):
        q = np.exp(-y / n); eta = 1 - q
        a = np.geomspace(np.exp(-n * eta * c), 1, 400)[:, None]; b = 2 - a; k = a / b; x = np.concatenate([[0], np.geomspace(1e-5, 1e3, 400)])[None, :] / n
        t = 1 + k * k * x; W2 = 2 * (1 + (1 + n) * k * x) ** (1 / n) - a * q * (1 + x) ** (1 + 1 / n); A = 2 - b * t ** (-n / 2)
        tot = np.where(A < 1, np.exp(y) * A + np.where(W2 > 0, b ** (n + 1) * t ** ((n + 2) / 2) / np.abs(W2) ** n, np.inf), np.inf)
        r = (tot.min() - 2) / (eta * np.log(2 - np.exp(-n * eta)))
        if r < worst[0]: worst = (r, y)
    print("d=%d: %.3f at log Q = %.2f" % ((n + 1,) + worst))
