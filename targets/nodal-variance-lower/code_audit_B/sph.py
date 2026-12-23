# Curated by Paata Ivanisvili
"""Random spherical harmonics of one degree n with exact first and second derivatives.

f = Re sum_m z_m Y_m, Y_m = (-1)^m S_n^m(theta) e^{i m phi} (m >= 0), Y_{-m} = (-1)^m conj Y_m,
S_n^m the Schmidt semi-normalised Legendre functions, so that sum_m Y_m(x) conj Y_m(y) = P_n(x.y).
Derivatives are obtained from the rotation generators acting on the coefficient vector.
All lengths are in the scaled metric (sphere of radius nu = sqrt(n(n+1)), Laplace f = -f).
"""
import numpy as np
from scipy.spatial import cKDTree


class Sph:
    def __init__(self, n):
        self.n = n
        self.nu = np.sqrt(n * (n + 1.0))
        self.m = np.arange(-n, n + 1)
        m = self.m
        self.cp = np.sqrt(np.maximum(n * (n + 1.0) - m * (m + 1.0), 0))
        self.cm = np.sqrt(np.maximum(n * (n + 1.0) - m * (m - 1.0), 0))
        s = [1.0]
        for k in range(1, n + 1):
            s.append(s[-1] * np.sqrt((2 * k - 1.0) / (2.0 * k)))
        self.smm = np.array(s)

    def random(self, rng):
        n = self.n
        z = np.zeros(2 * n + 1, complex)
        z[n] = rng.standard_normal()
        a = (rng.standard_normal(n) + 1j * rng.standard_normal(n)) / np.sqrt(2)
        for k in range(1, n + 1):
            z[n + k] = a[k - 1]
            z[n - k] = (-1) ** k * np.conj(a[k - 1])
        return z

    def L(self, z):
        """coefficient vectors of i L_x f, i L_y f, i L_z f, i.e. of (x cross grad) f"""
        up = np.zeros_like(z)
        up[1:] = (z * self.cp)[:-1]
        dn = np.zeros_like(z)
        dn[:-1] = (z * self.cm)[1:]
        lx = (up + dn) / 2
        ly = (up - dn) / 2j
        lz = self.m * z
        return [1j * lx, 1j * ly, 1j * lz]

    def basis(self, x):
        """x: (K,3) unit vectors -> (2n+1, K) complex array of Y_m(x)"""
        n = self.n
        x = np.asarray(x, float)
        ct = x[:, 2]
        st = np.sqrt(np.maximum(1 - ct * ct, 0))
        rho = np.hypot(x[:, 0], x[:, 1])
        e = np.where(rho > 0, (x[:, 0] + 1j * x[:, 1]) / np.where(rho > 0, rho, 1), 1)
        K = len(ct)
        prev = np.zeros((n + 1, K))
        cur = np.zeros((n + 1, K))
        cur[0] = 1.0
        pw = np.ones(K)
        mm = np.arange(n + 1)
        for l in range(1, n + 1):
            k = mm[:l]
            den = np.sqrt(l * l - k * k * 1.0)[:, None]
            c1 = (2 * l - 1.0)
            c2 = np.sqrt(np.maximum((l - 1.0) ** 2 - k * k, 0))[:, None]
            new = np.zeros((n + 1, K))
            new[:l] = (c1 * ct * cur[:l] - c2 * prev[:l]) / den
            pw = pw * st
            new[l] = self.smm[l] * pw
            prev, cur = cur, new
        E = np.empty((n + 1, K), complex)
        E[0] = 1
        for k in range(1, n + 1):
            E[k] = E[k - 1] * e
        P = cur * E
        Y = np.empty((2 * n + 1, K), complex)
        sg = (-1.0) ** mm[:, None]
        Y[n:] = sg * P
        Y[: n + 1] = np.conj(P)[::-1]
        return Y


class Field:
    def __init__(self, S, z):
        self.S = S
        self.z = z
        g = S.L(z)
        self.G = np.array(g)
        self.H = np.array([S.L(a) for a in g])  # H[i][j] = R_j R_i z
        self.C1 = np.vstack([z[None], self.G])
        self.C2 = np.vstack([z[None], self.G, self.H.reshape(9, -1)])

    def val(self, x, B=None):
        B = self.S.basis(x) if B is None else B
        return (self.z @ B).real

    def grad(self, x, B=None):
        """value, gradient (ambient vector, scaled metric)"""
        B = self.S.basis(x) if B is None else B
        V = (self.C1 @ B).real
        t = V[1:4].T
        g = -np.cross(x, t) / self.S.nu
        return V[0], g

    def full(self, x, B=None):
        """value, gradient components and Hessian in an orthonormal frame, frame"""
        B = self.S.basis(x) if B is None else B
        V = (self.C2 @ B).real
        e1, e2 = frame(x)
        t = V[1:4].T
        g = -np.cross(x, t) / self.S.nu
        g1 = np.sum(g * e1, 1)
        g2 = np.sum(g * e2, 1)
        R = V[4:].reshape(3, 3, -1)  # R[i][j] = R_j R_i f
        nu2 = self.S.nu ** 2
        h11 = np.einsum('ki,kj,ijk->k', e2, e2, R) / nu2
        h22 = np.einsum('ki,kj,ijk->k', e1, e1, R) / nu2
        h12 = -np.einsum('ki,kj,ijk->k', e1, e2, R) / nu2
        return V[0], g1, g2, h11, h12, h22, e1, e2


def frame(x):
    a = np.where(np.abs(x[:, [2]]) < 0.9, np.array([[0, 0, 1.0]]), np.array([[1.0, 0, 0]]))
    e1 = np.cross(a, x)
    e1 /= np.linalg.norm(e1, axis=1)[:, None]
    e2 = np.cross(x, e1)
    return e1, e2


def move(x, v, nu):
    """exponential map: x unit vectors, v tangent vectors in the scaled metric"""
    r = np.linalg.norm(v, axis=1)[:, None] / nu
    d = v / np.where(r > 0, r * nu, 1)
    y = np.cos(r) * x + np.sin(r) * d
    return y / np.linalg.norm(y, axis=1)[:, None]


def fib(K):
    i = np.arange(K) + 0.5
    ph = np.pi * (1 + 5 ** 0.5) * i
    z = 1 - 2 * i / K
    r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(ph), r * np.sin(ph), z], 1)


def newton(F, x, it=30, maxstep=0.35, tol=1e-11):
    nu = F.S.nu
    x = x.copy()
    act = np.arange(len(x))
    done = np.zeros(len(x), bool)
    for _ in range(it):
        if len(act) == 0:
            break
        v, g1, g2, a, b, c, e1, e2 = F.full(x[act])
        det = a * c - b * b
        det = np.where(np.abs(det) < 1e-14, 1e-14, det)
        s1 = -(c * g1 - b * g2) / det
        s2 = -(-b * g1 + a * g2) / det
        r = np.hypot(s1, s2)
        q = np.minimum(1, maxstep / np.maximum(r, 1e-300))
        x[act] = move(x[act], (s1 * q)[:, None] * e1 + (s2 * q)[:, None] * e2, nu)
        fin = r < tol
        done[act[fin]] = True
        act = act[~fin]
    return x, done


def dedupe(x, tol):
    t = cKDTree(x)
    keep = np.ones(len(x), bool)
    for i, nb in enumerate(t.query_ball_point(x, tol)):
        if keep[i]:
            for j in nb:
                if j > i:
                    keep[j] = False
    return x[keep]


def crit(F, spacing=0.6, extra=None):
    nu = F.S.nu
    K = int(4 * np.pi * nu ** 2 / spacing ** 2)
    st = fib(K)
    if extra is not None:
        st = np.vstack([extra, st])
    out = []
    for i in range(0, len(st), 4000):
        y, ok = newton(F, st[i:i + 4000])
        out.append(y[ok])
    y = np.vstack(out)
    y = np.vstack([y, -y])
    y = dedupe(y, 1e-6)
    v, g1, g2, a, b, c, e1, e2 = F.full(y)
    det = a * c - b * b
    typ = np.where(det < 0, 0, np.where(a + c < 0, 1, -1))
    return dict(x=y, v=v, typ=typ, a=a, b=b, c=c, e1=e1, e2=e2, g=np.hypot(g1, g2))


if __name__ == "__main__":
    from numpy.polynomial import legendre
    rng = np.random.default_rng(1)
    for n in (5, 24, 60):
        S = Sph(n)
        x = rng.standard_normal((6, 3)); x /= np.linalg.norm(x, axis=1)[:, None]
        B = S.basis(x)
        G = (B.T @ np.conj(B))
        P = legendre.legval(x @ x.T, [0] * n + [1])
        F = Field(S, S.random(rng))
        v, g1, g2, a, b, c, e1, e2 = F.full(x)
        h = 1e-4
        num1 = (F.val(move(x, h * e1, S.nu)) - F.val(move(x, -h * e1, S.nu))) / (2 * h)
        num11 = (F.val(move(x, h * e1, S.nu)) + F.val(move(x, -h * e1, S.nu)) - 2 * v) / h ** 2
        d = (e1 + e2) / np.sqrt(2)
        numd = (F.val(move(x, h * d, S.nu)) + F.val(move(x, -h * d, S.nu)) - 2 * v) / h ** 2
        print(n, "kernel", abs(G - P).max(), "imag", abs((F.z @ B).imag).max(), "Laplace", abs(a + c + v).max(),
              "d1", abs(num1 - g1).max(), "d11", abs(num11 - a).max(), "ddiag", abs(numd - (a + c + 2 * b) / 2).max(),
              "antipodal", abs(F.val(-x) - (-1) ** n * v).max())
