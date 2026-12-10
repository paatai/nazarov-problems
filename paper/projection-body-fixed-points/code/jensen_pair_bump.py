"""A genuinely feasible nonconstant 'Jensen pair' (replacement for the example of Section 7.4).

Constraints (zonal, t = v3^2 in [0,1], X ~ arcsine law on [0,1]):
   (i)  l(t) >= 2 E l((1-t) X),      (ii)  exp(l(t)/2) <= E exp(l((1-t) X)).
Construction:
  * left part  L(t) = -B + (H + B) beta(t / w)  (smooth step: tall narrow bump at t = 0);
  * right part for t = 1 - sigma, sigma in [0, 1/2]:  with m(sigma) = E L(sigma X),
    M(sigma) = log E exp(L(sigma X)) (only L on [0, 1/2] is involved),
        R(1 - sigma) = 2[(1 - eps) m(sigma) + eps M(sigma)],
    which lies in the admissible band [2m, 2M]; so (i), (ii) hold on [1/2, 1] by construction;
  * near t = 1/2 the right part is blended into L (L itself lies in the band there, checked);
  * remaining: (i), (ii) for t in [0, 1/2], which involve the whole profile -> checked numerically.
Everything is verified on fine grids with an independent quadrature (substitution x = sin^2 phi,
composite Gauss-Legendre in phi, refined near the endpoints where the bumps sit).
"""
import json
import os

import numpy as np
from numpy.polynomial.legendre import leggauss

HERE = os.path.dirname(os.path.abspath(__file__))
H, B, w, eps = 10.0, 5.0, 1e-3, 0.1


def beta(x):
    return 0.5 * (1 - np.tanh((x - 1.0) / 0.15))


def L(t):
    return -B + (H + B) * beta(np.asarray(t) / w)


def phi_rule(n_per=64):
    """composite Gauss-Legendre on [0, pi/2] in phi, graded towards both ends."""
    edges = np.concatenate([np.geomspace(1e-6, 0.3, 40), np.linspace(0.3, np.pi / 2 - 0.3, 30)[1:-1],
                            np.pi / 2 - np.geomspace(0.3, 1e-6, 40)])
    edges = np.concatenate([[0.0], edges, [np.pi / 2]])
    xg, wg = leggauss(n_per)
    P, Wt = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        P.append(0.5 * (b - a) * xg + 0.5 * (a + b)); Wt.append(0.5 * (b - a) * wg)
    P, Wt = np.concatenate(P), np.concatenate(Wt)
    return P, Wt * (2 / np.pi)                    # arcsine law: phi uniform on [0, pi/2]


PHI, WPHI = phi_rule()
S2 = np.sin(PHI) ** 2


def E_of(f, sigma):
    sigma = np.atleast_1d(sigma)
    return (f(sigma[:, None] * S2[None, :]) * WPHI[None, :]).sum(axis=1)


# right part on a fine sigma-grid, then interpolation
SIG = np.unique(np.concatenate([np.geomspace(1e-9, 0.5, 6000), np.linspace(0, 0.5, 4001)]))
m_s = E_of(L, SIG)
M_s = np.log(E_of(lambda x: np.exp(L(x)), SIG))
R_band = 2 * ((1 - eps) * m_s + eps * M_s)
chi = np.clip((SIG - 0.40) / 0.08, 0, 1)                # 0 for sigma < 0.40, 1 for sigma > 0.48
chi = chi * chi * (3 - 2 * chi)
R_s = (1 - chi) * R_band + chi * L(1 - SIG)


def ell(t):
    t = np.asarray(t, dtype=float)
    out = np.empty_like(t)
    left = t <= 0.5
    out[left] = L(t[left])
    sig = 1 - t[~left]
    out[~left] = np.interp(sig, SIG, R_s)
    return out


def check(N=20001):
    t = np.unique(np.concatenate([np.linspace(0, 1, N), np.geomspace(1e-7, 0.02, 3000),
                                  1 - np.geomspace(1e-7, 0.02, 3000)]))
    Ei = E_of(ell, 1 - t)
    Eii = E_of(lambda x: np.exp(ell(x)), 1 - t)
    lt = ell(t)
    ci = lt - 2 * Ei
    cii = Eii - np.exp(lt / 2)
    rel_ii = cii / np.exp(lt / 2)
    band_ok = bool(np.all(L(1 - SIG[SIG > 0.40]) >= 2 * m_s[SIG > 0.40]) and
                   np.all(L(1 - SIG[SIG > 0.40]) <= 2 * M_s[SIG > 0.40]))
    left = t <= 0.5
    return {"H": H, "B": B, "w": w, "eps": eps, "grid_points": int(t.size),
            "oscillation": float(lt.max() - lt.min()), "l(0)": float(lt[0]), "l(1)": float(lt[-1]),
            "min_i_on_[0,1/2]": float(ci[left].min()), "min_rel_ii_on_[0,1/2]": float(rel_ii[left].min()),
            "min_i_on_(1/2,1]": float(ci[~left].min()), "min_rel_ii_on_(1/2,1]": float(rel_ii[~left].min()),
            "argmin_i": float(t[np.argmin(ci)]), "argmin_rel_ii": float(t[np.argmin(rel_ii)]),
            "L_in_band_on_blend_region": band_ok,
            "continuity_jump_at_1/2": float(abs(L(0.5) - np.interp(0.5, SIG, R_s)))}


if __name__ == "__main__":
    res = {"coarse": check(5001), "fine": check(40001)}
    with open(os.path.join(HERE, "jensen_pair_bump.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))
