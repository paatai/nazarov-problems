"""Numerical tests of R1 and of the ingredients of R2 on explicit bodies of type (P3).

K = Z + C_1 + C_2 + C_3 + I_1 + I_2 + I_3 with Z = diag(r) B^3 (generating measure charges no great circle),
C_i = ellipse in E_i with semi-axes p_i (along e_j) and q_i (along e_k), j<k, and I_i = [-e_i, e_i].
Everything is computed from the definition h_{Pi L}(u) = |L | u^perp| (areas of projections, via mixed areas of the
projected summands: ellipses and segments), independently of the structure formulas, and compared with:
 (N1) R1: h_{Pi K} = h_W + sum h_{G_i} + sum A_i |u_i|, W = Pi Z + 2 sum Pi(Z,C_l) + 2 sum Pi(C_l,C_m), G_i = 4 J_i N_i;
 (N2) h_{Pi^2 K}(e_i) = |Pi K | E_i| (direct quadrature of h_{Pi K} on E_i) against |P_i + X_ij[-e_j,e_j] + X_ik[-e_k,e_k]|,
      X_ij = 4 nu_{ki} + A_j, X_ik = 4 nu_{ji} + A_k, P_i = W|E_i + G_i, and h_{P_i}(e_k) = d_k + 4 w^j_i nu_{kj} + 4 z_j + 4 w^i_j H_i;
 (N3) the face of Pi K with normal e_i (finite differences of h_{Pi K} at e_i) has support function
      h_{G_i}(x) + A_j |x_j| + A_k |x_k| + <x, x0>  (x in E_i), hence area 16 zeta_i + 16(A_j nu_ij + A_k nu_ik) + 4 A_j A_k.
      The support comparison is reliable to ~1e-5; the area obtained from the finite-difference support is not (errors up
      to ~1e-2 from the one-sided differences); the area formula itself is checked to ~1e-10 in numerics_general_s.py.
"""
import numpy as np
from scipy.special import ellipe

rng = np.random.default_rng(2026)
E = np.eye(3)


def jk(i):
    return [m for m in range(3) if m != i]


class Body:
    def __init__(self, r, p, q):
        self.r, self.p, self.q = np.array(r, float), np.array(p, float), np.array(q, float)
        self.ell = [np.diag(self.r**2)]            # Z
        for i in range(3):
            j, k = jk(i)
            self.ell.append(self.p[i]**2 * np.outer(E[j], E[j]) + self.q[i]**2 * np.outer(E[k], E[k]))
        self.seg = [E[i].copy() for i in range(3)]

    # ---------- data of the finite system ----------
    def data(self):
        r, p, q = self.r, self.p, self.q
        w = np.zeros((3, 3))
        a = np.zeros(3)
        for i in range(3):
            j, k = jk(i)
            w[i, j], w[i, k] = p[i], q[i]
            a[i] = np.pi * p[i] * q[i]
        z = r.copy()
        A = np.array([a[i] + 4 * w[i, jk(i)[0]] + 4 * w[i, jk(i)[1]] + 4 for i in range(3)])
        H = np.array([z[i] + w[jk(i)[0], i] + w[jk(i)[1], i] + 1 for i in range(3)])
        nu = lambda i, j: z[j] + w[i, j]
        zeta = np.zeros(3)
        for i in range(3):          # N_i = Y_i + C_i, Y_i = Z|E_i (ellipse with semi-axes r_j, r_k)
            j, k = jk(i)
            Y = np.diag([r[j]**2, r[k]**2]); C = np.diag([p[i]**2, q[i]**2])
            zeta[i] = area_ell(Y) + 2 * mixed_ell(Y, C) + area_ell(C)
        d = zeta - a
        return dict(a=a, w=w, z=z, A=A, H=H, nu=nu, zeta=zeta, d=d)


def area_ell(M2):
    return np.pi * np.sqrt(max(np.linalg.det(M2), 0.0))


def perimeter(M2):
    lam = np.sort(np.linalg.eigvalsh(M2))[::-1]
    a_, b_ = np.sqrt(max(lam[0], 0)), np.sqrt(max(lam[1], 0))
    return 4 * a_ * ellipe(1 - (b_ / a_)**2)


def mixed_ell(Ma, Mb):
    """V(E_a, E_b) for ellipses h(v) = sqrt(v^T M v); map E_b to the unit disc."""
    lam, U = np.linalg.eigh(Mb)
    T = U @ np.diag(1 / np.sqrt(lam)) @ U.T          # T E_b = B^2  (E_b = Mb^{1/2} B^2)
    Ma2 = T @ Ma @ T.T
    return perimeter(Ma2) / 2 / abs(np.linalg.det(T))


def proj_summands(body_ell, body_seg, u):
    u = u / np.linalg.norm(u)
    f1 = np.cross(u, [1.0, 0.3, 0.1]); f1 /= np.linalg.norm(f1)
    f2 = np.cross(u, f1)
    F = np.stack([f1, f2], 1)
    ells, segs = [], []
    for M in body_ell:
        M2 = F.T @ M @ F
        lam, U = np.linalg.eigh(M2)
        if lam[0] > 1e-13 * max(lam[1], 1e-300):
            ells.append(M2)
        elif lam[1] > 1e-300:
            segs.append(np.sqrt(lam[1]) * U[:, 1])
    for y in body_seg:
        y2 = F.T @ y
        if np.linalg.norm(y2) > 1e-15:
            segs.append(y2)
    return ells, segs


def area_sum(ells, segs):
    tot = 0.0
    for s in range(len(ells)):
        for t in range(len(ells)):
            tot += area_ell(ells[s]) if s == t else mixed_ell(ells[s], ells[t])
    for M2 in ells:
        for y in segs:
            n = np.array([-y[1], y[0]]) / np.linalg.norm(y)
            tot += 2 * (2 * np.linalg.norm(y) * np.sqrt(n @ M2 @ n))
    for s in range(len(segs)):
        for t in range(s + 1, len(segs)):
            tot += 2 * (2 * abs(segs[s][0] * segs[t][1] - segs[s][1] * segs[t][0]))
    return tot


def hPi(body, u):
    """h_{Pi K}(u) = |K | u^perp| for any nonzero u (1-homogeneous)."""
    nrm = np.linalg.norm(u)
    ells, segs = proj_summands(body.ell, body.seg, u)
    return nrm * area_sum(ells, segs)


# ---------- structure formulas (R1) ----------
def hW(body, u):
    """W = Pi Z + 2 sum Pi(Z,C_l) + 2 sum_{l<m} Pi(C_l,C_m): the terms of |K|u^perp| without segments, minus the
    atoms Pi C_l = a_l [-e_l, e_l] (these belong to A_l)."""
    nrm = np.linalg.norm(u)
    ells, segs = proj_summands(body.ell, [], u)
    a = np.pi * body.p * body.q
    return nrm * area_sum(ells, segs) - sum(a[l] * abs(u[l]) for l in range(3))


def polygon_area_from_support(hfun, e1, e2, N=720):
    """area of the planar convex body with support function hfun on the circle spanned by e1,e2 (circumscribed polygon
    from N support lines including the quarter directions); Richardson in N (error O(N^-2))."""
    def circ(n):
        th = 2 * np.pi * np.arange(n) / n
        h = np.array([hfun(np.cos(t) * e1 + np.sin(t) * e2) for t in th])
        nx, ny = np.cos(th), np.sin(th)
        nx2, ny2, h2 = np.roll(nx, -1), np.roll(ny, -1), np.roll(h, -1)
        det = nx * ny2 - ny * nx2
        vx = (h * ny2 - h2 * ny) / det
        vy = (nx * h2 - nx2 * h) / det
        return 0.5 * np.sum(vx * np.roll(vy, -1) - vy * np.roll(vx, -1))
    a1, a2 = circ(N), circ(2 * N)
    return (4 * a2 - a1) / 3


def hN(body, i, x):
    """support function of N_i = Z|E_i + C_i at x in E_i."""
    return np.sqrt(x @ body.ell[0] @ x) + np.sqrt(x @ body.ell[1 + i] @ x)


def J(i, x):
    """rotation by 90 degrees in E_i (orientation irrelevant for symmetric bodies)."""
    return np.cross(E[i], x)


def hG(body, i, u):
    x = u - u[i] * E[i]            # u|E_i
    return 4 * hN(body, i, J(i, x))    # h_{4 J_i N_i}(x) = 4 h_{N_i}(J_i^{-1} x); symmetric so sign irrelevant


def hPiK_formula(body, u):
    D = body.data()
    return hW(body, u) + sum(hG(body, i, u) for i in range(3)) + sum(D['A'][i] * abs(u[i]) for i in range(3))


# ---------- planar area from a support function on a great circle, with kinks at quarter points ----------
def area_from_support(hfun, e1, e2, panels=24, nodes=24):
    """(1/2) int_0^{2pi} (h^2 - h'^2) dt on the circle cos t e1 + sin t e2; kinks allowed only at t = m pi/2.
    Composite Gauss-Legendre on each quarter with geometric grading toward both ends; h' by central differences."""
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    # graded breakpoints on [0, pi/2]
    g = np.geomspace(1e-7, 1.0, panels // 2)
    br = np.unique(np.concatenate([[0.0], g * np.pi / 4, np.pi / 2 - g[::-1] * np.pi / 4, [np.pi / 2]]))
    tot = 0.0
    for qd in range(4):
        for a_, b_ in zip(br[:-1], br[1:]):
            t = qd * np.pi / 2 + (a_ + b_) / 2 + (b_ - a_) / 2 * xg
            for tt, ww in zip(t, wg * (b_ - a_) / 2):
                dist = min(tt - qd * np.pi / 2 - a_ + (a_ - 0.0), 1.0)
                hstep = min(1e-6, 0.4 * min(tt - qd * np.pi / 2, (qd + 1) * np.pi / 2 - tt))
                v = np.cos(tt) * e1 + np.sin(tt) * e2
                vp = -np.sin(tt) * e1 + np.cos(tt) * e2
                h0 = hfun(v)
                hp = (hfun(np.cos(tt + hstep) * e1 + np.sin(tt + hstep) * e2)
                      - hfun(np.cos(tt - hstep) * e1 + np.sin(tt - hstep) * e2)) / (2 * hstep)
                tot += ww * (h0**2 - hp**2)
    return tot / 2


def run_checks(body, label):
    D = body.data()
    a, w, z, A, H, nu, zeta, d = (D[k] for k in ('a', 'w', 'z', 'A', 'H', 'nu', 'zeta', 'd'))
    print(f'=== {label}: r={body.r}, p={body.p}, q={body.q}')
    # (N1)
    errs = []
    for _ in range(20):
        u = rng.normal(size=3); u /= np.linalg.norm(u)
        errs.append(abs(hPi(body, u) - hPiK_formula(body, u)) / hPi(body, u))
    for u in [E[0], E[1], E[2], (E[0] + E[1]) / np.sqrt(2)]:
        errs.append(abs(hPi(body, u) - hPiK_formula(body, u)) / hPi(body, u))
    print(f'(N1) R1 decomposition: max rel. error over 24 directions = {max(errs):.2e}')
    # (N2)
    for i in range(3):
        j, k = jk(i)
        hPdir = lambda x: hW(body, x) + hG(body, i, x)          # P_i = W|E_i + G_i (support on E_i)
        hPk = hPdir(E[k]); hPj = hPdir(E[j])
        hPk_formula = d[k] + 4 * w[j, i] * nu(k, j) + 4 * z[j] + 4 * w[i, j] * H[i]
        hPj_formula = d[j] + 4 * w[k, i] * nu(j, k) + 4 * z[k] + 4 * w[i, k] * H[i]
        areaP = area_from_support(hPdir, E[j], E[k])
        Xij = 4 * nu(k, i) + A[j]; Xik = 4 * nu(j, i) + A[k]
        formula = areaP + 4 * Xij * hPk + 4 * Xik * hPj + 4 * Xij * Xik
        direct = area_from_support(lambda x: hPi(body, x), E[j], E[k])
        print(f'(N2) i={i+1}: h_P(e_k) {hPk:.12g} vs formula {hPk_formula:.12g} (rel {abs(hPk-hPk_formula)/hPk:.1e}); '
              f'h_P(e_j) rel {abs(hPj-hPj_formula)/hPj:.1e}; |Pi K|E_i| direct {direct:.10g} vs structure {formula:.10g} '
              f'(rel {abs(direct-formula)/direct:.1e})')
    # (N3) face of Pi K at e_i
    for i in range(3):
        j, k = jk(i)
        def hF(x):
            s = 1e-4
            Ds = [(hPi(body, E[i] + t * x) - hPi(body, E[i])) / t for t in (s, s / 2, s / 4)]
            r1 = [2 * Ds[1] - Ds[0], 2 * Ds[2] - Ds[1]]
            return (4 * r1[1] - r1[0]) / 3
        errs = []
        for th in np.linspace(0.1, 2 * np.pi, 7):
            x = np.cos(th) * E[j] + np.sin(th) * E[k]
            sym = (hF(x) + hF(-x)) / 2
            pred = hG(body, i, x) + A[j] * abs(x[j]) + A[k] * abs(x[k])
            errs.append(abs(sym - pred) / pred)
        area_face = 16 * zeta[i] + 16 * (A[j] * nu(i, j) + A[k] * nu(i, k)) + 4 * A[j] * A[k]
        area_face_num = polygon_area_from_support(lambda x: (hF(x) + hF(-x)) / 2, E[j], E[k], N=120)
        print(f'(N3) i={i+1}: face of Pi K at e_i, support rel. error {max(errs):.1e}; area numeric {area_face_num:.8g} '
              f'vs A-formula {area_face:.8g} (rel {abs(area_face_num-area_face)/area_face:.1e})')
    return D


if __name__ == '__main__':
    import sys
    cube = Body([1e-9, 1e-9, 1e-9], [1e-9] * 3, [1e-9] * 3)
    print('sanity: cube, h_{Pi K}(e_1) =', hPi(cube, E[0]), '(expected 4); |Pi K|E_1| =',
          area_from_support(lambda x: hPi(cube, x), E[1], E[2], panels=8, nodes=8), '(expected 64)')
    for trial in range(2):
        r = rng.uniform(0.3, 1.5, 3); p = rng.uniform(0.2, 1.2, 3); q = rng.uniform(0.2, 1.2, 3)
        run_checks(Body(r, p, q), f'random body {trial+1}')
