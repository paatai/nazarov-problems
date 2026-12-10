"""R5: numerical check of the structure of Pi K for type (P_n), n >= 4, and of the line-part readings.

K = Z + C_0 + sum_i D_i + s_0 [-e_3,e_3] + sum_i s_i [-p_i,p_i],  p_i in E_3 = e_3^perp (unit, pairwise independent),
C_0 ellipse in E_3, D_i ellipse in span(e_3, p_i), Z ellipsoid.  n_i := e_3 x p_i (pole of the circle m_i = span(e_3,p_i)).
Predicted (derivation in the report):
  Pi K = W + G_0 + sum_i G_i + A_0 [-e_3,e_3] + sum_i A_i [-n_i,n_i],
  G_0 = 4 s_0 J_3 (Z|E_3 + C_0),  G_i = 4 s_i J_{p_i} ((Z + sum_{l != i} D_l) | p_i^perp)   (note: the OTHER D_l enter),
  A_0 = |C_0 + sum s_i I_{p_i}|,  A_i = |D_i + s_0 I_{e_3} + s_i I_{p_i}|,
  W = Pi Z + 2 Pi(Z,C_0) + 2 sum Pi(Z,D_i) + 2 sum Pi(C_0,D_i) + 2 sum_{i<l} Pi(D_i,D_l).
Line readings (identities BEFORE imposing Pi^2 K = cK), with mu_m := |(Z + sum_{l != m} D_l) | span(e_3, n_m)|,
delta_il := |det(p_i,p_l)|, b_i := |D_i|, z_v := h_Z(v), H_0 := h_K(e_3), H_i := h_K(n_i):
  (L0,m)  h_{W|E_3 + G_0}(p_m) - 4 H_0 h_{C_0}(n_m) = mu_m - sum_{i!=m} delta_im b_i + 4 h_{D_m}(e_3)(z_{n_m} + sum_{i!=m} delta_im h_{D_i}(p_i)) + 4 s_0 z_{n_m}
  (Li,e3) h_{(W + sum_{l!=i} G_l)|n_i^perp}(e_3) - 4 H_i h_{D_i}(p_i) = d_0 + 4 sum_{l!=i} h_{D_l}(p_l)(z_{n_l} + h_{C_0}(n_l))
            + 4 sum_{l<m, l,m != i} delta_lm h_{D_l}(p_l) h_{D_m}(p_m) + 4 sum_{l != i} s_l (z_{n_l} + sum_{m != l,i} delta_lm h_{D_m}(p_m))
  (Li,pi) h_{(W + sum_{l!=i} G_l)|n_i^perp}(p_i) - 4 H_i h_{D_i}(e_3) = mu_i - sum_{l!=i} delta_il b_l
            + 4 h_{C_0}(n_i)(z_3 + sum_{l!=i} h_{D_l}(e_3)) + 4 sum_{l != i} s_l delta_il (z_3 + sum_{m != l,i} h_{D_m}(e_3))
"""
import numpy as np
from numerics_P3 import proj_summands, area_sum, area_ell, mixed_ell

E = np.eye(3)
rng = np.random.default_rng(5)


def ellipse_in_plane(f1, f2, s1, s2):
    return s1**2 * np.outer(f1, f1) + s2**2 * np.outer(f2, f2)


def hE(M, u):
    return np.sqrt(max(u @ M @ u, 0.0))


def area_proj(ells, segs, u):
    e, s = proj_summands(ells, segs, u)
    return np.linalg.norm(u) * area_sum(e, s)


def run(n):
    m1 = n - 1
    ang = np.sort(rng.uniform(0, np.pi, m1))
    p = [np.array([np.cos(t), np.sin(t), 0.0]) for t in ang]
    nn = [np.cross(E[2], pi) for pi in p]
    rZ = rng.uniform(0.4, 1.4, 3)
    MZ = np.diag(rZ**2)
    th0 = rng.uniform(0, np.pi)
    MC0 = ellipse_in_plane(np.array([np.cos(th0), np.sin(th0), 0]), np.array([-np.sin(th0), np.cos(th0), 0]),
                           *rng.uniform(0.3, 1.2, 2))
    MD = [ellipse_in_plane(E[2], p[i], *rng.uniform(0.3, 1.2, 2)) for i in range(m1)]
    s0 = rng.uniform(0.5, 2.0)
    s = rng.uniform(0.5, 2.0, m1)
    ells = [MZ, MC0] + MD
    segs = [s0 * E[2]] + [s[i] * p[i] for i in range(m1)]
    delta = np.array([[abs(np.cross(p[i], p[l])[2]) for l in range(m1)] for i in range(m1)])
    a0 = area_ell(np.array([[MC0[0, 0], MC0[0, 1]], [MC0[1, 0], MC0[1, 1]]]))
    b = [np.pi * np.sqrt(MD[i][2, 2]) * np.sqrt(p[i] @ MD[i] @ p[i]) for i in range(m1)]
    # atoms
    A0 = area_proj([MC0], [s[i] * p[i] for i in range(m1)], E[2])
    Ai = [area_proj([MD[i]], [s0 * E[2], s[i] * p[i]], nn[i]) for i in range(m1)]

    def hW(u):
        return area_proj(ells, [], u) - a0 * abs(u[2]) - sum(b[i] * abs(u @ nn[i]) for i in range(m1))

    def hG0(u):
        x = np.cross(E[2], u)
        return 4 * s0 * (hE(MZ, x) + hE(MC0, x))

    def hGi(i, u, skip=None):
        x = np.cross(p[i], u)
        return 4 * s[i] * (hE(MZ, x) + sum(hE(MD[l], x) for l in range(m1) if l != i and l != skip))

    def pred(u):
        return (hW(u) + hG0(u) + sum(hGi(i, u) for i in range(m1)) + A0 * abs(u[2])
                + sum(Ai[i] * abs(u @ nn[i]) for i in range(m1)))

    err = 0.0
    for _ in range(30):
        u = rng.normal(size=3); u /= np.linalg.norm(u)
        err = max(err, abs(area_proj(ells, segs, u) - pred(u)) / area_proj(ells, segs, u))
    print(f'n={n}: (R1 analogue) max rel. error of the decomposition of Pi K over 30 directions: {err:.2e}')
    # data
    hK = lambda u: sum(hE(M, u) for M in ells) + sum(abs(u @ y) for y in segs)
    z3 = hE(MZ, E[2]); zn = [hE(MZ, v) for v in nn]
    hC0n = [hE(MC0, v) for v in nn]
    hDe3 = [hE(MD[i], E[2]) for i in range(m1)]
    hDp = [hE(MD[i], p[i]) for i in range(m1)]
    H0 = hK(E[2]); Hn = [hK(v) for v in nn]
    mu = [area_proj([MZ] + [MD[l] for l in range(m1) if l != m], [], p[m]) for m in range(m1)]
    zeta0 = area_proj([MZ, MC0], [], E[2]); d0 = zeta0 - a0
    e_L0, e_Le3, e_Lp = 0.0, 0.0, 0.0
    for m in range(m1):
        lhs = hW(p[m]) + hG0(p[m]) - 4 * H0 * hC0n[m]
        rhs = (mu[m] - sum(delta[i, m] * b[i] for i in range(m1) if i != m)
               + 4 * hDe3[m] * (zn[m] + sum(delta[i, m] * hDp[i] for i in range(m1) if i != m)) + 4 * s0 * zn[m])
        e_L0 = max(e_L0, abs(lhs - rhs) / abs(lhs))
    for i in range(m1):
        hQ = lambda u: hW(u) + sum(hGi(l, u) for l in range(m1) if l != i)
        lhs = hQ(E[2]) - 4 * Hn[i] * hDp[i]
        rhs = (d0 + 4 * sum(hDp[l] * (zn[l] + hC0n[l]) for l in range(m1) if l != i)
               + 4 * sum(delta[l, mm] * hDp[l] * hDp[mm] for l in range(m1) for mm in range(l + 1, m1) if i not in (l, mm))
               + 4 * sum(s[l] * (zn[l] + sum(delta[l, mm] * hDp[mm] for mm in range(m1) if mm not in (l, i)))
                         for l in range(m1) if l != i))
        e_Le3 = max(e_Le3, abs(lhs - rhs) / abs(lhs))
        lhs = hQ(p[i]) - 4 * Hn[i] * hDe3[i]
        rhs = (mu[i] - sum(delta[i, l] * b[l] for l in range(m1) if l != i)
               + 4 * hC0n[i] * (z3 + sum(hDe3[l] for l in range(m1) if l != i))
               + 4 * sum(s[l] * delta[i, l] * (z3 + sum(hDe3[mm] for mm in range(m1) if mm not in (l, i)))
                         for l in range(m1) if l != i))
        e_Lp = max(e_Lp, abs(lhs - rhs) / abs(lhs))
    print(f'      line readings: (L0,p_m) max rel err {e_L0:.1e}; (L_i,e3) {e_Le3:.1e}; (L_i,p_i) {e_Lp:.1e}')
    # the D_i-terms of (W + sum_{l != i} G_l)|n_i^perp equal 4 H_i J_{n_i} D_i (projection lemma), checked at random u in n_i^perp
    e_proj = 0.0
    for i in range(m1):
        for _ in range(5):
            t = rng.uniform(0, 2 * np.pi)
            u = np.cos(t) * E[2] + np.sin(t) * p[i]
            with_Di = hW(u) + sum(hGi(l, u) for l in range(m1) if l != i)
            ells_wo = [MZ, MC0] + [MD[l] for l in range(m1) if l != i]
            hW_wo = area_proj(ells_wo, [], u) - a0 * abs(u[2]) - sum(b[l] * abs(u @ nn[l]) for l in range(m1) if l != i)
            wo_Di = hW_wo + sum(hGi(l, u, skip=i) for l in range(m1) if l != i)
            x = np.cross(nn[i], u)
            e_proj = max(e_proj, abs(with_Di - wo_Di - 4 * Hn[i] * hE(MD[i], x)) / with_Di)
    print(f'      projection lemma on n_i^perp (D_i-terms = 4 H_i J D_i): max rel err {e_proj:.1e}')


if __name__ == '__main__':
    for n in (4, 5, 6):
        run(n)
