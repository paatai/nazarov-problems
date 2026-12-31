# Curated by Paata Ivanisvili
"""Martin function / comb map of a finite union of intervals, two independent solvers."""
import numpy as np
from scipy.optimize import brentq, fsolve

NC = 200
_phi = (np.arange(NC) + 0.5) * np.pi / NC
_cosn = np.cos(_phi)
_gx, _gw = np.polynomial.legendre.leggauss(80)


class Comb:
    """ends: array (N,2) sorted. Lemma 4.1(a): theta' = prod(z-xi)/sqrt(R)."""

    def __init__(self, ends):
        self.e = np.array(ends, float).reshape(-1, 2)
        self.a, self.b = self.e[:, 0], self.e[:, 1]
        self.N = len(self.a)
        self.c, self.r = (self.a + self.b) / 2, (self.b - self.a) / 2
        self.L = float(np.sum(self.b - self.a))
        N = self.N
        # monic polynomial Q = prod(x-c_j) + sum d_j prod_{l!=j}(x-c_l), zero weighted integral on each interval
        A = np.zeros((N, N))
        rhs = np.zeros(N)
        for i in range(N):
            x = self.c[i] + self.r[i] * _cosn
            w = self._restw(i, x)
            F = x[:, None] - self.c[None, :]
            for j in range(N):
                A[i, j] = np.mean(w * np.prod(np.delete(F, j, 1), axis=1))
            rhs[i] = -np.mean(w * np.prod(F, axis=1))
        self.d = np.linalg.solve(A, rhs)
        self.xi = np.array([brentq(self.Q, self.a[i], self.b[i], xtol=1e-15, rtol=1e-14) for i in range(N)])
        self.h = np.array([self.u_on(i, self.xi[i]) for i in range(N)])

    def _restw(self, i, x):
        w = np.ones_like(x)
        for j in range(self.N):
            if j != i:
                w = w / np.sqrt(np.abs((x - self.a[j]) * (x - self.b[j])))
        return w

    def Q(self, x):
        F = np.asarray(x)[..., None] - self.c
        s = np.prod(F, axis=-1)
        for j in range(self.N):
            s = s + self.d[j] * np.prod(np.delete(F, j, -1), axis=-1)
        return s

    def u_on(self, i, x):
        """u_E(x) for x in component i, integral of u' from a_i."""
        c, r = self.c[i], self.r[i]
        phi0 = np.arccos(np.clip((c - x) / r, -1, 1))
        ph = 0.5 * phi0 * (_gx + 1)
        y = c - r * np.cos(ph)
        eps = (-1) ** (self.N - 1 - i)
        return float(np.sum(0.5 * phi0 * _gw * (-eps) * self.Q(y) * self._restw(i, y)))

    def u(self, x):
        for i in range(self.N):
            if self.a[i] <= x <= self.b[i]:
                return self.u_on(i, x)
        return 0.0

    def X(self, x):
        """theta'(x) for x outside E (positive)."""
        return float(abs(np.prod(x - self.xi)) / np.sqrt(np.prod(np.abs((x - self.a) * (x - self.b)))))

    def Xint(self, x):
        """1 + (1/pi) int u/(x-s)^2 ds, formula (4.2)."""
        s = 0.0
        for i in range(self.N):
            th = 0.5 * np.pi * (_gx + 1)
            y = self.c[i] - self.r[i] * np.cos(th)
            uu = np.array([self.u_on(i, yy) for yy in y])
            s += np.sum(0.5 * np.pi * _gw * uu * self.r[i] * np.sin(th) / (x - y) ** 2)
        return 1 + s / np.pi

    def p(self):
        """abscissae of the slits: p_1 from (4.1), differences by integration of theta' over the gaps."""
        p = np.zeros(self.N)
        # p_1 = a_1 + int_{-inf}^{a_1}(theta'-1) = a_1 + (1/pi) int u/(s-a_1)
        s = 0.0
        for i in range(self.N):
            th = 0.5 * np.pi * (_gx + 1)
            y = self.c[i] - self.r[i] * np.cos(th)
            uu = np.array([self.u_on(i, yy) for yy in y])
            s += np.sum(0.5 * np.pi * _gw * uu * self.r[i] * np.sin(th) / (y - self.a[0]))
        p[0] = self.a[0] + s / np.pi
        for i in range(self.N - 1):
            c, r = (self.b[i] + self.a[i + 1]) / 2, (self.a[i + 1] - self.b[i]) / 2
            x = c + r * _cosn
            f = np.abs(self.Q(x))
            for j in range(self.N):
                if j != i:
                    f = f / np.sqrt(np.abs(x - self.b[j]))
                if j != i + 1:
                    f = f / np.sqrt(np.abs(x - self.a[j]))
            p[i + 1] = p[i] + np.pi * np.mean(f)
        return p

    def kappa(self):
        k = np.zeros(self.N)
        for i in range(self.N):
            RR = np.prod(np.abs((self.xi[i] - self.a) * (self.xi[i] - self.b)))
            k[i] = np.prod(np.abs(self.xi[i] - np.delete(self.xi, i))) / np.sqrt(RR)
        return k

    def data(self):
        return np.concatenate([self.p(), self.h])


def exit_time_solver(ends, n=40):
    """Independent solver: |d/dx| u = 1 on E, u = sum of sqrt(1-s^2)U_k(s) on each component (collocation).
    |D|[sqrt(1-s^2)U_k](s) = (k+1)U_k(s)/r inside, and outside -(1/pi) int sqrt(1-t^2)U_k(t)/(x-t)^2 dt / r."""
    e = np.array(ends, float).reshape(-1, 2)
    N = len(e)
    c, r = e.mean(1), (e[:, 1] - e[:, 0]) / 2
    th = np.arange(1, n + 1) * np.pi / (n + 1)
    s = np.cos(th)
    A = np.zeros((N * n, N * n))
    for i in range(N):
        x = c[i] + r[i] * s
        for j in range(N):
            for k in range(n):
                if i == j:
                    A[i * n:(i + 1) * n, j * n + k] = (k + 1) * np.sin((k + 1) * th) / np.sin(th) / r[j]
                else:
                    X = (x - c[j]) / r[j]
                    # Cauchy transform: (1/pi) int sqrt(1-t^2)U_k(t)/(X-t)dt = q^{k+1}, q = X - sgn sqrt(X^2-1)
                    sg = np.sign(X)
                    q = X - sg * np.sqrt(X * X - 1)
                    dq = 1 - sg * X / np.sqrt(X * X - 1)
                    # |D|u = -(1/pi) int u/(x-t)^2 = d/dx of Cauchy transform
                    A[i * n:(i + 1) * n, j * n + k] = (k + 1) * q ** k * dq / r[j]
    co = np.linalg.solve(A, np.ones(N * n)).reshape(N, n)

    def u(x):
        for j in range(N):
            if e[j, 0] < x < e[j, 1]:
                t = np.arccos((x - c[j]) / r[j])
                return float(np.sum(co[j] * np.sin(np.arange(1, n + 1) * t)))
        return 0.0
    return u


def from_slits(p, h, guess):
    p, h = np.array(p, float), np.array(h, float)
    N = len(p)
    tgt = np.concatenate([p, h])

    def pack(E):
        E = np.array(E).reshape(-1)
        return np.concatenate([[E[0]], np.log(np.diff(E))])

    def unpack(v):
        return (v[0] + np.concatenate([[0], np.cumsum(np.exp(v[1:]))])).reshape(-1, 2)

    def F(v):
        return Comb(unpack(v)).data() - tgt
    v, info, ier, msg = fsolve(F, pack(guess), xtol=1e-12, full_output=True)
    if ier != 1 and np.max(np.abs(F(v))) > 1e-8:
        raise RuntimeError(msg)
    return unpack(v)


def rand_E(rng, N, gapmin=0.02, small=False):
    l = rng.exponential(size=N) + 0.02
    if small:
        l = 10 ** rng.uniform(-2.5, 0, size=N)
    l = l / l.sum()
    g = 10 ** rng.uniform(np.log10(gapmin), 0.3, size=N - 1) if N > 1 else np.zeros(0)
    x, out = 0.0, []
    for i in range(N):
        out.append([x, x + l[i]])
        x += l[i] + (g[i] if i < N - 1 else 0)
    return np.array(out)


def afun(D):
    return 2 * np.sqrt(D * (1 + D)) / (1 + 2 * D)     # stable for small D


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    m1 = m2 = m3 = 0
    for _ in range(40):
        N = rng.integers(1, 6)
        E = rand_E(rng, N)
        C = Comb(E)
        ue = exit_time_solver(E)
        for i in range(N):
            for q in (0.13, 0.4, 0.77):
                x = E[i, 0] + q * (E[i, 1] - E[i, 0])
                m1 = max(m1, abs(C.u(x) - ue(x)))
        x = E[-1, 1] + 0.3
        m2 = max(m2, abs(C.X(x) - C.Xint(x)))
        if N > 1:
            x = 0.5 * (E[0, 1] + E[1, 0])
            m3 = max(m3, abs(C.X(x) - C.Xint(x)))
    print("L4.1(a) versus exit-time solver max diff", m1)
    print("X by product versus integral (right of E, in a gap)", m2, m3)
