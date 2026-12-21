#!/usr/bin/env python3
"""[numerical; evidence only] Illustration of Proposition 5.8 of constructor_A.md for small N (the proof needs N >= 100).

For f = g + h, g(z) = z^N - R^N, sup_{|z|<=R+1/2}|h| <= s*eps, eps = (R/2)^N/(100N), we integrate the gradient flow of
U = log|f| - |z|^2/2 from the entrance points p_k = omega^k R/2:
  * ascending (dz/dtau = +grad U) -> must converge to one common local maximum m near 0;
  * descending (unit speed, dz/dtau = -grad U/|grad U|) -> must reach the zero of f near R omega^k.
We also descend from 40N points on the circle |z - m| = R/4 and count the distinct zeros reached (a lower bound for M(m)
by the argument of Proposition 5.8(b)).  The factor s >= 1 inflates the perturbation to probe the margin.
Descents are capped at 4000 steps; curves still unfinished then (e.g. those started on a separatrix, which run into a
saddle) are reported in brackets.
Run:  nice -n 10 python3 -u sim_star.py > sim_star.txt
"""
import numpy as np

rng = np.random.default_rng(20261221)


def make_f(N, R, s, kind):
    eps = (R / 2) ** N / (100 * N)
    R1 = R + 0.5
    D = 3 * N
    if kind == "random":
        a = rng.uniform(0, 1, D + 1) * np.exp(2j * np.pi * rng.uniform(0, 1, D + 1))
        a = a / (D + 1)
    elif kind == "const":
        a = np.zeros(D + 1, complex)
        a[0] = 1.0
    elif kind == "half":
        a = np.zeros(D + 1, complex)
        a[N // 2] = 1j
    else:  # "tilt": the linear term, which moves the maximum
        a = np.zeros(D + 1, complex)
        a[1] = 1.0
    hc = s * eps * a / R1 ** np.arange(D + 1)  # sup_{|z|<=R1}|h| <= s*eps
    c = hc.copy()
    c[0] += -(R ** N)
    c[N] += 1.0
    return np.polynomial.Polynomial(c).trim(), eps


def grad_U(P, dP, z):
    return np.conj(dP(z) / P(z)) - z


def ascend(P, dP, z, h=0.02, steps=1500):
    for _ in range(steps):
        k1 = grad_U(P, dP, z)
        k2 = grad_U(P, dP, z + h / 2 * k1)
        k3 = grad_U(P, dP, z + h / 2 * k2)
        k4 = grad_U(P, dP, z + h * k3)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return z


def descend(P, dP, z, zeros, R, N, h=None, steps=4000):
    """unit-speed descent; stop when within R/(8N) of a zero of f"""
    if h is None:
        h = R / (40 * N)
    active = np.ones(z.shape, bool)
    hit = -np.ones(z.shape, int)
    for _ in range(steps):
        if not active.any():
            break
        za = z[active]

        def F(w):
            gu = grad_U(P, dP, w)
            return -gu / np.abs(gu)

        k1 = F(za)
        k2 = F(za + h / 2 * k1)
        k3 = F(za + h / 2 * k2)
        k4 = F(za + h * k3)
        za = za + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        z[active] = za
        d = np.abs(za[:, None] - zeros[None, :])
        j = d.argmin(axis=1)
        done = d[np.arange(len(za)), j] < R / (8 * N)
        idx = np.flatnonzero(active)
        hit[idx[done]] = j[done]
        active[idx[done]] = False
    return hit


def run(N, R, s, kind):
    P, eps = make_f(N, R, s, kind)
    dP = P.deriv()
    zeros = P.roots()
    zeros = zeros[np.abs(np.abs(zeros) - R) < 0.2 * R]  # the N ring zeros (others are far away)
    w = np.exp(2j * np.pi / N)
    pk = (R / 2) * w ** np.arange(N)
    ends = ascend(P, dP, pk.copy())
    m = ends.mean()
    spread = np.abs(ends - m).max()
    gm = abs(grad_U(P, dP, np.array([m]))[0])
    hit = descend(P, dP, pk.copy(), zeros, R, N)
    # zero index of R omega^k
    target = np.array([np.abs(zeros - R * w ** k).argmin() for k in range(N)])
    ok_desc = np.all(hit == target)
    circ = m + (R / 4) * np.exp(2j * np.pi * np.arange(40 * N) / (40 * N))
    hit2 = descend(P, dP, circ.copy(), zeros, R, N)
    nb = len(set(hit2[hit2 >= 0].tolist()))
    return dict(nzeros=len(zeros), m=m, spread=spread, gradm=gm, ok_desc=ok_desc, M_lower=nb, unfinished=int((hit2 < 0).sum()))


if __name__ == "__main__":
    print("N  R      kind    s       |m|        spread(asc. ends)  |gradU(m)|  desc p_k->a_k  #basins from circle (unfinished)")
    for N in (8, 12, 16, 24):
        for R in sorted({0.5, max(0.5, np.sqrt(N) / 3)}):
            for kind in ("random", "const", "half", "tilt"):
                for s in (1.0, 1e3, 1e6):
                    r = run(N, R, s, kind)
                    print("%2d %.3f %-7s %-7.0e %.2e   %.2e           %.1e     %-5s          %d (%d)" % (
                        N, R, kind, s, abs(r["m"]), r["spread"], r["gradm"], r["ok_desc"], r["M_lower"], r["unfinished"]))
