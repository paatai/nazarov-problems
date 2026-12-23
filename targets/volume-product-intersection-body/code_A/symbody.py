# Curated by Paata Ivanisvili
"""Origin-symmetric convex bodies in R^3 with a finite symmetry group (icosahedral, cubic, dihedral D_mh).
The support function is h = 1 + sum c_i B_i with an orthonormal basis B_i of invariant even spherical harmonics.
Spectral quadrature on a fundamental triangle.  Equation (E_p): h^p = const * M_p[rho^{3+p}],
M_p = multiplier mu_k(p) = prod_{j<k/2} (p-2j)/(3+p+2j) on harmonics of degree k (p = -1: section areas)."""
import numpy as np


def closure(gens):
    G = [np.eye(3)]
    todo = [np.eye(3)]
    while todo:
        new = []
        for a in todo:
            for g in gens:
                b = g @ a
                if not any(np.abs(b - c).max() < 1e-9 for c in G):
                    G.append(b)
                    new.append(b)
        todo = new
    return np.array(G)


def rot(axis, ang):
    a = np.array(axis, float)
    a /= np.linalg.norm(a)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K


def group(name):
    if name == 'I':
        f = (1 + 5**.5) / 2
        G = closure([rot((0, 1, f), 2*np.pi/5), rot((1, 1, 1), 2*np.pi/3)])
        T = np.array([(0, 1, f), (f, 0, 1 + 2*f), (0, 0, 1)], float)
    elif name == 'O':
        G = closure([rot((0, 0, 1), np.pi/2), rot((1, 1, 1), 2*np.pi/3)])
        T = np.array([(0, 0, 1), (0, 1, 1), (1, 1, 1)], float)
    elif name[0] == 'D':
        m = int(name[1:])
        G = closure([rot((0, 0, 1), 2*np.pi/m), rot((1, 0, 0), np.pi)])
        if m % 2:
            G = np.concatenate([G, [g @ np.diag([1, 1, -1.]) for g in G]])
        T = np.array([(0, 0, 1), (1, 0, 0), (np.cos(np.pi/m), np.sin(np.pi/m), 0)], float)
    return G, T / np.linalg.norm(T, axis=1)[:, None]


def triangle_rule(T, N):
    x, w = np.polynomial.legendre.leggauss(N)
    x = (x + 1)/2
    w = w/2
    s, t = np.meshgrid(x, x, indexing='ij')
    W = np.outer(w, w)*s
    b1 = s*(1 - t)
    b2 = s*t
    b0 = 1 - s
    X = b0[..., None]*T[0] + b1[..., None]*T[1] + b2[..., None]*T[2]
    r = np.linalg.norm(X, axis=-1)
    W = W*abs(np.linalg.det(T))/r**3
    return (X/r[..., None]).reshape(-1, 3), W.ravel()


class Sym:
    def __init__(self, name, L, N=28, J=None, seed=1, fold_equator=False):
        self.name = name
        G, T = group(name)
        self.u, w = triangle_rule(T, N)
        self.w = w/w.sum()
        self.area = w.sum()
        rng = np.random.default_rng(seed)
        J = J or 6
        P = rng.normal(size=(J, 3))
        P /= np.linalg.norm(P, axis=1)[:, None]
        self.Q = np.einsum('gab,jb->jga', G, P)          # orbits
        self.J, self.ng = J, len(G)
        self.L = L
        u = self.u
        a = np.where(np.abs(u[:, :1]) < .7, [[1., 0, 0]], [[0, 1., 0]])
        e1 = np.cross(u, a)
        e1 /= np.linalg.norm(e1, axis=1)[:, None]
        self.e1, self.e2 = e1, np.cross(u, e1)
        # orthonormal invariant basis, degree by degree
        V = self._orb(u, 0)                               # dict k -> (J, npts)
        self.deg, self.coef = [], []
        for k in range(2, L + 1, 2):
            M = V[k]*np.sqrt(self.w)
            U, s, Vt = np.linalg.svd(M, full_matrices=False)
            r = int((s > 1e-7*max(s[0], 1e-3*self.ng)).sum()) if s[0] > 1e-8*self.ng else 0
            for i in range(r):
                self.deg.append(k)
                self.coef.append(U[:, i]/s[i])
        self.deg = np.array(self.deg)
        self.coef = np.array(self.coef)                   # (nb, J)
        self.nb = len(self.deg)
        D = self._orb(u, 2)
        self.B, self.G1, self.G2, self.H11, self.H12, self.H22 = [
            np.array([self.coef[i] @ D[self.deg[i]][q] for i in range(self.nb)]) for q in range(6)]

    def _orb(self, x, deriv):
        q = self.Q.reshape(-1, 3)
        t = q @ x.T
        npts = x.shape[0]
        S = lambda A: A.reshape(self.J, self.ng, npts).mean(1)
        out = {}
        p0, p1 = np.ones_like(t), t.copy()
        if deriv:
            q1, q2 = q @ self.e1.T, q @ self.e2.T
            d0, d1 = np.zeros_like(t), np.ones_like(t)
            s0, s1 = np.zeros_like(t), np.zeros_like(t)
        for k in range(1, self.L + 1):
            if k % 2 == 0:
                if deriv:
                    out[k] = (S(p1), S(d1*q1), S(d1*q2), S(s1*q1*q1 - t*d1), S(s1*q1*q2), S(s1*q2*q2 - t*d1))
                else:
                    out[k] = S(p1)
            if k == self.L:
                break
            p2 = ((2*k + 1)*t*p1 - k*p0)/(k + 1)
            if deriv:
                d2 = d0 + (2*k + 1)*p1
                s2 = s0 + (2*k + 1)*d1
                d0, d1, s0, s1 = d1, d2, s1, s2
            p0, p1 = p1, p2
        return out

    def basis_at(self, x):
        V = self._orb(x, 0)
        return np.array([self.coef[i] @ V[self.deg[i]] for i in range(self.nb)])

    def mult(self, p):
        mu = []
        for k in self.deg:
            v = 1.
            for j in range(k//2):
                v *= (p - 2*j)/(3 + p + 2*j)
            mu.append(v)
        return np.array(mu)

    def geom(self, c):
        h = 1 + c @ self.B
        g1, g2 = c @ self.G1, c @ self.G2
        a, b, d = c @ self.H11 + h, c @ self.H12, c @ self.H22 + h
        f = a*d - b*b
        lam = (a + d)/2 - np.sqrt(((a - d)/2)**2 + b*b)
        x = h[:, None]*self.u + g1[:, None]*self.e1 + g2[:, None]*self.e2
        return h, x, f, lam

    def section(self, c, p=-1., geo=None):
        """coefficients (a0, a_i mu_i) of M_p rho^{3+p}"""
        h, x, f, lam = geo or self.geom(c)
        r = np.linalg.norm(x, axis=1)
        Bw = self.basis_at(x/r[:, None])
        m = self.w*r**p*h*f
        return m.sum(), self.mult(p)*(Bw @ m), lam.min()

    def residual(self, c, p=-1.):
        a0, a, lam = self.section(c, p)
        S = a0 + a @ self.B
        h = 1 + c @ self.B
        if S.min() <= 0 or h.min() <= 0:
            return None, lam
        E = np.log(h) - np.log(S)/p
        E = E - self.w @ E
        return self.B @ (self.w*E), lam

    def jac(self, c, p=-1., eps=1e-6):
        n = self.nb
        Jm = np.zeros((n, n))
        for i in range(n):
            d = np.zeros(n)
            d[i] = eps
            Jm[:, i] = (self.residual(c + d, p)[0] - self.residual(c - d, p)[0])/(2*eps)
        return Jm

    def Q_product(self, c):
        """|IK| |(IK)°| / (|K| |K°|)"""
        geo = self.geom(c)
        h, x, f, lam = geo
        a0, a, _ = self.section(c, -1., geo)
        A = a0 + a @ self.B                               # section area / const
        volK = self.w @ (h*f)
        volKo = self.w @ h**-3.
        volI = self.w @ A**3
        # support function of (IK)° is 1/A: values and derivatives
        A1, A2 = a @ self.G1, a @ self.G2
        a11, a12, a22 = a @ self.H11, a @ self.H12, a @ self.H22
        H = 1/A
        h11 = -a11/A**2 + 2*A1*A1/A**3 + H
        h12 = -a12/A**2 + 2*A1*A2/A**3
        h22 = -a22/A**2 + 2*A2*A2/A**3 + H
        volIo = self.w @ (H*(h11*h22 - h12**2))
        return volI*volIo/(volK*volKo), lam.min()


if __name__ == '__main__':
    for name in ('I', 'O', 'D3', 'D2'):
        s = Sym(name, 24, N=24)
        print(name, 'group order', s.ng, 'area ratio', 4*np.pi/s.area, 'degrees', list(s.deg))
        gram = (s.B*s.w) @ s.B.T
        print('  orthonormality error', np.abs(gram - np.eye(s.nb)).max())
        c = np.zeros(s.nb)
        c[0] = .01
        print('  residual ball', np.abs(s.residual(0*c)[0]).max(), ' Q(1+0.01 B_0) - 1 =', s.Q_product(c)[0] - 1)
        k = s.deg[0]
        lk = s.mult(-1.)[0]*2
        print('  predicted second order', 1.5*(k*(k + 1) - 6)*(1 - lk**2)*1e-4)
