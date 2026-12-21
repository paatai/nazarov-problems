"""Hostile-audit numerics (evidence only) for constructor_A.md, target kostlan-upper-tail: the FULL joint covariance of (N3).

(N3) (constructor_A.md, section 5): for charts (c_j, O_j), j in S, with pairwise projective angles >= D_N/sqrt(n), and real y_j, |y_j| <= rho,
the Gaussian vector (P_j(y_j), grad P_j(y_j))_{j in S}, P_j(w) = f(c_j + O_j w/sqrt n), has covariance with smallest eigenvalue >= lambda_0/2,
lambda_0 = 1/(8(1+rho)^2).  The proof bounds each off-diagonal entry by exp(6(rho+sqrt m)^2) exp(-n delta_jk^2/8) (Lemma K + Cauchy).

Exact covariance: E P_j(w) P_k(w') = (z_j(w) . z_k(w'))^n, z_j(w) = c_j + O_j w/sqrt n (real w here), so with s = z_j . z_k,
  E P_j P_k                 = s^n
  E d_i P_j  P_k            = s^(n-1) sqrt(n) (O_j e_i . z_k)
  E P_j  d_l P_k            = s^(n-1) sqrt(n) (z_j . O_k e_l)
  E d_i P_j  d_l P_k        = (n-1) s^(n-2) (O_j e_i . z_k)(z_j . O_k e_l) + s^(n-1) (O_j e_i . O_k e_l).
We compute: lambda_min of the full matrix (claimed >= lambda_0/2 once D >= D_N), the smallest D for which this holds in the trials,
the diagonal-block bound (lambda_min >= lambda_0, any D), and the worst ratio |off-diagonal entry| / (exp(6(rho+sqrt m)^2) exp(-n delta^2/8))
(claimed <= 1 for every D when n >= 100(rho+sqrt m)^2).  Configurations: 2, 3 or 6 charts, centres on a great circle or a triangle,
random isometries, y_j random or adversarial (pointing at the neighbouring centre, |y_j| = rho).

Run:  OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 n3_joint.py > n3_joint.out
"""
import math
import numpy as np

rng = np.random.default_rng(1221)


def rand_isometry(c):
    m = len(c) - 1
    a = rng.standard_normal((m + 1, m))
    a -= np.outer(c, c @ a)
    q, _ = np.linalg.qr(a)
    return q[:, :m]


def cov_matrix(cs, Os, ys, n):
    S = len(cs)
    m = len(cs[0]) - 1
    k = m + 1
    M = np.zeros((S * k, S * k))
    sq = math.sqrt(n)
    zs = [cs[j] + Os[j] @ ys[j] / sq for j in range(S)]
    for j in range(S):
        for l in range(S):
            s = float(zs[j] @ zs[l])
            a = np.array([float(Os[j][:, i] @ zs[l]) for i in range(m)])
            b = np.array([float(zs[j] @ Os[l][:, i]) for i in range(m)])
            G = Os[j].T @ Os[l]
            blk = np.zeros((k, k))
            blk[0, 0] = s ** n
            blk[1:, 0] = s ** (n - 1) * sq * a
            blk[0, 1:] = s ** (n - 1) * sq * b
            blk[1:, 1:] = (n - 1) * s ** (n - 2) * np.outer(a, b) + s ** (n - 1) * G
            M[j * k:(j + 1) * k, l * k:(l + 1) * k] = blk
    return M


def proj_angle(x, y):
    return math.acos(min(1.0, abs(float(x @ y))))


def centres(m, S, D, n, shape):
    e = np.eye(m + 1)
    t = D / math.sqrt(n)
    if shape == "line":
        return [math.cos(j * t) * e[0] + math.sin(j * t) * e[1] for j in range(S)]
    # triangle (S = 3) with side angle t
    c0 = e[0]
    c1 = math.cos(t) * e[0] + math.sin(t) * e[1]
    v = math.cos(t / 2) * e[0] + math.sin(t / 2) * e[1]
    h = t * math.sqrt(3) / 2
    c2 = math.cos(h) * v + math.sin(h) * e[2]
    return [c0, c1, c2 / np.linalg.norm(c2)]


def main():
    print("(N3) full joint covariance; lambda0 = 1/(8(1+rho)^2).")
    print("columns: m rho n shape S D | min lambda_min (trials) | lambda0/2 | holds? | worst off-diag ratio (<=1 claimed) | min diag-block lambda_min / lambda0")
    summary = []
    for m in (2, 3):
        for rho in (1.0, 2.0):
            nthr = int(math.ceil(100 * (rho + math.sqrt(m)) ** 2))
            for n in (nthr, 4 * nthr):
                lam0 = 1.0 / (8 * (1 + rho) ** 2)
                for shape, S in (("line", 2), ("line", 6), ("tri", 3)):
                    first_ok = None
                    for D in (0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0, 12.0):
                        lmin, worst_off, diag_ratio = np.inf, 0.0, np.inf
                        for trial in range(60):
                            cs = centres(m, S, D, n, shape)
                            Os = [rand_isometry(c) for c in cs]
                            ys = []
                            for j in range(S):
                                if trial % 2 == 0:
                                    v = rng.standard_normal(m)
                                    v *= rho * rng.random() ** (1.0 / m) / np.linalg.norm(v)
                                else:
                                    # adversarial: |y_j| = rho, pointing (in the chart) towards the next centre
                                    nb = cs[(j + 1) % S] if j + 1 < S else cs[j - 1]
                                    v = Os[j].T @ nb
                                    v = rho * v / (np.linalg.norm(v) + 1e-300)
                                ys.append(v)
                            M = cov_matrix(cs, Os, ys, n)
                            ev = np.linalg.eigvalsh((M + M.T) / 2)
                            lmin = min(lmin, ev[0])
                            k = m + 1
                            for j in range(S):
                                bj = M[j * k:(j + 1) * k, j * k:(j + 1) * k]
                                diag_ratio = min(diag_ratio, np.linalg.eigvalsh((bj + bj.T) / 2)[0] / lam0)
                                for l in range(S):
                                    if l == j:
                                        continue
                                    dl = proj_angle(cs[j], cs[l])
                                    bound = math.exp(6 * (rho + math.sqrt(m)) ** 2 - n * dl * dl / 8)
                                    worst_off = max(worst_off, np.abs(M[j * k:(j + 1) * k, l * k:(l + 1) * k]).max() / bound)
                        ok = lmin >= lam0 / 2
                        if ok and first_ok is None:
                            first_ok = D
                        if not ok:
                            first_ok = None
                        print(f"{m} {rho:3.1f} {n:6d} {shape:4s} {S} {D:5.1f} | {lmin:10.4e} | {lam0 / 2:.4e} | {str(ok):5s} | {worst_off:9.3e} | {diag_ratio:8.3f}")
                    summary.append((m, rho, n, shape, S, first_ok))
    print()
    print("Smallest tested D from which lambda_min >= lambda0/2 held for all larger tested D (None = never in the grid):")
    for row in summary:
        print("  m=%d rho=%.1f n=%d %s S=%d: D >= %s" % row)


if __name__ == "__main__":
    main()
