"""Numerical illustration of Remark 4.4(b), Section 8.3(c).  Remark 4.4(b) is not claimed in the paper.

Question: for an N-periodic positive weight sequence w, is there, up to translation, exactly one N-periodic
configuration p_0 < ... < p_{N-1} < p_0 + N with sum_i w_i sum_m delta_{p_i + mN} k-reflectionless?
For weights far from equal, Newton's method (normalized by p_0 = 0, damped so as to keep the cyclic order) is
started from four random configurations.  Checked: (i) all runs converge to the same configuration;
(ii) the field differences vanish (method (B) of periodic_tools, no zeta function);
(iii) the field E(p_j) of Corollary 3.7, computed with the Hurwitz kernel (method (A)), vanishes at all atoms,
as it must by the oddness argument in Remark 4.4(b).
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
        DG = np.zeros((N - 1, N - 1))
        for l in range(1, N):
            e = np.zeros(N); e[l] = h
            DG[:, l - 1] = (G(p + e, w, N, beta) - G(p - e, w, N, beta)) / (2 * h)
        step = np.linalg.solve(DG, -g)
        t = 1.0
        while True:  # damping: keep the cyclic order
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
                  f"Hurwitz-kernel field max|E|={max(abs(x) for x in FA):.1e}")
