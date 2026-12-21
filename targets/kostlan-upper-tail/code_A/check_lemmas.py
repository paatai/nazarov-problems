"""Numerical sanity checks (evidence only) for constructor_A.md, target kostlan-upper-tail.

(1) Lemma K: for c, c' in S^m, isometries O: R^m -> c^perp, O': R^m -> c'^perp, complex w, w' in C^m with |w|,|w'| <= rho,
    z = c + O w / sqrt(n), z' = c' + O' w' / sqrt(n), and n >= 100 rho^2:
        max(|z . conj(z')|^n, |z . z'|^n) <= exp(6 rho^2) * exp(-n delta^2 / 8),
    delta = projective angle between c and c'.  We report the largest observed ratio lhs/rhs (must be <= 1).
(2) Lemma N (N3): for y in R^m, a = 1 + |y|^2/n, the matrix
        M = [[a^2, a y^T], [a y, a I + (1 - 1/n) y y^T]]
    has smallest eigenvalue >= 1/(8 (1 + |y|)^2).  We report the smallest observed ratio lambda_min / bound (must be >= 1),
    and check that a^{n-2} M is the covariance of (P(y), grad P(y)) for P(w) = f(c + O w/sqrt n), computed exactly from the
    coefficient law (3.4) (m = 2).
(3) Edge zeros: E #(zeros of f on a great-circle arc of length 1/sqrt n) for m = 2 (Monte Carlo, 40000 samples), versus the
    exact Kac-Rice value 1/pi (the restriction to a great circle is stationary with covariance cos^n, so -r''(0) = n).
Run:  OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 check_lemmas.py > check_lemmas.out
"""
import math
import numpy as np

rng = np.random.default_rng(20261221)


def rand_sphere(m):
    v = rng.standard_normal(m + 1)
    return v / np.linalg.norm(v)


def isometry(c):
    """Columns: orthonormal basis of c^perp (random), as an (m+1) x m matrix."""
    m = len(c) - 1
    a = rng.standard_normal((m + 1, m))
    a -= np.outer(c, c @ a)
    q, _ = np.linalg.qr(a)
    return q[:, :m]


def proj_angle(c, cp):
    return math.acos(min(1.0, abs(float(c @ cp))))


def check_lemma_K(trials=200000):
    worst = 0.0
    worst_data = None
    for _ in range(trials):
        m = int(rng.integers(1, 5))
        rho = float(rng.choice([0.5, 1.0, 2.0, 3.0, 5.0]))
        n = int(math.ceil(100 * rho ** 2)) + int(rng.integers(0, 3000))
        c = rand_sphere(m)
        # bias towards small angles, where the bound is tight
        if rng.random() < 0.7:
            t = rng.exponential(3.0) / math.sqrt(n)
            d = rand_sphere(m)
            d -= (d @ c) * c
            d /= np.linalg.norm(d)
            cp = math.cos(t) * c + math.sin(t) * d
            if rng.random() < 0.5:
                cp = -cp
        else:
            cp = rand_sphere(m)
        O, Op = isometry(c), isometry(cp)
        w = rng.standard_normal(m) + 1j * rng.standard_normal(m)
        wp = rng.standard_normal(m) + 1j * rng.standard_normal(m)
        w *= rho * rng.random() ** (1 / (2 * m)) / np.linalg.norm(w)
        wp *= rho * rng.random() ** (1 / (2 * m)) / np.linalg.norm(wp)
        z = c + O @ w / math.sqrt(n)
        zp = cp + Op @ wp / math.sqrt(n)
        delta = proj_angle(c, cp)
        log_lhs = n * max(math.log(abs(z @ np.conj(zp))), math.log(abs(z @ zp)))
        log_rhs = 6 * rho ** 2 - n * delta ** 2 / 8
        r = math.exp(log_lhs - log_rhs)
        if r > worst:
            worst, worst_data = r, (m, rho, n, delta * math.sqrt(n))
    return worst, worst_data


def check_lambda_min(trials=100000):
    worst = float("inf")
    for _ in range(trials):
        m = int(rng.integers(1, 6))
        n = int(rng.integers(2, 5000))
        y = rng.standard_normal(m) * float(rng.choice([0.1, 1.0, 3.0, 10.0]))
        a = 1 + y @ y / n
        M = np.zeros((m + 1, m + 1))
        M[0, 0] = a * a
        M[0, 1:] = a * y
        M[1:, 0] = a * y
        M[1:, 1:] = a * np.eye(m) + (1 - 1 / n) * np.outer(y, y)
        lam = np.linalg.eigvalsh(M)[0]
        bound = 1 / (8 * (1 + np.linalg.norm(y)) ** 2)
        worst = min(worst, lam / bound)
    return worst


def kostlan_affine_coeffs(n, m=2):
    """Coefficients c_{n,beta}/sqrt(beta!) of P(w) = f(c + O w / sqrt n) in the basis w^beta, |beta| <= n (law of P)."""
    betas, coef = [], []
    for k in range(n + 1):
        lc = 0.5 * (math.lgamma(n + 1) - math.lgamma(n - k + 1) - k * math.log(n))
        for b1 in range(k + 1):
            b2 = k - b1
            betas.append((b1, b2))
            coef.append(math.exp(lc - 0.5 * (math.lgamma(b1 + 1) + math.lgamma(b2 + 1))))
    return np.array(betas), np.array(coef)


def check_covariance_exact(n=60):
    betas, coef = kostlan_affine_coeffs(n)
    y = np.array([0.7, -1.1])
    # P(y) and grad P(y) as linear functionals of xi
    mon = coef * y[0] ** betas[:, 0] * y[1] ** betas[:, 1]
    d1 = coef * np.where(betas[:, 0] > 0, betas[:, 0] * y[0] ** np.maximum(betas[:, 0] - 1, 0), 0) * y[1] ** betas[:, 1]
    d2 = coef * y[0] ** betas[:, 0] * np.where(betas[:, 1] > 0, betas[:, 1] * y[1] ** np.maximum(betas[:, 1] - 1, 0), 0)
    L = np.vstack([mon, d1, d2])
    exact_from_coeffs = L @ L.T
    a = 1 + y @ y / n
    M = np.zeros((3, 3))
    M[0, 0] = a * a
    M[0, 1:] = a * y
    M[1:, 0] = a * y
    M[1:, 1:] = a * np.eye(2) + (1 - 1 / n) * np.outer(y, y)
    formula = a ** (n - 2) * M
    return float(np.max(np.abs(exact_from_coeffs - formula)) / np.max(np.abs(formula)))


def edge_zero_mean(n=400, samples=40000, grid=2001):
    """Mean number of sign changes of f on a great-circle arc of length 1/sqrt(n) (m = 2; restriction to a great circle is
    a trigonometric polynomial with covariance cos(t - t')^n)."""
    # restriction of Kostlan to a great circle: g(t) = sum_k sqrt(binom(n,k)) xi_k cos^{n-k} t sin^k t
    t = np.linspace(-0.5 / math.sqrt(n), 0.5 / math.sqrt(n), grid)
    k = np.arange(n + 1)
    lb = 0.5 * np.array([math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) for j in k])
    ct, st = np.cos(t), np.sin(t)
    # basis matrix (grid x (n+1)), computed in logs for stability (cos t > 0 on the arc)
    with np.errstate(divide="ignore"):
        logb = lb[None, :] + (n - k)[None, :] * np.log(ct)[:, None] + k[None, :] * np.log(np.abs(st) + 1e-300)[:, None]
    sign = np.where((k[None, :] % 2 == 1) & (st[:, None] < 0), -1.0, 1.0)
    B = sign * np.exp(logb)
    total = 0
    for _ in range(samples // 200):
        xi = rng.standard_normal((n + 1, 200))
        vals = B @ xi
        total += int(np.sum(np.signbit(vals[1:]) != np.signbit(vals[:-1])))
    return total / (200 * (samples // 200))


if __name__ == "__main__":
    w, data = check_lemma_K()
    print(f"(1) Lemma K: max ratio lhs/rhs over 2e5 random trials = {w:.4f} (must be <= 1); worst at (m, rho, n, sqrt(n)*delta) = "
          f"({data[0]}, {data[1]}, {data[2]}, {data[3]:.3f})")
    lam = check_lambda_min()
    print(f"(2) Lemma N3: min ratio lambda_min(M) / (1/(8(1+|y|)^2)) over 1e5 random (m, n, y) = {lam:.4f} (must be >= 1)")
    err = check_covariance_exact()
    print(f"    covariance of (P(y), grad P(y)) from the coefficient law vs a^(n-2) M: relative max error = {err:.2e} (n = 60, m = 2)")
    mean = edge_zero_mean()
    print(f"(3) mean number of zeros of f_n (n = 400, m = 2) on a great-circle arc of length 1/sqrt(n), 40000 samples: {mean:.4f} "
          f"(exact Kac-Rice value 1/pi = {1/math.pi:.4f}; Monte Carlo standard error about 0.0024)")
    print("DONE-0")
