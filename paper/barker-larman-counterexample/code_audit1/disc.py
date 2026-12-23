# Curated by Paata Ivanisvili
# Audit 1: high-precision objects of Sections 3 and 4 for general (N,p).
from mpmath import mp, mpf, tan, atan, sin, cos, exp, log, sqrt, pi, asinh


class Disc:
    def __init__(self, N, p, delta, K=70):
        self.N, self.p = N, p
        self.beta = pi * p / N
        self.tb = tan(self.beta)
        self.c2 = 2 * cos(self.beta) ** 2
        self.per = 2 * pi / N
        self.delta = mpf(delta)
        self.kap = 2 * asinh(self.delta)
        self.lam = exp(-self.kap)
        self.K = K
        self._koenigs()

    # --- the functions (3.1)-(3.3)
    def G(self, s, t):
        if s > 0:
            return self.c2 * (tan(t / 2 + self.beta) - self.tb)
        return -self.G(1, -t)

    def g(self, s, q):
        if s > 0:
            return 2 * (atan(self.tb + q / self.c2) - self.beta)
        return -self.g(1, -q)

    def phi0(self, y):
        return 4 * self.delta ** 2 / self.N * sin(self.N * y)

    # --- power series of calY_+ from the recursion (4.3), order by order
    def _koenigs(self):
        N, lam, K = self.N, self.lam, self.K
        d2 = self.delta ** 2
        c = [mpf(0), mpf(1)]
        mu = lambda k: 1 - lam ** k
        T1, P1, T0, P0 = [self.tb], [1 + self.tb ** 2], [self.tb], [1 + self.tb ** 2]
        S, C = [mpf(0)], [mpf(1)]
        D1, D0, Y = [mpf(0)], [mpf(0)], [mpf(0)]
        for k in range(1, K + 1):
            # contributions without c_k
            t1 = sum(P1[k - j] * j * D1[j] for j in range(1, k)) / (2 * k)
            t0 = sum(P0[k - j] * j * D0[j] for j in range(1, k)) / (2 * k)
            s = sum(C[k - j] * j * N * Y[j] for j in range(1, k)) / k
            if k > 1:
                dk = (1 - lam ** (k - 1)) * (1 - lam ** (k + 1))
                c.append((-self.c2 * (t1 - t0) + 4 * d2 / N * s) / dk)
            ck = c[k]
            D1.append(-lam ** k * mu(k) * ck)
            D0.append(-mu(k) * ck)
            Y.append(lam ** k * ck)
            T1.append(t1 + P1[0] * D1[k] / 2)
            T0.append(t0 + P0[0] * D0[k] / 2)
            S.append(s + N * Y[k])
            P1.append(sum(T1[j] * T1[k - j] for j in range(k + 1)))
            P0.append(sum(T0[j] * T0[k - j] for j in range(k + 1)))
            C.append(-sum(S[k - j] * j * N * Y[j] for j in range(1, k + 1)) / k)
        self.cp = c

    def cY(self, s, z):
        z = mpf(z) if not hasattr(z, 'imag') else z
        if s < 0:
            return -self.cY(1, -z)
        r = 0
        for a in reversed(self.cp):
            r = r * z + a
        return r

    def dcY(self, s, z):
        if s < 0:
            return self.dcY(1, -z)
        r = 0
        for k in range(len(self.cp) - 1, 0, -1):
            r = r * z + k * self.cp[k]
        return r

    def cYinv(self, s, y):
        z = y
        for _ in range(60):
            dz = (self.cY(s, z) - y) / self.dcY(s, z)
            z -= dz
            if abs(dz) < mpf(10) ** (-mp.dps + 6) * abs(z):
                break
        return z

    # --- time coordinate (4.5)-(4.8)
    def Y(self, s, x):
        return self.cY(s, exp(-self.kap * x))

    def dY(self, s, x):
        z = exp(-self.kap * x)
        return -self.kap * z * self.dcY(s, z)

    def pos(self, s, y):
        return -log(self.cYinv(s, y)) / self.kap

    def W(self, s, x):
        return self.G(s, self.Y(s, x) - self.Y(s, x - 1))

    def psi(self, s, x):
        """Y_s(x) = Y_{-s}(psi(x))"""
        return self.pos(-s, self.Y(s, x))

    def alpha(self, s, x):
        return self.psi(s, x + 1) - self.psi(s, x) - 1
