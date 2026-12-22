# Independent check of the numerical example in Section 12 of constructor_A.md with the solver of pairs_B.py.
# K_1 = { sqrt(rho^2+a^2) + sqrt(z^2/9+a^2) <= S },  S = a + sqrt(1+a^2). With al = rho^2, be = z^2/9 the gauge function is
#   Gamma^2 = [ S(al+be) + sqrt( S^2 (al+be)^2 - (S^2-4a^2)(al-be)^2 ) ] / ( S (S^2-4a^2) ).
import sys
import numpy as np
import pairs_B as pb

LT = 3.0


def G2(al, be, a):
    S = a + np.sqrt(1 + a * a)
    D = S * S - 4 * a * a
    q = np.sqrt(S * S * (al + be) ** 2 - D * (al - be) ** 2)
    return (S * (al + be) + q) / (S * D), q, S, D


class TextProblem(pb.Problem):
    def gamma(self, a):
        z, dz = self.y3 / pb.ETA, self.dy3 / pb.ETA
        al, be, dal, dbe = self.rho ** 2, (z / LT) ** 2, 2 * self.rho * self.dr, 2 * z * dz / LT ** 2
        g2, q, S, D = G2(al, be, a)
        G = np.sqrt(g2)
        dq = (S * S * (al + be) * (dal + dbe) - D * (al - be) * (dal - dbe)) / q
        return G, (S * (dal + dbe) + dq) / (S * D) / (2 * G)


def gauge(x, L, e, a, idx, c):
    _, g = pb_gauge(x, 1.0, 1.0, 1.0, idx, c)
    return np.sqrt(G2(x[0] ** 2 + x[1] ** 2, (x[2] / LT) ** 2, a)[0]), g


pb_gauge = pb.gauge
pb.Problem, pb.gauge = TextProblem, gauge

if __name__ == '__main__':
    # consistency of the closed form: the point theta/Gamma satisfies the defining equation
    th = np.random.default_rng(0).standard_normal((3, 5))
    a = 0.155
    X = th / np.sqrt(G2(th[0] ** 2 + th[1] ** 2, (th[2] / LT) ** 2, a)[0])
    print('defining equation, residuals:', np.sqrt(X[0] ** 2 + X[1] ** 2 + a * a) + np.sqrt(X[2] ** 2 / 9 + a * a) - a - np.sqrt(1 + a * a))
    for lmax in (60, 80, 100, 120):
        a0 = pb.critical(3., 0., 0.12, 0.2, lmax)
        print('lmax = %d: critical a = %.10f   (text: 0.15542059)' % (lmax, a0), flush=True)
    if len(sys.argv) > 1:
        eps = float(sys.argv[1])
        P, c, a = pb.newton('b', 3., 0., a0, eps, 90, list(range(0, 29, 4)))
        print('type b, eps = %g: a = %.8f' % (eps, a))
        for j in P.modes:
            cj = np.array([q if i == j else 0 for (i, l), q in zip(P.idx, c)])
            t = np.linspace(0, np.pi / 2, 2001)[1:-1]
            G, g = gauge(np.array([np.sin(t), 0 * t, np.cos(t)]), 0, 0, a, P.idx, cj)
            print('    mode %2d: max of |h_j| = %.1e' % (j, np.max(np.abs(g / G))))
        pb.test('b', 3., 0., a, P.idx, c)
