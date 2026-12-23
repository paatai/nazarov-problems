"""Exceptional configuration A(2)=A(-2)=A(x0^2-2)=A(2-x0^2)=0 for a generic angle:
   pure wave dj_j = c j^-1/4 cos(theta j + tau): is H_A of the truncations bounded?"""
import numpy as np
from jacobi_lib import *


def run(A, theta, tau, s=0.25, c=0.5, cut=(1000, 4000, 16000, 64000, 256000)):
    L = cut[-1]
    n = np.arange(1, L + 1)
    x = lambda j: c * j ** (-s) * np.cos(theta * j + tau)
    p, q = 1 + x(2.0 * n) / 2, x(2.0 * n + 1)
    return [H_two_sided(A, p[:m], q[:m]) for m in cut]


theta = 1.0
x0 = 2 * np.cos(theta)
y = x0 ** 2 - 2
print('theta = 1, x0 =', x0, ' x0^2-2 =', y)
W = {
    '(x-x0)^4                         (not exceptional)': [(x0, 4)],
    '(x-x0)^4 (4-x^2)^2               (not exceptional)': [(x0, 4), (2, 2), (-2, 2)],
    '(x-x0)^4 (x^2-y^2)^2             (not exceptional)': [(x0, 4), (y, 2), (-y, 2)],
    '(x-x0)^4 (4-x^2)^2 (x^2-y^2)^2   (exceptional)    ': [(x0, 4), (2, 2), (-2, 2), (y, 2), (-y, 2)],
    '(x-x0)^2 (4-x^2)^2 (x^2-y^2)^2   (double zero)    ': [(x0, 2), (2, 2), (-2, 2), (y, 2), (-y, 2)],
}
print('H_A of the truncations at n = 1000, 4000, 16000, 64000, 256000; s = 1/4')
for name, rm in W.items():
    A = weight(rm)
    A = A / np.max(np.abs(np.polynomial.polynomial.polyval(np.linspace(-2, 2, 400), A)))
    for tau in (0.0, 0.8):
        print(name, f'tau={tau}', ' '.join(f'{v:.7f}' for v in run(A, theta, tau)))

print()
print('energy per site e(h) of the pure wave h cos(theta j), constant amplitude (smooth average over 40000 sites)')


def density(A, theta, h, M=40000):
    n = np.arange(1, M + 1)
    x = lambda j: h * np.cos(theta * j)
    p, q = 1 + x(2.0 * n) / 2, x(2.0 * n + 1)
    d = H_density(A, p, q)
    K = (len(d) - M) // 2
    d = d[K:K + M]
    w = np.sin(np.pi * (n - 0.5) / M) ** 8
    return np.sum(w[60:-60] * d[60:-60]) / np.sum(w[60:-60])


for name, rm in W.items():
    A = weight(rm)
    A = A / np.max(np.abs(np.polynomial.polynomial.polyval(np.linspace(-2, 2, 400), A)))
    es = [density(A, theta, h) for h in (0.4, 0.2, 0.1, 0.05)]
    print(name, 'e/h^4:', ' '.join(f'{e / h ** 4:.6f}' for e, h in zip(es, (0.4, 0.2, 0.1, 0.05))),
          '  e/h^6:', ' '.join(f'{e / h ** 6:.4f}' for e, h in zip(es, (0.4, 0.2, 0.1, 0.05))))
