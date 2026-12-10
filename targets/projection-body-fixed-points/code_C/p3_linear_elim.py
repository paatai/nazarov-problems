"""General (P_3), s_i = 1.  With c eliminated through (A_i) (c = F_i), the six (L_ij) are affine in
x = (d_1,d_2,d_3,z_1,z_2,z_3) once (a, w) are fixed.  Solve them, keep samples with d > 0, z > 0, and evaluate
   Dres_i = F_i z_i - RHS_D(i)   (sigma_i = F_i/(4 A_i))   and the consistency gaps F_i - F_j.
Question: is Dres_i < 0 for every i on the admissible set (as in the S_3-symmetric case)?
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OTH = {0: (1, 2), 1: (0, 2), 2: (0, 1)}


def build(a, w):
    A = np.zeros(3)
    for i in range(3):
        j, k = OTH[i]
        A[i] = a[i] + 4 * w[i, k] + 4 * w[i, j] + 4

    # kappa_i = alpha_i + sum_m beta_im x_m  (x = d0,d1,d2,z0,z1,z2)
    def kappa_coeffs(i):
        j, k = OTH[i]
        beta = np.zeros(6)
        alpha = 4 * a[i] / A[i]
        beta[i] += 4 / A[i]
        alpha += 4 * (A[j] * w[i, j] + A[k] * w[i, k]) / A[i]
        beta[3 + j] += 4 * A[j] / A[i]
        beta[3 + k] += 4 * A[k] / A[i]
        alpha += A[j] * A[k] / A[i]
        alpha -= 4 * (w[j, i] + w[k, i] + 1)
        beta[3 + i] -= 4
        return alpha, beta
    M = []
    rhs = []
    for i in range(3):
        al, be = kappa_coeffs(i)
        for j in OTH[i]:
            k = 3 - i - j
            row = be * w[i, j]
            const = al * w[i, j]
            row = row.copy()
            row[k] -= 1
            const -= 4 * w[j, i] * w[k, j]
            row[3 + j] -= 4 * w[j, i] + 4
            M.append(row)
            rhs.append(-const)
    return A, np.array(M), np.array(rhs)


def evaluate(a, w):
    A, M, rhs = build(a, w)
    try:
        x = np.linalg.solve(M, rhs)
    except np.linalg.LinAlgError:
        return None
    d = x[:3]
    z = x[3:]
    zeta = a + d
    nu = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            if i != j:
                nu[i, j] = z[j] + w[i, j]
    F = np.zeros(3)
    Dres = np.zeros(3)
    scale = np.zeros(3)
    for i in range(3):
        j, k = OTH[i]
        F[i] = 16 * zeta[i] + 16 * (A[j] * nu[i, j] + A[k] * nu[i, k]) + 4 * A[j] * A[k]
        sig = F[i] / (4 * A[i])
        rhsD = sig ** 2 * a[i] - 16 * zeta[i] + 16 * sig * (nu[k, i] * w[i, j] + nu[j, i] * w[i, k]) \
            + 64 * nu[k, i] * nu[j, i]
        Dres[i] = F[i] * z[i] - rhsD
        scale[i] = abs(F[i] * z[i]) + abs(rhsD) + 16 * abs(zeta[i])
    real = []
    for i in range(3):
        j, k = OTH[i]
        real.append(4 * w[i, j] * w[i, k] - a[i])
        real.append(4 * nu[i, j] * nu[i, k] - zeta[i])
        sig = F[i] / (4 * A[i])
        real.append(sig ** 2 * a[i] - 16 * zeta[i])
        real.append(4 * z[j] * z[k] + 4 * (z[j] * w[i, k] + z[k] * w[i, j]) - d[i])
    return dict(d=d, z=z, F=F, Dres=Dres, scale=scale, real=np.array(real), A=A)


def sample(rng, logscale):
    w = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            if i != j:
                w[i, j] = np.exp(rng.uniform(-logscale, logscale))
    a = np.array([rng.uniform(0.0, 1.0) * 4 * w[i, OTH[i][0]] * w[i, OTH[i][1]] for i in range(3)])
    return a, w


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    rng = np.random.default_rng(seed)
    stats = dict(n=n, admissible=0, realizable=0, any_Dres_pos=0, all_Dres_neg=0, max_min_ratio=-np.inf,
                 max_max_ratio=-np.inf, examples_pos=[])
    for t in range(n):
        a, w = sample(rng, 4.0)
        ev = evaluate(a, w)
        if ev is None:
            continue
        if np.any(ev["d"] <= 0) or np.any(ev["z"] <= 0):
            continue
        stats["admissible"] += 1
        r = ev["Dres"] / ev["scale"]
        if np.all(ev["real"] > 0):
            stats["realizable"] += 1
        if np.any(r > 0):
            stats["any_Dres_pos"] += 1
            if len(stats["examples_pos"]) < 5:
                stats["examples_pos"].append({"a": a.tolist(), "w": w.tolist(), "r": r.tolist(),
                                              "d": ev["d"].tolist(), "z": ev["z"].tolist(),
                                              "F": ev["F"].tolist(), "real_ok": bool(np.all(ev["real"] > 0))})
        else:
            stats["all_Dres_neg"] += 1
        stats["max_min_ratio"] = max(stats["max_min_ratio"], float(np.min(r)))
        stats["max_max_ratio"] = max(stats["max_max_ratio"], float(np.max(r)))
    print(json.dumps(stats, indent=1))
    with open(os.path.join(HERE, f"p3_linear_elim_seed{seed}.json"), "w") as fh:
        json.dump(stats, fh, indent=1)
