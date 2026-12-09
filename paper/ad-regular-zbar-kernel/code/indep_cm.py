"""Independent check of constructor B's CM fixed-point integrals (hostile audit B).

Phi_k(w) = int_{E minus E_w} k(x_w - y) dmu(y),  x_w = fixed point of S_w,  mu = natural self-similar measure (weights r_j).

Method (different from code_B, which uses first-order point masses at S_u(x0)):
  * second-order barycentric quadrature: each accepted cell E_u is replaced by the mass r_u at its barycentre
    c_u = S_u(c), where c = int y dmu is the exact barycentre (fixed point of c -> sum r_j S_j(c));
    the first-order Taylor term then integrates to zero exactly;
  * the exact second moment int_{E_u} |y - c_u|^2 dmu = r_u^3 V with V = sum r_j |S_j c - c|^2 / (1 - sum r_j^3);
  * Taylor remainder: for f = K = conj(z)/z^2, |f(z+h) - f(z) - Df(z)h| <= 5 |h|^2 / rho^3, for f = C = 1/z the
    constant is 1 (rho = distance from x_w to the segment [c_u, y], >= |x_w - c_u| - r_u D);
  * D = rigorous upper bound for diam E from the exact diameter of level-L barycentre points;
  * adaptive refinement: a cell is accepted once its remainder bound is <= eta * r_u.
Rounding errors (~1e-14 relative) are not included in the bounds.
"""
import numpy as np
from itertools import product


class IFS:
    def __init__(self, maps):
        # maps: list of (a, b, refl): S(z) = a z + b, or a conj(z) + b if refl
        self.a = np.array([complex(m[0]) for m in maps])
        self.b = np.array([complex(m[1]) for m in maps])
        self.f = np.array([bool(m[2]) for m in maps])
        self.r = np.abs(self.a)
        assert abs(self.r.sum() - 1) < 1e-12, "similarity dimension must be 1"
        c = 0j
        for _ in range(5000):
            cn = np.sum(self.r * self.apply1(np.arange(len(maps)), c))
            if abs(cn - c) < 1e-17:
                break
            c = cn
        self.c = cn
        self.V = np.sum(self.r * np.abs(self.apply1(np.arange(len(maps)), self.c) - self.c) ** 2) / (1 - np.sum(self.r ** 3))
        self.D = self._diam_bound()

    def apply1(self, j, z):
        zz = np.where(self.f[j], np.conj(z), z)
        return self.a[j] * zz + self.b[j]

    def compose_cells(self, A, B, F, j):
        """cells S_u -> S_u o S_j (vectorised over cells, fixed letter j)"""
        aj, bj, fj = self.a[j], self.b[j], self.f[j]
        A2 = np.where(F, A * np.conj(aj), A * aj)
        B2 = np.where(F, A * np.conj(bj), A * bj) + B
        F2 = np.logical_xor(F, fj)
        return A2, B2, F2

    def word(self, w):
        A, B, F = np.array([1 + 0j]), np.array([0j]), np.array([False])
        for j in w:
            A, B, F = self.compose_cells(A, B, F, j)
        return A[0], B[0], bool(F[0])

    @staticmethod
    def fixed(a, b, f):
        if not f:
            return b / (1 - a)
        M = np.array([[a.real, a.imag], [a.imag, -a.real]]) - np.eye(2)
        s = np.linalg.solve(M, -np.array([b.real, b.imag]))
        return s[0] + 1j * s[1]

    def _diam_bound(self, L=None):
        n = len(self.r)
        if L is None:
            L = max(1, int(np.log(4000) / np.log(n)))
        A, B, F = np.array([1 + 0j]), np.array([0j]), np.array([False])
        for _ in range(L):
            parts = [self.compose_cells(A, B, F, j) for j in range(n)]
            A = np.concatenate([p[0] for p in parts]); B = np.concatenate([p[1] for p in parts]); F = np.concatenate([p[2] for p in parts])
        pts = A * np.where(F, np.conj(self.c), self.c) + B
        try:
            from scipy.spatial import ConvexHull
            P = np.c_[pts.real, pts.imag]
            hv = pts[ConvexHull(P).vertices]
        except Exception:
            hv = pts
        dmax = np.max(np.abs(hv[:, None] - hv[None, :]))
        # every y in E_u is within r_u * diam(conv E) = r_u * diam E of the barycentre S_u(c) (c in conv E)
        rL = np.max(self.r) ** L
        return dmax / (1 - 2 * rL)

    def cm(self, w, eta=1e-10, max_cells=4_000_000):
        """returns (Phi_K, err_K, Phi_C, err_C, x_w)"""
        n = len(self.r)
        x = self.fixed(*self.word(w))
        totK, totC, eK, eC = 0j, 0j, 0.0, 0.0
        cells = []
        for i in range(len(w)):
            pa, pb, pf = self.word(w[:i])
            for j in range(n):
                if j == w[i]:
                    continue
                A, B, F = self.compose_cells(np.array([pa]), np.array([pb]), np.array([pf]), j)
                cells.append((A, B, F))
        A = np.concatenate([c[0] for c in cells]); B = np.concatenate([c[1] for c in cells]); F = np.concatenate([c[2] for c in cells])
        while len(A):
            if len(A) > max_cells:
                raise RuntimeError("too many cells")
            r = np.abs(A)
            cu = A * np.where(F, np.conj(self.c), self.c) + B
            d = x - cu
            rho = np.abs(d) - r * self.D
            ok = rho > 0
            rem = np.full(len(A), np.inf)
            rem[ok] = r[ok] ** 3 * self.V / rho[ok] ** 3
            acc = ok & (5 * rem <= eta * r)
            dd = d[acc]
            totK += np.sum(r[acc] * np.conj(dd) / dd ** 2)
            totC += np.sum(r[acc] / dd)
            eK += 5 * np.sum(rem[acc])
            eC += np.sum(rem[acc])
            A, B, F = A[~acc], B[~acc], F[~acc]
            if len(A):
                parts = [self.compose_cells(A, B, F, j) for j in range(n)]
                A = np.concatenate([p[0] for p in parts]); B = np.concatenate([p[1] for p in parts]); F = np.concatenate([p[2] for p in parts])
        return totK, eK, totC, eC, x


def fmt(z):
    return "%+.9f%+.9fi" % (z.real, z.imag)


def four_corner():
    vs = [1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j]
    S = IFS([(0.25, 0.75 * v, False) for v in vs])
    out = ["== four-corner set (corners +-1+-i, ratio 1/4); B's labels: word '1' = corner 1+i, letters 1..4 =",
           "   corners 1+i, -1+i, -1-i, 1-i.  diam bound D = %.9f (true 2*sqrt2 = %.9f), V = %.9f" % (S.D, 2 * np.sqrt(2), S.V)]
    vals = {}
    for w in [(0,), (1,), (2,), (3,)] + [w for w in product(range(4), repeat=2) if w[0] != w[1]]:
        PK, eK, PC, eC, x = S.cm(w)
        vals[w] = (PK, eK, PC, eC)
        out.append("w=%-3s Phi_K=%s (+-%.1e)  Phi_C=%s (+-%.1e)" % (''.join(str(c + 1) for c in w), fmt(PK), eK, fmt(PC), eC))
    PK1, eK1, PC1, eC1 = vals[(0,)]
    ts = -0.75 - 0.25 * PK1.real / PC1.real
    dts = 0.25 * (eK1 / abs(PC1.real) + abs(PK1.real) * eC1 / PC1.real ** 2)
    out.append("k_t = Re K/4 + (t+3/4) Re C: vertex-1 integral vanishes at t_* = %.9f (+-%.1e)" % (ts, dts))
    PK, eK, PC, eC = vals[(0, 3)]
    v = 0.25 * PK.real + (ts + 0.75) * PC.real
    out.append("   t_*: Phi(14) = %.9e  (quadrature +-%.1e, t_*-uncertainty +-%.1e)" % (v, 0.25 * eK + abs(ts + .75) * eC, dts * abs(PC.real)))
    return out


def h7(r0):
    r1 = (1 - r0) / 6
    hexa = np.exp(2j * np.pi * np.arange(6) / 6)
    return IFS([(r1, v * (1 - r1), False) for v in hexa] + [(r0, 0, False)])


def h7_checks():
    out = ["== H7(r0): six maps r1 z + (1-r1) zeta^k, centre map r0 z, 6 r1 + r0 = 1"]
    eta = 1e-9
    f = lambda r0: h7(r0).cm((0,), eta=eta)[0].real
    a, b = 0.17, 0.18
    fa, fb = f(a), f(b)
    assert fa < 0 < fb
    for _ in range(34):
        m = 0.5 * (a + b)
        fm = f(m)
        if fm < 0:
            a, fa = m, fm
        else:
            b, fb = m, fm
    r0s = 0.5 * (a + b)
    S = h7(r0s)
    PK, eK, PC, eC, x = S.cm((0,), eta=eta)
    slope = (f(r0s + 1e-4) - f(r0s - 1e-4)) / 2e-4
    out.append("r0* = %.10f (bisection on the quadrature value; |Phi_K(0)| = %.1e, bound %.1e, slope %.4f -> root +-%.1e)"
               % (r0s, abs(PK), eK, slope, eK / abs(slope)))
    PKc, eKc, *_ = S.cm((6,), eta=eta)
    out.append("centre word 6: Phi_K = %s (+-%.1e)  [vanishes by 6-fold symmetry]" % (fmt(PKc), eKc))
    for w in [(0, 1), (0, 2), (0, 3), (0, 6), (6, 0), (3, 5)]:
        PK, eK, PC, eC, x = S.cm(w, eta=eta)
        out.append("w=%d%d Phi_K = %s (+-%.1e)" % (w[0], w[1], fmt(PK), eK))
    return out


def huovinen_fixed_m(ms=(2, 3, 4, 6, 8)):
    """Freeze m_n = m in Huovinen's construction: one 'odd' step (duplicate at height diam/m) followed by one 'even'
    step (keep the pieces 2,4,...,2m of 2m) is the SSC rotation-free IFS S_{l,e}(z) = z/(2m) + (2l-1)/(2m) + i e/m."""
    out = ["== fixed-m Huovinen sets H_m (2m maps of ratio 1/(2m), no rotations); kernel k_H = x y^2/|z|^4 = -k_{-1}",
           "   k_H = Re(-K/4 + C/4).  Word (m,0) has fixed point 1 = max Re over E, so k_H(1 - y) >= 0 on E: Phi > 0 by sign.",
           "   H_m is invariant under the half-turn psi(z) = (2m+2i)/(2m-1) - z (psi S_{l,e} psi^-1 = S_{m+1-l,1-e}), so",
           "   Phi(u psi(u)) = 0 exactly for odd kernels, e.g. the word (1,0)(m,1) below."]
    for m in ms:
        maps = [(1 / (2 * m), (2 * l - 1) / (2 * m) + 1j * e / m, False) for e in (0, 1) for l in range(1, m + 1)]
        S = IFS(maps)
        idx = lambda l, e: e * m + (l - 1)
        rows = []
        for name, w in [("(m,0)", (idx(m, 0),)), ("(1,0)", (idx(1, 0),)), ("(1,1)", (idx(1, 1),)),
                        ("(m,1)", (idx(m, 1),)), ("(1,0)(m,1)", (idx(1, 0), idx(m, 1)))]:
            PK, eK, PC, eC, x = S.cm(w, eta=1e-9 if m <= 6 else 1e-7)
            val = -0.25 * PK.real + 0.25 * PC.real
            err = 0.25 * (eK + eC)
            rows.append("%s: x_w=%s Phi_kH=%+.6e (+-%.1e)" % (name, fmt(x), val, err))
        out.append("m=%2d: " % m + " | ".join(rows))
    return out


if __name__ == "__main__":
    import sys
    res = []
    for fn in (four_corner, h7_checks, huovinen_fixed_m):
        res += fn()
        print("\n".join(res[-3:]), flush=True)
    open(__file__.replace(".py", ".txt"), "w").write("\n".join(res) + "\n")
    print("\n".join(res))
