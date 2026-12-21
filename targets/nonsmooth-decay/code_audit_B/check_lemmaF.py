"""Hostile-audit check of Lemma F (constructor_B.md, section 4.1). Evidence only, not proof.

m(w) = (i w A + I - P0)^{-1},  A self-adjoint,  ||P0|| <= g < 1.
Claimed:  ||m|| <= 1/(1-g),  ||w m'|| <= 2/(1-g)^2,  ||w^2 m''|| <= 8/(1-g)^3.

Since m depends on (w, A) only through B = w A, the three quantities are
    f0 = ||m||,   f1 = ||m (iB) m||,   f2 = 2 ||m (iB) m (iB) m||,   m = (iB + I - P0)^{-1},
and one may take B real diagonal (conjugate by the orthogonal matrix diagonalising A; P0 changes but keeps its norm).

(a) random tests: random symmetric A (indefinite, with zero eigenvalues and eigenvalues spread over many scales,
    NOT diagonal in the basis of P0), random non-normal P0 (Gaussian, nilpotent, Jordan-like, rank one, complex), on
    dense frequency grids;
(b) adversarial search: maximise f1 (1-g)^2/2 and f2 (1-g)^3/8 and f0 (1-g) over (B diagonal, P0) in small
    dimensions with Nelder-Mead from random starts (P0 = g M/||M||, M real or complex);
(c) identities  i w A m = I - (I - P0) m  and  m i w A = I - m (I - P0)  (round-off level).

Run: nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 python3 check_lemmaF.py
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(1221)


def opn(M):
    return np.linalg.norm(M, 2)


def quantities(B, P0):
    n = B.shape[0]
    I = np.eye(n)
    m = np.linalg.inv(1j * B + I - P0)
    iB = 1j * B
    f0 = opn(m)
    f1 = opn(m @ iB @ m)
    f2 = 2 * opn(m @ iB @ m @ iB @ m)
    return f0, f1, f2


def ratios(B, P0, g):
    f0, f1, f2 = quantities(B, P0)
    return f0 * (1 - g), f1 * (1 - g) ** 2 / 2, f2 * (1 - g) ** 3 / 8


def random_A(n):
    Q, _ = np.linalg.qr(rng.standard_normal((n, n)))
    ev = rng.choice([-1, 1], n) * 10.0 ** rng.uniform(-6, 1, n)
    ev[rng.random(n) < 0.15] = 0.0  # some kernel
    return Q @ np.diag(ev) @ Q.T


def random_P0(n, g, kind):
    if kind == "gauss":
        M = rng.standard_normal((n, n))
    elif kind == "nilpotent":
        M = np.triu(rng.standard_normal((n, n)), 1) * 10.0 ** rng.uniform(-1, 2)
    elif kind == "jordan":
        M = np.diag(rng.uniform(-1, 1, n)) + np.diag(rng.uniform(1, 30, n - 1), 1)
    elif kind == "rank1":
        M = np.outer(rng.standard_normal(n), rng.standard_normal(n))
    elif kind == "complex":
        M = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    elif kind == "near_id":
        M = np.eye(n) + 0.3 * rng.standard_normal((n, n))
    else:
        raise ValueError(kind)
    return g * M / opn(M)


def part_a():
    print("(a) random tests: max over samples and frequencies of the ratios to the claimed bounds")
    kinds = ["gauss", "nilpotent", "jordan", "rank1", "complex", "near_id"]
    for g in (0.25, 0.5, 0.9, 0.99):
        worst = np.zeros(3)
        for trial in range(120):
            n = int(rng.integers(2, 25))
            A = random_A(n)
            P0 = random_P0(n, g, kinds[trial % len(kinds)])
            ws = np.concatenate([-np.geomspace(1e-4, 1e8, 150), [0.0], np.geomspace(1e-4, 1e8, 150)])
            for w in ws:
                r = ratios(w * A, P0, g)
                worst = np.maximum(worst, r)
        print(f"  g={g:5.2f}:  ||m||(1-g) <= {worst[0]:.4f}   ||w m'||(1-g)^2/2 <= {worst[1]:.4f}"
              f"   ||w^2 m''||(1-g)^3/8 <= {worst[2]:.4f}", flush=True)


def unpack(z, n, g, cplx):
    b = z[:n]
    k = n * n
    M = z[n:n + k].reshape(n, n)
    if cplx:
        M = M + 1j * z[n + k:n + 2 * k].reshape(n, n)
    nm = opn(M)
    if nm == 0:
        nm = 1.0
    return np.diag(b), g * M / nm


def part_b():
    print("(b) adversarial search (Nelder-Mead, random restarts): sup of each ratio found", flush=True)
    for g in (0.25, 0.5, 0.9):
        best = np.zeros(3)
        for which in range(3):
            for n in (1, 2, 3):
                for cplx in (False, True):
                    dim = n + n * n * (2 if cplx else 1)
                    for rs in range(4):
                        z0 = rng.standard_normal(dim) * rng.choice([0.3, 1.0, 3.0])

                        def obj(z):
                            B, P0 = unpack(z, n, g, cplx)
                            try:
                                return -ratios(B, P0, g)[which]
                            except np.linalg.LinAlgError:
                                return 0.0

                        res = minimize(obj, z0, method="Nelder-Mead",
                                       options={"maxiter": 400 * dim, "xatol": 1e-8, "fatol": 1e-10})
                        best[which] = max(best[which], -res.fun)
        print(f"  g={g:4.2f}:  ||m||(1-g) -> {best[0]:.4f}   ||w m'||(1-g)^2/2 -> {best[1]:.4f}"
              f"   ||w^2 m''||(1-g)^3/8 -> {best[2]:.4f}", flush=True)
    print("  (scalar case A=1, P0=g: sup|w m'| = 1/(2(1-g)), ratio (1-g)/4; sup|m|(1-g) = 1 at w=0, P0=g I)")


def part_c():
    print("(c) identities i w A m = I-(I-P0)m and m i w A = I-m(I-P0): max residual")
    res = 0.0
    for _ in range(200):
        n = int(rng.integers(2, 15))
        A = random_A(n)
        P0 = random_P0(n, 0.9, "gauss")
        w = rng.choice([-1, 1]) * 10.0 ** rng.uniform(-3, 6)
        I = np.eye(n)
        m = np.linalg.inv(1j * w * A + I - P0)
        r1 = opn(1j * w * A @ m - (I - (I - P0) @ m))
        r2 = opn(m @ (1j * w * A) - (I - m @ (I - P0)))
        res = max(res, r1 / max(1.0, opn(1j * w * A @ m)), r2 / max(1.0, opn(m @ (1j * w * A))))
    print(f"  relative residual <= {res:.2e}")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
