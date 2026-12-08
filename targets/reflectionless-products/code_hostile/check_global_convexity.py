"""Auditor's strengthening of Theorem 3.4 (global version), numerical illustration.

Claim (auditor, proof sketch in audit_hostile.md): for every N and every N-periodic positive weight sequence w
there is, up to translation, exactly one N-periodic configuration p_0<...<p_{N-1}<p_0+N with sum w_i delta_{p_i}
reflectionless.  Reason: k = -(1-beta)^{-1} g' with g(r) = -|r|^{1-beta}; the periodised g_N is even, convex on (0,N)
(g_N'' = sum g''(x+nN) > 0) with g_N'(0+) = -inf; E(p) = sum_{i>j} w_i w_j g_N(p_i-p_j) is strictly convex mod
translations on the open chamber, its minimiser is interior, and its critical points are exactly the reflectionless
configurations (total periodic force = 0 forces the common field value to be 0).

Here: far-from-lattice weights, Newton from several random starting chambers, check that (i) all runs converge to
the same configuration, (ii) the field differences vanish (method B, no zeta), (iii) the Hurwitz-kernel field is 0.
"""
import numpy as np
from periodic_tools import delta_B, field_A


def G(p, w, N, beta, M=6000):
    return np.array([delta_B(p[j], p[0], p, w, float(N), beta, M) for j in range(1, N)])


def solve(w, N, beta, p_init, iters=60):
    p = np.array(p_init, dtype=float)
    for _ in range(iters):
        g = G(p, w, N, beta)
        if np.abs(g).max() < 1e-11:
            break
        h = 1e-7
        J = np.zeros((N - 1, N - 1))
        for l in range(1, N):
            e = np.zeros(N); e[l] = h
            J[:, l - 1] = (G(p + e, w, N, beta) - G(p - e, w, N, beta)) / (2 * h)
        step = np.linalg.solve(J, -g)
        t = 1.0
        while True:  # damping: stay in the chamber
            q = p.copy(); q[1:] += t * step
            if np.all(np.diff(np.append(q, q[0] + N)) > 0):
                break
            t /= 2
        p = q
    return p, np.abs(G(p, w, N, beta)).max()


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    for beta in [0.3, 0.8]:
        for N, w in [(3, [1.0, 10.0, 0.1]), (4, [1.0, 5.0, 0.2, 2.0]), (6, [3.0, 0.05, 1.0, 7.0, 0.5, 1.0])]:
            w = np.array(w)
            sols = []
            for trial in range(4):
                gaps = rng.uniform(0.3, 1.0, N); gaps *= N / gaps.sum()
                p0 = np.concatenate([[0.0], np.cumsum(gaps)[:-1]])
                p, res = solve(w, N, beta, p0)
                sols.append((p, res))
            P = np.array([s[0] for s in sols])
            spread = np.abs(P - P[0]).max()
            FA = [float(field_A(j, list(P[0]), list(w), N, beta)) for j in range(N)]
            print(f"beta={beta} N={N} w={w}: gaps={np.round(np.diff(np.append(P[0], P[0][0] + N)), 6)}  "
                  f"max residual={max(s[1] for s in sols):.1e}  spread over 4 starts={spread:.1e}  "
                  f"zeta-kernel field max|F|={max(abs(x) for x in FA):.1e}")
