# Curated by Paata Ivanisvili
"""Fast evaluation of one spherical harmonic by quintic splines in three equatorial bands,
critical points, exact count N(f) of the nodal components by Morse theory."""
import numpy as np
from scipy.interpolate import RectBivariateSpline
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from sph import Sph, Field, move, fib, dedupe

PERM = {2: [0, 1, 2], 0: [1, 2, 0], 1: [2, 0, 1]}


def legendre_table(S, th):
    n = S.n
    ct, st = np.cos(th), np.sin(th)
    K = len(th)
    prev = np.zeros((n + 1, K)); cur = np.zeros((n + 1, K)); cur[0] = 1
    pw = np.ones(K); mm = np.arange(n + 1)
    for l in range(1, n + 1):
        k = mm[:l]
        den = np.sqrt(l * l - k * k * 1.0)[:, None]
        c2 = np.sqrt(np.maximum((l - 1.0) ** 2 - k * k, 0))[:, None]
        new = np.zeros((n + 1, K))
        new[:l] = ((2 * l - 1.0) * ct * cur[:l] - c2 * prev[:l]) / den
        pw = pw * st
        new[l] = S.smm[l] * pw
        prev, cur = cur, new
    return cur


class Atlas:
    """data that depend on n only"""
    def __init__(self, n, h=0.3):
        self.S = S = Sph(n)
        nu = S.nu
        lo = np.arccos(0.62)
        Nt = int((np.pi - 2 * lo) * nu / h) + 12
        self.th = np.linspace(lo - 6 * h / nu, np.pi - lo + 6 * h / nu, Nt)
        self.Np = int(2 * np.pi * nu / h / 4) * 4 + 4
        self.pad = 8
        j = np.arange(-self.pad, self.Np + self.pad + 1)
        self.ph = j * 2 * np.pi / self.Np
        self.T = legendre_table(S, self.th)
        m = S.m
        Lx = np.zeros((2 * n + 1, 2 * n + 1), complex)
        Ly = Lx.copy()
        for i in range(2 * n + 1):
            e = np.zeros(2 * n + 1, complex); e[i] = 1
            a, b, c = S.L(e)
            Lx[:, i] = a / 1j; Ly[:, i] = b / 1j
        Ld = (Lx + Ly + np.diag(m)) / np.sqrt(3)
        w, V = np.linalg.eigh(Ld)
        w = np.round(w)
        self.R = {2: np.eye(2 * n + 1)}
        E = lambda t: (V * np.exp(1j * t * w)) @ V.conj().T
        A, B = E(2 * np.pi / 3), E(-2 * np.pi / 3)
        rng = np.random.default_rng(0)
        z = S.random(rng)
        x = rng.standard_normal((5, 3)); x /= np.linalg.norm(x, axis=1)[:, None]
        F = Field(S, z)
        for a in (0, 1):
            errs = [abs(Field(S, M @ z).val(x[:, PERM[a]]) - F.val(x)).max() for M in (A, B)]
            self.R[a] = (A, B)[int(np.argmin(errs))]
            assert min(errs) < 1e-8, errs


class Fast:
    def __init__(self, At, z, k=5):
        self.At = At; self.S = At.S; self.z = z
        n = self.S.n
        self.F = Field(self.S, z)
        self.sp = {}
        m = np.arange(n + 1)
        for a in (0, 1, 2):
            zz = At.R[a] @ z
            c = zz[n:] * (-1.0) ** m                 # coefficient of S_n^m e^{im phi}, m>=0
            spec = np.zeros((At.Np // 2 + 1, len(At.th)), complex)
            spec[: n + 1] = c[:, None] * At.T
            g = np.fft.irfft(np.conj(np.conj(spec)), n=At.Np, axis=0) * At.Np
            g = g.T
            idx = np.arange(-At.pad, At.Np + At.pad + 1) % At.Np
            self.sp[a] = RectBivariateSpline(At.th, At.ph, g[:, idx], kx=k, ky=k, s=0)

    def ev(self, x, order=0):
        """value; order>=1: + gradient (ambient, scaled); order 2: + Hessian h11,h12,h22 in frame (e_th,e_ph)"""
        nu = self.S.nu
        K = len(x)
        ch = np.argmin(np.abs(x), axis=1)
        v = np.empty(K)
        if order >= 1:
            G = np.empty((K, 3)); E1 = np.empty((K, 3)); E2 = np.empty((K, 3)); g1 = np.empty(K); g2 = np.empty(K)
        if order >= 2:
            H = np.empty((3, K))
        for a in (0, 1, 2):
            i = np.nonzero(ch == a)[0]
            if len(i) == 0:
                continue
            y = x[i][:, PERM[a]]
            th = np.arccos(np.clip(y[:, 2], -1, 1)); ph = np.arctan2(y[:, 1], y[:, 0]) % (2 * np.pi)
            s = self.sp[a]
            v[i] = s.ev(th, ph)
            if order >= 1:
                st, ct = np.sin(th), np.cos(th); cp, sp_ = np.cos(ph), np.sin(ph)
                ft = s.ev(th, ph, dx=1); fp = s.ev(th, ph, dy=1)
                e1 = np.stack([ct * cp, ct * sp_, -st], 1); e2 = np.stack([-sp_, cp, 0 * cp], 1)
                inv = np.argsort(PERM[a])
                e1 = e1[:, inv]; e2 = e2[:, inv]
                E1[i] = e1; E2[i] = e2
                g1[i] = ft / nu; g2[i] = fp / st / nu
                G[i] = g1[i][:, None] * e1 + g2[i][:, None] * e2
            if order >= 2:
                ftt = s.ev(th, ph, dx=2); ftp = s.ev(th, ph, dx=1, dy=1); fpp = s.ev(th, ph, dy=2)
                H[0, i] = ftt / nu ** 2
                H[1, i] = (ftp / st - ct * fp / st ** 2) / nu ** 2
                H[2, i] = (fpp / st ** 2 + ct / st * ft) / nu ** 2
        if order == 0:
            return v
        if order == 1:
            return v, G
        return v, g1, g2, H[0], H[1], H[2], E1, E2

    def crit(self, spacing=0.7, extra=None):
        nu = self.S.nu
        st = fib(int(4 * np.pi * nu ** 2 / spacing ** 2))
        st = st[st[:, 2] >= -0.6 / nu]
        if extra is not None:
            st = np.vstack([st, extra])
        x = st; act = np.arange(len(x)); ok = np.zeros(len(x), bool)
        for it in range(25):
            if len(act) == 0:
                break
            v, g1, g2, a, b, c, e1, e2 = self.ev(x[act], 2)
            det = a * c - b * b
            det = np.where(np.abs(det) < 1e-14, 1e-14, det)
            s1 = -(c * g1 - b * g2) / det; s2 = -(-b * g1 + a * g2) / det
            r = np.hypot(s1, s2); q = np.minimum(1, 0.35 / np.maximum(r, 1e-300))
            x[act] = move(x[act], (s1 * q)[:, None] * e1 + (s2 * q)[:, None] * e2, nu)
            fin = r < 1e-7
            ok[act[fin]] = True
            act = act[~fin]
        y = dedupe(x[ok], 2e-5 / nu)
        # polish with the exact derivatives
        for _ in range(3):
            v, g1, g2, a, b, c, e1, e2 = self.F.full(y)
            det = a * c - b * b
            s1 = -(c * g1 - b * g2) / det; s2 = -(-b * g1 + a * g2) / det
            r = np.hypot(s1, s2); q = np.minimum(1, 0.01 / np.maximum(r, 1e-300))
            y = move(y, (s1 * q)[:, None] * e1 + (s2 * q)[:, None] * e2, nu)
        y = y[r < 1e-6]
        y = dedupe(np.vstack([y, -y]), 2e-6 / nu)
        v, g1, g2, a, b, c, e1, e2 = self.F.full(y)
        det = a * c - b * b
        typ = np.where(det < 0, 0, np.where(a + c < 0, 1, -1))
        return dict(x=y, v=v, typ=typ, a=a, b=b, c=c, e1=e1, e2=e2, g=np.hypot(g1, g2))

    def climb(self, x, sgn, ext, exv, step0=0.05):
        """follow ascending paths of sgn*f from the points x to local maxima of sgn*f (list ext); return indices"""
        from scipy.spatial import cKDTree
        nu = self.S.nu
        t = cKDTree(ext)
        res = -np.ones(len(x), int)
        act = np.arange(len(x)); x = x.copy(); step = np.broadcast_to(step0, len(x)).astype(float).copy()
        for it in range(4000):
            if len(act) == 0:
                break
            v, G = self.ev(x[act], 1)
            v = v * sgn; G = G * sgn
            r = np.linalg.norm(G, axis=1)
            d, j = t.query(x[act])
            near = d * nu < 0.2
            if near.any():
                # accept if f increases along the segment to the extremum
                k = np.nonzero(near)[0]
                good = np.sum(G[k] * (ext[j[k]] - x[act[k]]), 1) > 0; last = v[k]
                for lam in np.arange(1, 13) / 12:
                    y = (1 - lam) * x[act[k]] + lam * ext[j[k]]
                    y /= np.linalg.norm(y, axis=1)[:, None]
                    w = self.ev(y) * sgn
                    good &= w >= last - 1e-9; last = w
                res[act[k[good]]] = j[k[good]]
                stay = np.ones(len(act), bool); stay[k[good]] = False
            else:
                stay = np.ones(len(act), bool)
            a2 = act[stay]
            if len(a2) == 0:
                break
            D = G[stay] / np.maximum(r[stay], 1e-300)[:, None]
            # the whole step has to be ascending, otherwise a path could jump over a low pass
            up = np.ones(len(a2), bool); last = v[stay]
            for lam in (0.25, 0.5, 0.75, 1.0):
                y = move(x[a2], D * (lam * step[a2])[:, None], nu)
                w = self.ev(y) * sgn
                up &= w > last
                last = w
            x[a2[up]] = y[up]
            step[a2[up]] = np.minimum(step[a2[up]] * 1.3, 0.15)
            step[a2[~up]] *= 0.4
            act = a2
        return res

    def count(self, cr=None, detail=False, extra=None):
        """N(f): number of components of {f=0}"""
        if cr is None:
            for sp in (0.7, 0.45, 0.3):
                cr = self.crit(sp, extra)
                if (cr['typ'] != 0).sum() - (cr['typ'] == 0).sum() == 2:
                    break
        x, v, typ = cr['x'], cr['v'], cr['typ']
        nM, nm, ns = (typ == 1).sum(), (typ == -1).sum(), (typ == 0).sum()
        euler = nM + nm - ns
        sad = np.nonzero(typ == 0)[0]
        out = {}
        comps = {}; chi = {}
        for sgn in (1, -1):
            ex = np.nonzero(typ == sgn)[0]
            s = sad[v[sad] * sgn > 0]
            a, b, c = cr['a'][s] * sgn, cr['b'][s] * sgn, cr['c'][s] * sgn
            lam = (a + c) / 2 + np.hypot((a - c) / 2, b)
            w1, w2 = b, lam - a
            alt = np.hypot(w1, w2) < 1e-9
            u1 = np.where(alt, lam - c, w1); u2 = np.where(alt, b, w2)
            q = np.hypot(u1, u2); u1, u2 = u1 / q, u2 / q
            d = u1[:, None] * cr['e1'][s] + u2[:, None] * cr['e2'][s]
            e = np.minimum(0.05, 0.1 * lam)[:, None]
            st = np.vstack([move(x[s], e * d, self.S.nu), move(x[s], -e * d, self.S.nu)])
            r = self.climb(st, sgn, x[ex], v[ex], step0=np.tile(np.minimum(0.12, 0.3 * lam), 2))
            if (r < 0).any():
                out['fail'] = True
            k = len(s)
            g = coo_matrix((np.ones(k), (r[:k], r[k:])), shape=(len(ex), len(ex)))
            comps[sgn] = connected_components(g, directed=False)[0]
            chi[sgn] = len(ex) - k
        N = comps[1] + comps[-1] - 1
        chk = (2 * comps[1] - chi[1], 2 * comps[-1] - chi[-1])
        ok = euler == 2 and chk[0] == N and chk[1] == N and 'fail' not in out
        return (N, ok, dict(euler=int(euler), chk=chk, comps=comps, crit=cr)) if detail else (N, ok)


if __name__ == "__main__":
    import time
    rng = np.random.default_rng(3)
    for n in (1, 2, 3, 10, 40, 60):
        t = time.time()
        At = Atlas(n)
        res = []
        for _ in range(3):
            z = At.S.random(rng)
            Q = Fast(At, z)
            x = rng.standard_normal((2000, 3)); x /= np.linalg.norm(x, axis=1)[:, None]
            v, G = Q.ev(x, 1)
            v0, G0 = Q.F.grad(x)
            e = (abs(v - v0).max(), abs(G - G0).max())
            N, ok, d = Q.count(detail=True)
            res.append((int(N), ok, len(d['crit']['x']), round(len(d['crit']['x']) / n ** 2, 3), d['euler']))
        print(n, "spline error %.1e %.1e" % e, res, "time %.1f" % (time.time() - t), flush=True)
