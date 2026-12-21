"""Numerical sanity checks for Lemma F and the kernel bound (constructor_B.md, sections 4.1-4.2).

Evidence only, not proof.

(a) Mikhlin bounds of the frozen symbol m(w) = (i w A + I - P0)^{-1}:
      sup ||m|| <= 1/(1-g),  sup ||w m'|| <= 2/(1-g)^2,  sup ||w^2 m''|| <= 8/(1-g)^3,
    for A = diag(2^{-n}) (and an indefinite variant) and several non-normal P0 with ||P0|| = g
    that do not commute with A, plus a crude random search for the worst P0.
(b) Kernel of T_m for A = diag(2^{-n}) > 0:  K(t) = A^{-1/2} exp(-t C) A^{-1/2} 1_{t>0},
    C = A^{-1/2}(I-P0)A^{-1/2} (accretive).  We check that sup_t t||K(t)|| and sup_t t^2||K'(t)||
    stay bounded as the number of modes N grows (dimension independence), as the C^2 Mikhlin
    condition predicts.
Run with: nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 python3 check_frozen_symbol.py
"""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(20261221)


def opnorm(M):
    return np.linalg.norm(M, 2)


def scaled(M, g):
    return g * M / opnorm(M)


def couplings(N, g):
    """Non-normal couplings with ||P0|| = g that do not commute with A = diag(2^{-n})."""
    out = {}
    G = rng.standard_normal((N, N))
    out["gaussian"] = scaled(G, g)
    S = np.diag(np.ones(N - 1), -1)          # e_n -> e_{n+1}: pushes low modes to high modes
    out["down-shift"] = scaled(S, g)
    out["up-shift"] = scaled(S.T, g)
    u = np.zeros(N); u[0] = 1.0              # rank one: clock mode -> top modes
    v = np.ones(N) / np.sqrt(N)
    out["rank-one low->all"] = scaled(np.outer(v, u), g)
    out["rank-one all->low"] = scaled(np.outer(u, v), g)
    T = np.triu(rng.standard_normal((N, N)), 1)  # nilpotent, strongly non-normal
    out["nilpotent"] = scaled(T, g)
    return out


def symbol_sups(A, P0, omegas):
    N = A.shape[0]
    I = np.eye(N)
    s0 = s1 = s2 = 0.0
    iA = 1j * A
    for w in omegas:
        m = np.linalg.inv(1j * w * A + I - P0)
        m1 = -m @ iA @ m
        m2 = 2 * m @ iA @ m @ iA @ m
        s0 = max(s0, opnorm(m))
        s1 = max(s1, abs(w) * opnorm(m1))
        s2 = max(s2, w * w * opnorm(m2))
    return s0, s1, s2


def part_a():
    print("(a) Mikhlin bounds of m(w) = (i w A + I - P0)^{-1}")
    for N in (12, 24, 40):
        A_pos = np.diag(2.0 ** -np.arange(N))
        A_ind = np.diag(((-1.0) ** np.arange(N)) * 2.0 ** -np.arange(N))
        wmax = 2.0 ** (N + 4)
        omegas = np.concatenate([-np.geomspace(1e-3, wmax, 400), np.geomspace(1e-3, wmax, 400)])
        for g in (0.25, 0.5, 0.9):
            b0, b1, b2 = 1 / (1 - g), 2 / (1 - g) ** 2, 8 / (1 - g) ** 3
            worst = [0.0, 0.0, 0.0]
            for name, P0 in couplings(N, g).items():
                for Aname, A in (("A>0", A_pos), ("A indef", A_ind)):
                    s = symbol_sups(A, P0, omegas)
                    worst = [max(worst[k], s[k] / (b0, b1, b2)[k]) for k in range(3)]
            print(f"  N={N:2d} g={g:4.2f}: max ratio to bound  ||m||: {worst[0]:.3f}"
                  f"   ||w m'||: {worst[1]:.3f}   ||w^2 m''||: {worst[2]:.3f}")
    # crude random search for a bad P0 (small N, ratios of ||w m'|| to the bound)
    print("  random search (N=10, A=diag(2^-n), 300 sparse random real P0, g=0.9):")
    N, g = 10, 0.9
    A = np.diag(2.0 ** -np.arange(N))
    omegas = np.concatenate([-np.geomspace(1e-2, 2.0 ** (N + 3), 160), np.geomspace(1e-2, 2.0 ** (N + 3), 160)])
    best = 0.0
    for _ in range(300):
        M = rng.standard_normal((N, N)) * (rng.random((N, N)) < rng.random())
        if opnorm(M) == 0:
            continue
        s = symbol_sups(A, scaled(M, g), omegas)
        best = max(best, s[1] / (2 / (1 - g) ** 2))
    print(f"    max ||w m'|| / bound = {best:.3f}")


def kernel_sups(N, P0, ts):
    a = 2.0 ** -np.arange(N)
    Ais = np.diag(a ** -0.5)
    C = Ais @ (np.eye(N) - P0) @ Ais
    k0 = k1 = 0.0
    for t in ts:
        E = expm(-t * C)
        K = Ais @ E @ Ais
        Kp = -Ais @ C @ E @ Ais
        k0 = max(k0, t * opnorm(K))
        k1 = max(k1, t * t * opnorm(Kp))
    return k0, k1


def part_b():
    print("(b) kernel K(t) = A^{-1/2} exp(-tC) A^{-1/2}, A = diag(2^{-n}) > 0: sup_t t||K(t)||, sup_t t^2||K'(t)||")
    print("    (P0 = 0 gives sup t||K|| -> 1/e = 0.368 and sup t^2||K'|| -> 4/e^2 = 0.541)")
    for g in (0.25, 0.9):
        for N in (10, 20, 30, 40):
            ts = np.geomspace(2.0 ** (-N - 4), 50.0, 360)
            row = []
            for name, P0 in couplings(N, g).items():
                row.append((name, *kernel_sups(N, P0, ts)))
            k0 = max(r[1] for r in row)
            k1 = max(r[2] for r in row)
            arg0 = max(row, key=lambda r: r[1])[0]
            print(f"  g={g:4.2f} N={N:2d}: max over couplings  t||K|| = {k0:.3f} ({arg0}),  t^2||K'|| = {k1:.3f}")


if __name__ == "__main__":
    part_a()
    part_b()
