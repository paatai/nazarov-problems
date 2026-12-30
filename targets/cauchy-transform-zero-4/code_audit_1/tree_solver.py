# Curated by Paata Ivanisvili
# Theorem 4: from a marked plane tree T to F^2 = m^2 prod (z-z_x)^{r_x}; solve the period equations, trace the edges, check the pattern.
#
# T: cyc[x] = counterclockwise list of the edges at the vertex x; edges[e] = (type, x, y, length), type 'h' or 'v'; for 'v' x is the lower end.
# Corner angles in units of pi/2: (h,up) 1, (h,h) 2, (up,down) 2, (h,down) 3, (down,down) 4; r_x + 2 = (sum of the corners)/2.
import numpy as np
from scipy.special import roots_jacobi


class Tree:
    def __init__(self, cyc, edges):
        self.cyc, self.edges = cyc, edges
        self.V, self.M = len(cyc), len(edges)
        assert self.M == self.V - 1
        self.corner, self.r = [], []
        for x in range(self.V):
            ty = [self.kind(e, x) for e in cyc[x]]
            c = []
            for i in range(len(ty)):
                a, b = ty[i], ty[(i + 1) % len(ty)]
                s = {a, b}
                if a == b == 'up':
                    raise ValueError('T1')
                if a == b == 'down' and len(ty) == 1:
                    raise ValueError('T2')
                c.append({frozenset('h'): 2, frozenset(['h', 'up']): 1, frozenset(['h', 'down']): 3,
                          frozenset(['up', 'down']): 2, frozenset(['down']): 4}[frozenset(s)])
            if len(ty) == 2 and (ty == ['h', 'h'] or set(ty) == {'up', 'down'}):
                raise ValueError('T3')
            self.corner.append(c)
            assert sum(c) % 2 == 0
            self.r.append(sum(c) // 2 - 2)
        assert sum(self.r) == -2, 'sum of the orders'
        self.m = sum(l for (t, x, y, l) in edges if t == 'h') / np.pi
        self.rr = np.array(self.r)

    def kind(self, e, x):
        t, a, b, l = self.edges[e]
        return 'h' if t == 'h' else ('up' if a == x else 'down')

    # ---- integrals along straight segments -------------------------------------------------------------
    def integral2(self, z, x, y):
        """(int_{z_x}^{z_y} F dz)^2 along the segment; graded composite Gauss rule, so that vertices close to the ends are resolved"""
        a, b = z[x], z[y]
        d = b - a
        mid = (a + b) / 2
        oth = [v for v in range(self.V) if v not in (x, y) and self.r[v] != 0]
        c0 = 1.0 + 0j
        for v in oth:
            c0 = c0 * (mid - z[v]) ** self.r[v]

        def smooth(p):
            lg = np.zeros_like(p)
            for v in oth:
                lg = lg + self.r[v] / 2 * np.log((p - z[v]) / (mid - z[v]))
            return np.exp(lg)

        I = 0j
        # F/sqrt(const) = sig^{ra/2} (1-sig)^{rb/2} smooth(p), p = a + d sig, 0 < sig < 1
        for (al, be, e0, sgn) in ((self.r[x] / 2, self.r[y] / 2, a, 1), (self.r[y] / 2, self.r[x] / 2, b, -1)):
            near = min([abs(e0 - z[v]) for v in oth] + [abs(d)]) / abs(d)
            br = [min(0.5, 0.4 * near)]
            while br[-1] < 0.5:
                br.append(min(0.5, 2.5 * br[-1]))
            s, w = JAC(0.0, al, 24)
            h = br[0] / 2
            q = h * (1 + s)
            I += h ** (al + 1) * np.sum(w * (1 - q) ** be * smooth(e0 + sgn * d * q))
            g, wg = JAC(0.0, 0.0, 24)
            for u, v_ in zip(br[:-1], br[1:]):
                h = (v_ - u) / 2
                q = (u + v_) / 2 + h * g
                I += h * np.sum(wg * q ** al * (1 - q) ** be * smooth(e0 + sgn * d * q))
        # F^2 = m^2 (z-a)^{ra} (z-b)^{rb} prod_oth, (z-a) = d sig, (z-b) = -d (1-sig)
        return self.m ** 2 * c0 * d ** (self.r[x] + self.r[y] + 2) * (-1.0) ** self.r[y] * I ** 2

    def residual(self, z):
        out = []
        for (t, x, y, l) in self.edges:
            out.append(self.integral2(z, x, y) / l ** 2 * (-1 if t == 'h' else 1) - 1)
        return np.array(out)

    def solve(self, z0, fix, it=60, tol=1e-12):
        """Gauss-Newton with damping; the vertices in fix are kept"""
        z = np.array(z0, dtype=complex)
        free = [v for v in range(self.V) if v not in fix]
        f = self.residual(z)
        for _ in range(it):
            nf = np.linalg.norm(f)
            if nf < tol:
                break
            J = np.zeros((self.M, len(free)), dtype=complex)
            for j, v in enumerate(free):
                h = 1e-6
                zp = z.copy(); zp[v] += h
                zm = z.copy(); zm[v] -= h
                J[:, j] = (self.residual(zp) - self.residual(zm)) / (2 * h)
            if not np.all(np.isfinite(J)):
                return z, np.inf
            d = np.linalg.lstsq(J, -f, rcond=None)[0]
            lam = 1.0
            while lam > 1e-4:
                zn = z.copy(); zn[free] += lam * d
                fn = self.residual(zn)
                if np.all(np.isfinite(fn)) and np.linalg.norm(fn) < (1 - 0.2 * lam) * nf:
                    break
                lam /= 2
            else:
                return z, nf
            z, f = zn, fn
        return z, np.linalg.norm(f)

    # ---- tracing --------------------------------------------------------------------------------------
    def F2(self, z, p):
        return self.m ** 2 * complex(np.prod((p - z) ** self.rr))

    def half_point(self, z, x, idx, L):
        """point at the distance L (in the metric |F dz|) from z_x on the ray with the index idx (angle idx*pi/(r+2) in zeta;
        even: vertical, odd: horizontal)"""
        r = self.r[x]
        c0 = self.m ** 2 + 0j
        for v in range(self.V):
            if v != x:
                c0 = c0 * (z[x] - z[v]) ** self.r[v]
        # zeta^{r+2} = (int F)^2 = 4 c0/(r+2)^2 (z-x)^{r+2}(1+...);  zeta = |.| e^{i pi idx/(r+2)}
        dmin = min(abs(z[x] - z[v]) for v in range(self.V) if v != x)
        lead = (4 * c0 / (r + 2) ** 2) ** (1.0 / (r + 2))      # one fixed root: fixes the numbering of the rays
        tau = min(L, (0.02 * dmin * abs(lead)) ** ((r + 2) / 2))
        tgt = tau ** (2.0 / (r + 2)) * np.exp(1j * np.pi * idx / (r + 2))
        p = z[x] + tgt / lead

        def zeta(p):
            s, w = JAC(0.0, r / 2)
            h = (p - z[x]) / 2
            q = z[x] + h * (1 + s)
            lg = np.zeros_like(q)
            for v in range(self.V):
                if v != x and self.r[v] != 0:
                    lg = lg + self.r[v] / 2 * np.log((q - z[v]) / (z[x] - z[v]))
            I = np.sum(w * np.exp(lg)) / (2 ** (r / 2 + 1) / (r / 2 + 1))
            return lead * (p - z[x]) * I ** (2.0 / (r + 2))

        for _ in range(8):
            h = 1e-6 * abs(p - z[x])
            d = (zeta(p + h) - zeta(p - h)) / (2 * h)
            p = p - (zeta(p) - tgt) / d
        # from here integrate dz/dt = u/F with a continuous branch
        F = np.sqrt(self.F2(z, p))
        cst = 1j if idx % 2 else 1.0
        if ((p - z[x]) * F / cst).real < 0:
            F = -F
        t = tau
        ref = F

        def rhs(q, ref):
            f = np.sqrt(self.F2(z, q))
            if (f * np.conj(ref)).real < 0:
                f = -f
            return cst / f, f

        sep = np.array([min(abs(z[v] - z[u]) for u in range(self.V) if u != v) for v in range(self.V)])
        sep[x] = 0.0          # the ray starts at z_x
        steps = 0
        while t < L * (1 - 1e-14):
            dist = np.min(np.abs(p - z))
            steps += 1
            if np.any(np.abs(p - z) < 1e-4 * sep) or steps > 6000:   # the ray runs into another vertex, or it is lost
                return np.nan
            h = min(L - t, 0.02 * dist * abs(ref))
            k1, f = rhs(p, ref)
            k2, _ = rhs(p + h / 2 * k1, f)
            k3, _ = rhs(p + h / 2 * k2, f)
            k4, _ = rhs(p + h * k3, f)
            p = p + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            _, ref = rhs(p, f)
            t += h
            if abs(p) > 1e3:
                return np.nan
        return p

    def check(self, z, tol=1e-6):
        """is the pattern of T realised?  returns (ok, message)"""
        idx = {}
        size = max(abs(z[a] - z[b]) for a in range(self.V) for b in range(self.V))
        for e, (t, x, y, l) in enumerate(self.edges):
            par = 1 if t == 'h' else 0
            A = {j: self.half_point(z, x, j, l / 2) for j in range(par, 2 * (self.r[x] + 2), 2)}
            B = {j: self.half_point(z, y, j, l / 2) for j in range(par, 2 * (self.r[y] + 2), 2)}
            hit = [(i, j) for i in A for j in B if abs(A[i] - B[j]) < tol * size]
            if len(hit) != 1:
                return False, f'edge {e} not realised ({len(hit)} hits)'
            idx[(e, x)], idx[(e, y)] = hit[0]
        for x in range(self.V):
            n = 2 * (self.r[x] + 2)
            c = self.cyc[x]
            for i in range(len(c)):
                dd = (idx[(c[(i + 1) % len(c)], x)] - idx[(c[i], x)]) % n
                if len(c) == 1:
                    dd = n
                if dd != self.corner[x][i]:
                    return False, f'corner {i} at the vertex {x}: {dd} instead of {self.corner[x][i]}'
        return True, 'pattern realised: types, lengths, cyclic order and corner angles'


_cache = {}


def JAC(a, b, n=60):
    if (a, b, n) not in _cache:
        _cache[(a, b, n)] = roots_jacobi(n, a, b)
    return _cache[(a, b, n)]
