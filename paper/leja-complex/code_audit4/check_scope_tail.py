"""Scope of Remark 8.9(1) and of the paragraph after Problem 10.1 of main.tex.

Remark 8.9(1) proves: if 3^{1-L} < tau, no stack Y_{L,3}(w) is a tail (x_k, ..., x_{n-1}, x) of a tau-Leja sequence of the
closed disc; the argument only uses max_K |z P(z)| >= max_T |P|, so it works for every compact K containing T.

Here: for each L >= 2 and N = 2^p, an explicit regular compact set K (a finite union of closed discs, not containing T)
and a sequence in K whose tail is the binary stack Y_{L,3}(V_N), with every tau-Leja ratio
    prod_{j<i} |x_i - x_j| / max_{z in K} prod_{j<i} |z - x_j|
printed (tau-Leja for tau = minimum ratio).  r_m = 3^{m-L}, v_t = bit-reversal points, eps_m = delta^(1 + (m-2)/L)
(m = 2..L, decreasing in m), eta = delta^2:
  K = B(0, eta)  u  U_t B(r_1 v_t, eta)  u  U_{m>=2} U_t B(r_m (1 + eps_m/2) v_t, r_m eps_m / 2),
  sequence: "shadows" r_m (1 + eps_m) v_t for m = L, L-1, ..., 2 (t = 0..N-1 in each block), then 0,
            then r_1 v_0, ..., r_1 v_{N-1}, ..., r_L v_0, ..., r_L v_{N-2};  x = r_L v_{N-1}.
The maximum of |polynomial| over a closed disc is attained on its boundary circle (maximum principle); it is evaluated on
M grid points per circle, refined by golden-section search near the three best grid points.  Geometry in mpmath
(dps 320); on the circle c + rho e^{i phi} we use log|z - x| = log rho + log|e^{i phi} - (x - c)/rho| in double precision.
"""
import math

import mpmath
import numpy as np

from lib4 import theta_frac

mpmath.mp.dps = 320


def v_mp(t):
    th = theta_frac(t)
    return mpmath.expjpi(2 * mpmath.mpf(th.numerator) / th.denominator)


def build(N, L, delta):
    r = {m: mpmath.mpf(3) ** (m - L) for m in range(1, L + 1)}
    eps = {m: delta ** (1 + mpmath.mpf(m - 2) / L) for m in range(2, L + 1)}
    eta = delta ** 2
    v = [v_mp(t) for t in range(N)]
    discs = [(mpmath.mpc(0), eta, "centre")] + [(r[1] * v[t], eta, "block 1") for t in range(N)]
    for m in range(2, L + 1):
        discs += [(r[m] * (1 + eps[m] / 2) * v[t], r[m] * eps[m] / 2, f"block {m}") for t in range(N)]
    seq, phase = [], []
    for m in range(L, 1, -1):
        for t in range(N):
            seq.append(r[m] * (1 + eps[m]) * v[t])
            phase.append(f"shadows {m}")
    k = len(seq)
    seq.append(mpmath.mpc(0))
    phase.append("centre")
    for m in range(1, L + 1):
        for t in range(N):
            seq.append(r[m] * v[t])
            phase.append(f"stack {m}")
    x = seq.pop()
    phase.pop()
    for z in seq + [x]:
        assert any(abs(z - c) <= rho + mpmath.mpf(10) ** -300 for c, rho, _ in discs), z
    return discs, seq, phase, k, x


def logmax_disc(c, rho, nodes, M=4096):
    u = np.array([complex((x - c) / rho) for x in nodes])
    lrho = float(mpmath.log(rho))

    def f(phis):
        e = np.exp(1j * np.atleast_1d(phis))
        with np.errstate(divide="ignore"):
            return np.sum(np.log(np.abs(e[:, None] - u[None, :])), axis=1)

    phi = 2 * np.pi * np.arange(M) / M
    vals = f(phi)
    best = float(np.max(vals))
    g = (math.sqrt(5) - 1) / 2
    for i0 in np.argsort(vals)[-3:]:
        a, b = phi[i0] - 2 * np.pi / M, phi[i0] + 2 * np.pi / M
        for _ in range(50):
            m1, m2 = b - g * (b - a), a + g * (b - a)
            if f(m1)[0] < f(m2)[0]:
                a = m1
            else:
                b = m2
        best = max(best, float(f((a + b) / 2)[0]))
    return len(nodes) * lrho + best


def run(N, L, delta):
    discs, seq, phase, k, x = build(N, L, delta)
    ratios = []
    for i in range(1, len(seq)):
        val = float(mpmath.fsum(mpmath.log(abs(seq[i] - seq[j])) for j in range(i)))
        lm = max(logmax_disc(c, rho, seq[:i]) for c, rho, _ in discs)
        ratios.append(math.exp(val - lm))
    tail = seq[k:] + [x]
    return ratios, phase, k, tail


def check_tail_is_stack(tail, N, L):
    r = [mpmath.mpf(3) ** (m - L) for m in range(1, L + 1)]
    stack = [mpmath.mpc(0)] + [r[m - 1] * v_mp(t) for m in range(1, L + 1) for t in range(N)]
    return max(abs(a - b) for a, b in zip(tail, stack)) == 0 and len(tail) == len(stack)


for L, N, dexp in [(2, 2, 60), (2, 4, 60), (2, 8, 60), (2, 16, 60), (3, 2, 60), (3, 4, 60), (3, 8, 60), (4, 2, 60),
                   (4, 4, 60), (5, 2, 60), (5, 4, 60), (5, 4, 140), (4, 8, 140), (6, 4, 140)]:
    delta = mpmath.mpf(10) ** -dexp
    ratios, phase, k, tail = run(N, L, delta)
    assert check_tail_is_stack(tail, N, L)
    by_phase = {}
    for rt, ph in zip(ratios, phase[1:]):
        by_phase[ph] = min(by_phase.get(ph, 9.0), rt)
    worst = min(ratios)
    print(f"L={L} N={N:2d} (p={int(math.log2(N))}), 3^(1-L)={3.0 ** (1 - L):.4f}, delta=1e-{dexp}: n={len(ratios) + 1},"
          f" k={k}; min tau-Leja ratio = {worst:.6f}; tail = Y_(L,3)(V_N): True")
    print("    min ratio by phase: " + ", ".join(f"{ph}: {val:.6f}" for ph, val in by_phase.items()))
