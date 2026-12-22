# Convexity of the computed pairs of pairs_B.py (L = 6, e = 0.08, eps = 0.003): smallest eigenvalue of D^2 Gamma on the tangent plane, over a grid of the sphere.
# For unit theta, eta with theta _|_ eta:  D^2 Gamma(theta)[eta,eta] = d^2/dt^2 Gamma(theta cos t + eta sin t) + Gamma(theta)   (t = 0).
# Then a test of the equality of the perimeters with 300 random planes.
import numpy as np
import pairs_B as pb

L, e, a0, eps, lmax = 6., 0.08, 0.103605549428, 0.003, 90


def min_hessian(f):
    th = np.concatenate([np.linspace(1e-3, 0.3, 120), np.linspace(0.3, np.pi / 2, 120)])
    ch = np.linspace(0, np.pi / 4, 41)
    T, C = [q.ravel() for q in np.meshgrid(th, ch, indexing='ij')]
    x = np.array([np.sin(T) * np.cos(C), np.sin(T) * np.sin(C), np.cos(T)])
    u = np.array([np.cos(T) * np.cos(C), np.cos(T) * np.sin(C), -np.sin(T)])
    v = np.array([-np.sin(C), np.cos(C), 0 * C])
    h = 2e-3

    def q(n):
        g = lambda t: f(x * np.cos(t) + n * np.sin(t))
        return (-g(2 * h) + 16 * g(h) - 30 * g(0) + 16 * g(-h) - g(-2 * h)) / (12 * h * h) + g(0)
    A, B, D = q(u), q(v), q((u + v) / np.sqrt(2))
    M = D - (A + B) / 2
    lam = (A + B) / 2 - np.sqrt(((A - B) / 2) ** 2 + M ** 2)
    i = np.argmin(lam)
    return lam[i], T[i], C[i]


for kind, modes in (('a', [4, 12, 20, 28]), ('b', list(range(0, 33, 4)))):
    P, c, a = pb.newton(kind, L, e, a0, eps, lmax, modes, verbose=False)
    G = lambda s: (lambda x: (lambda q: q[0] + s * q[1])(pb.gauge(x, L, e, a, P.idx, c)))
    print('type %s, a = %.12f: smallest eigenvalue of the tangential Hessian (value, polar angle, chi):' % (kind, a))
    for name, s in (('Gamma_a', 0), ('Gamma_a + g', 1)) + ((('Gamma_a - g', -1),) if kind == 'a' else ()):
        print('    %-12s %.5f  at %.3f %.3f' % ((name,) + min_hessian(G(s))), flush=True)
    pb.test(kind, L, e, a, P.idx, c, ntest=300, n=2048, seed=5)
