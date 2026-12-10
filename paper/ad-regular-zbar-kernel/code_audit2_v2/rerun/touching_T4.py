"""Touching OSC example T4 (constructor C, third pass).

T4: four maps S_b(z) = z/4 + b of the unit square Q = [0,1]^2, b in {0, (1+i)/4, 3(1+i)/4, 3/4}
(letters 0,1,2,3 = grid squares (0,0), (1,1), (3,3), (3,0) of the 4x4 grid).  sum r_j = 1.

Checks (exact rational arithmetic where stated):
  (1) OSC with O = (0,1)^2: S_b(O) are the open grid squares, pairwise disjoint, inside O  [exact].
  (2) touching: S_0(1+i) = S_1(0) = (1+i)/4, with 0 = fix(S_0) in E and 1+i = fix(S_2) in E, so E_0 and E_1 meet  [exact];
      SSC fails.  Non-collinear: fix points 0, 1, 1+i  [exact].
  (3) SOSC: fix(S_1) = (1+i)/3 lies in O; E_1 is contained in [1/4,1/2]^2, so dist(E_1, C minus O) >= 1/4 [exact].
      Hence u_0 = '1' is a good prefix and every word starting with 1 is good (its fixed point lies in O).
  (4) certified fixed-point integrals Phi_K(w), Phi_C(w) for good homothety words w (all maps here are homotheties),
      by second-order barycentric quadrature with a rigorous discretisation bound (rounding not included);
      the method is that of paper/ad-regular-zbar-kernel/code/indep_cm.py (copied below).  Under touching the
      decomposition E minus E_w = union of E_{(w|i) j}, j != w_{i+1}, holds up to mu-null sets, which suffices.
  (5) the corner fixed points 0, 1, 1+i are NOT good: S_1(0) = (1+i)/4 is a touching point, so cylinder truncations
      at points of E_1 near S_1(E_{0^n}) do not compare with ball truncations; we record Phi_K at the corners only
      as numbers.
Output: touching_T4.txt
"""
import numpy as np
from fractions import Fraction as Fr
from itertools import product
import sys, time


class IFS:
    def __init__(self, maps):
        self.a = np.array([complex(m[0]) for m in maps])
        self.b = np.array([complex(m[1]) for m in maps])
        self.f = np.array([bool(m[2]) for m in maps])
        self.r = np.abs(self.a)
        assert abs(self.r.sum() - 1) < 1e-12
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
        assert not f
        return b / (1 - a)

    def _diam_bound(self, L=6):
        n = len(self.r)
        A, B, F = np.array([1 + 0j]), np.array([0j]), np.array([False])
        for _ in range(L):
            parts = [self.compose_cells(A, B, F, j) for j in range(n)]
            A = np.concatenate([p[0] for p in parts]); B = np.concatenate([p[1] for p in parts]); F = np.concatenate([p[2] for p in parts])
        pts = A * np.where(F, np.conj(self.c), self.c) + B
        from scipy.spatial import ConvexHull
        P = np.c_[pts.real, pts.imag]
        hv = pts[ConvexHull(P).vertices]
        dmax = np.max(np.abs(hv[:, None] - hv[None, :]))
        rL = np.max(self.r) ** L
        return dmax / (1 - 2 * rL)

    def cm(self, w, eta=1e-10, max_cells=6_000_000):
        n = len(self.r)
        x = self.fixed(*self.word(w))
        totK, totC, eK, eC = 0j, 0j, 0.0, 0.0
        cells = []
        for i in range(len(w)):
            pa, pb, pf = self.word(w[:i])
            for j in range(n):
                if j == w[i]:
                    continue
                cells.append(self.compose_cells(np.array([pa]), np.array([pb]), np.array([pf]), j))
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
    return "%+.10f%+.10fi" % (z.real, z.imag)


def exact_checks(out):
    q = Fr(1, 4)
    bs = [(Fr(0), Fr(0)), (q, q), (3 * q, 3 * q), (3 * q, Fr(0))]
    S = lambda j, z: (z[0] / 4 + bs[j][0], z[1] / 4 + bs[j][1])
    fix = lambda j: (bs[j][0] / (1 - q), bs[j][1] / (1 - q))
    out.append("exact: fixed points " + ", ".join("S_%d: (%s,%s)" % (j, *fix(j)) for j in range(4)))
    sq = [(bs[j][0], bs[j][0] + q, bs[j][1], bs[j][1] + q) for j in range(4)]
    disjoint = all(sq[i][1] <= sq[j][0] or sq[j][1] <= sq[i][0] or sq[i][3] <= sq[j][2] or sq[j][3] <= sq[i][2]
                   for i in range(4) for j in range(i + 1, 4))
    out.append("exact: open grid squares S_j((0,1)^2) pairwise disjoint and inside (0,1)^2: %s" % disjoint)
    t0, t1 = S(0, fix(2)), S(1, fix(0))
    out.append("exact: S_0(fix S_2) = (%s,%s), S_1(fix S_0) = (%s,%s): equal = %s  -> E_0 and E_1 touch" % (*t0, *t1, t0 == t1))
    f0, f1, f3 = fix(0), fix(2), fix(3)
    det = (f1[0] - f0[0]) * (f3[1] - f0[1]) - (f1[1] - f0[1]) * (f3[0] - f0[0])
    out.append("exact: det(fix S_2 - fix S_0, fix S_3 - fix S_0) = %s (non-zero -> E not in a line)" % det)
    out.append("exact: fix S_1 = (%s,%s) in (0,1)^2; E_1 in [1/4,1/2]^2, margin to boundary of (0,1)^2 = 1/4" % fix(1))


def main():
    t0 = time.time()
    out = ["== T4: S_b(z) = z/4 + b, b in {0, (1+i)/4, 3(1+i)/4, 3/4} (letters 0,1,2,3); OSC with touching"]
    exact_checks(out)
    S = IFS([(0.25, b, False) for b in [0, 0.25 + 0.25j, 0.75 + 0.75j, 0.75]])
    out.append("barycentre c = %s, second moment V = %.12f, diam bound D = %.9f (true diam = sqrt2 = %.9f)"
               % (fmt(S.c), S.V, S.D, np.sqrt(2)))
    out.append("-- good homothety words (fixed point in O = (0,1)^2):")
    good = [(1,), (1, 0), (1, 2), (1, 3), (1, 1, 0), (1, 0, 1), (1, 3, 2)]
    for w in good:
        PK, eK, PC, eC, x = S.cm(w, eta=1e-10)
        out.append("w=%-4s x_w=%s  Phi_K=%s (+-%.1e) |Phi_K|=%.6e  Phi_C=%s (+-%.1e)"
                   % (''.join(map(str, w)), fmt(x), fmt(PK), eK, abs(PK), fmt(PC), eC))
        sys.stdout.flush()
    out.append("-- corner words (fixed point on the boundary of O; not good, numbers only):")
    for w in [(0,), (2,), (3,)]:
        PK, eK, PC, eC, x = S.cm(w, eta=1e-10)
        out.append("w=%-4s x_w=%s  Phi_K=%s (+-%.1e)  Phi_C=%s (+-%.1e)" % (''.join(map(str, w)), fmt(x), fmt(PK), eK, fmt(PC), eC))
    out.append("elapsed %.1f s; bounds exclude floating-point rounding (~1e-14 relative)" % (time.time() - t0))
    with open(__file__.replace('.py', '.txt'), 'w') as fh:
        fh.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
