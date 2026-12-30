# Curated by Paata Ivanisvili
# Finite graphs of C^1 arcs: the root rho of Lemma 1, the measures nu_Q of Theorem 1, the matrix M(E) of Theorem 2(b).
# Independent of the constructor's programs.
#
# rho is computed from an explicit product (own proof of Lemma 1):
#   L_e(z) = int_e dw/(w-z)   (single valued off e, exp(L_e) = (b-z)/(a-z), jump +2 pi i from right to left side)
#   rho(z) = prod_e exp(L_e(z)/2) * prod_p (z-p)^{n(p)},  n(p) = (1_{odd}(p) - in(p) + out(p))/2, an integer.
import numpy as np

GL_x, GL_w = np.polynomial.legendre.leggauss(20)


class Edge:
    """z: [0,1] -> C, dz its derivative, start and end vertex indices, breaks: non-smooth parameters"""

    def __init__(self, z, dz, p, q, breaks=(), straight=False):
        self.z, self.dz, self.p, self.q, self.breaks, self.straight = z, dz, p, q, tuple(breaks), straight


def segment(a, b, p, q):
    return Edge(lambda t: a + (b - a) * np.asarray(t), lambda t: (b - a) * np.ones_like(np.asarray(t), dtype=complex), p, q,
                straight=True)


def s2t(s):
    return s * s * (3 - 2 * s)


def ds2t(s):
    return 6 * s * (1 - s)


def t2s(t):
    # inverse of s2t by bisection
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if s2t(mid) < t:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


class Graph:
    def __init__(self, verts, edges):
        self.v = [complex(c) for c in verts]
        self.e = edges
        n = len(self.v)
        self.deg = [0] * n
        io = [0] * n  # in - out
        for e in edges:
            self.deg[e.p] += 1
            self.deg[e.q] += 1
            io[e.p] -= 1
            io[e.q] += 1
        self.odd = [j for j in range(n) if self.deg[j] % 2]
        self.k = len(self.odd) // 2
        self.n = [((1 if self.deg[j] % 2 else 0) - io[j]) // 2 for j in range(n)]
        for j in range(n):
            assert ((1 if self.deg[j] % 2 else 0) - io[j]) % 2 == 0
        self.grid = []
        g = np.concatenate([np.array([0.0]), np.geomspace(1e-14, 0.5, 700)])
        g = np.concatenate([g, 1 - g[::-1][1:]])
        g = np.unique(np.concatenate([g, np.linspace(0, 1, 2001)]))  # resolves points at distance > 1e-3 from the edge
        for e in edges:
            self.grid.append(e.z(g))

    def L_off(self, i, z):
        """L_e(z) for z not on e (vectorised in z)"""
        e = self.e[i]
        z = np.atleast_1d(np.asarray(z, dtype=complex))
        a, b = self.v[e.p], self.v[e.q]
        if e.straight:
            return np.log((b - z) / (a - z))
        w = self.grid[i][None, :] - z[:, None]
        ang = np.angle(w[:, 1:] / w[:, :-1]).sum(axis=1)
        return np.log(np.abs((b - z) / (a - z))) + 1j * ang

    def L_plus(self, i, t0):
        """left boundary value of L_e at the parameters t0 of the same edge"""
        e = self.e[i]
        t0 = np.atleast_1d(np.asarray(t0, dtype=float))
        x = e.z(t0)
        tau = e.dz(t0)
        tau = tau / np.abs(tau)
        a, b = self.v[e.p], self.v[e.q]
        ang = np.angle(-tau / (a - x)) + np.pi + np.angle((b - x) / tau)
        return np.log(np.abs((b - x) / (a - x))) + 1j * ang

    def rho_off(self, z):
        z = np.atleast_1d(np.asarray(z, dtype=complex))
        s = np.zeros_like(z)
        for i in range(len(self.e)):
            s = s + 0.5 * self.L_off(i, z)
        r = np.exp(s)
        for j, c in enumerate(self.v):
            r = r * (z - c) ** self.n[j]
        return r

    def rho_plus(self, i, t0):
        x = self.e[i].z(np.atleast_1d(np.asarray(t0, dtype=float)))
        s = 0.5 * self.L_plus(i, t0)
        for l in range(len(self.e)):
            if l != i:
                s = s + 0.5 * self.L_off(l, x)
        r = np.exp(s)
        for j, c in enumerate(self.v):
            r = r * (x - c) ** self.n[j]
        return r

    def nodes(self, i, extra=(), m=12):
        """quadrature nodes and weights in t on the edge i (substitution t = s^2(3-2s), composite Gauss)"""
        br = [0.0, 1.0] + [t2s(t) for t in list(self.e[i].breaks) + list(extra)]
        br = sorted(set(br))
        S, W = [], []
        for u, v in zip(br[:-1], br[1:]):
            h = (v - u) / m
            for l in range(m):
                A = u + l * h
                S.append(A + h * (GL_x + 1) / 2)
                W.append(h * GL_w / 2)
        S, W = np.concatenate(S), np.concatenate(W)
        return s2t(S), W * ds2t(S)

    def dens(self, i, t, Q):
        """density of nu_Q with respect to dw (Q: numpy poly coefficients, highest first)"""
        x = self.e[i].z(t)
        return 1j / np.pi * np.polyval(Q, x) / self.rho_plus(i, t)

    def pv(self, i, t0, Q):
        """principal value C(nu_Q) at the parameter t0 of the edge i"""
        x = complex(self.e[i].z(np.array([t0]))[0])
        g0 = complex(self.dens(i, np.array([t0]), Q)[0])
        tot = 0j
        for l in range(len(self.e)):
            t, w = self.nodes(l, extra=(t0,) if l == i else ())
            zz, dz = self.e[l].z(t), self.e[l].dz(t)
            g = self.dens(l, t, Q)
            if l == i:
                tot += np.sum((g - g0) * dz * w / (x - zz))
            else:
                tot += np.sum(g * dz * w / (x - zz))
        tot += -g0 * complex(self.L_plus(i, np.array([t0]))[0] - 1j * np.pi)
        return tot, g0

    def cauchy(self, z, Q):
        tot = 0j
        for l in range(len(self.e)):
            t, w = self.nodes(l, m=40)
            tot += np.sum(self.dens(l, t, Q) * self.e[l].dz(t) * w / (z - self.e[l].z(t)))
        return tot

    def M(self, m=12):
        """the matrix of Theorem 2(b), order (x_0..x_{k-1}, y_0..y_{k-1})"""
        k = self.k
        out = np.zeros((2 * k, 2 * k))
        for i in range(len(self.e)):
            t, w = self.nodes(i, m=m)
            x, dz = self.e[i].z(t), self.e[i].dz(t)
            tau = dz / np.abs(dz)
            r = self.rho_plus(i, t)
            h = np.array([1j / np.pi * x ** j * tau / r for j in range(k)])
            ph = np.vstack([h.imag, h.real])
            out += (ph * (np.abs(r) * np.abs(dz) * w)) @ ph.T
        return out

    def kernel(self, tol=1e-10):
        M = self.M()
        w, V = np.linalg.eigh(M)
        k = self.k
        ker = [V[:k, j] + 1j * V[k:, j] for j in range(2 * k) if w[j] < tol * w[-1]]
        return w, ker  # ker: coefficient vectors (Q_0,...,Q_{k-1})

    def sdens(self, i, t, Qlow):
        """density with respect to arc length, Qlow = (Q_0,...,Q_{k-1})"""
        dz = self.e[i].dz(t)
        return self.dens(i, t, np.array(Qlow)[::-1]) * dz / np.abs(dz)

    def masses(self, Qlow):
        res = []
        for i in range(len(self.e)):
            t, w = self.nodes(i, m=20)
            res.append(np.sum(self.sdens(i, t, Qlow) * np.abs(self.e[i].dz(t)) * w))
        return np.array(res)
