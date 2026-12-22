# Curated by Paata Ivanisvili
# Numerical evidence (not used in any proof) for the two-sided estimate, A = (2-x)^4:
#   (1/4) Q(x) - C |x|_6^6 <= H_A(x) <= 2 Q(x) + C |x|_6^6   for |x|_inf <= delta.
# Random finitely supported x: white noise, slow waves at frequency 0 (width 1/eps, amplitude
# mu*eps^2), waves near frequency pi, and mixtures. Prints the largest constants C needed.
import sys
import numpy as np

S = {0: 84, 1: -96, 2: -30, 3: 80, 4: -52, 5: 16, 6: -2}

def H_A(x, j0):
    # dense long-double matrices; traces of T_k(J)-T_k(J_0) over rows away from the cut
    LD = np.longdouble
    M = 8
    jmin, jmax = j0, j0 + len(x) - 1
    nmin, nmax = (jmin - 1) // 2 - M, (jmax + 1) // 2 + M
    N = nmax - nmin + 1
    X = np.zeros(2 * (N + 2), dtype=LD)
    X[jmin - 2 * nmin:jmax - 2 * nmin + 1] = x
    p = 1 + X[0:2 * (N + 1):2] / 2        # p_n for n = nmin..nmax+1
    q = X[1:2 * N:2]                      # q_n for n = nmin..nmax
    logs = np.log(p[:N]).sum()
    def tr(p, q):
        J = np.diag(q) + np.diag(p[1:N], 1) + np.diag(p[1:N], -1)
        Tm, T = 2 * np.eye(N, dtype=LD), J.copy()
        out = []
        for k in range(1, 7):
            out.append(np.diag(T)[k + 1:N - k - 1].sum())
            T, Tm = J @ T - Tm, T
        return out
    a = tr(p, q)
    b = tr(np.ones(N + 1, dtype=LD), np.zeros(N, dtype=LD))
    return float(-S[0] * logs - sum(S[k] / k * (a[k - 1] - b[k - 1]) for k in range(1, 7)) / 2)

def Q(x):
    n = 4 * len(x)
    X = np.fft.fft(x, n)
    phi = 2 * np.pi * np.arange(n) / n
    a = (2 - 2 * np.cos(phi)) ** 4
    return float((a * np.abs(X) ** 2).sum() / n / 2)

if __name__ == "__main__":
    rng = np.random.default_rng(5)
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    cu, cl = -np.inf, -np.inf
    worst = {}
    for t in range(trials):
        kind = ["noise", "slow", "pi", "mix"][t % 4]
        L = 240
        j = np.arange(L)
        x = np.zeros(L)
        if kind in ("noise", "mix"):
            x += rng.uniform(0, 0.04) * rng.normal(size=L) * (rng.random(L) < rng.uniform(0.05, 1))
        if kind in ("slow", "mix"):
            for _ in range(rng.integers(1, 4)):
                eps = rng.uniform(0.15, 0.6)
                mu = rng.uniform(-6, 6)
                c = rng.uniform(40, 200)
                x += mu * eps ** 2 * 0.2 * np.exp(-((j - c) * eps) ** 2 / 2)
        if kind in ("pi", "mix"):
            eps = rng.uniform(0.05, 0.5); c = rng.uniform(40, 200)
            x += (-1.0) ** j * rng.uniform(-0.03, 0.03) * np.exp(-((j - c) * eps) ** 2 / 2)
        x *= min(1.0, 0.05 / np.abs(x).max())
        h, q, s6 = H_A(x, 0), Q(x), (x ** 6).sum()
        u = (h - 2 * q) / s6
        l = (q / 4 - h) / s6
        if u > cu:
            cu = u; worst["upper"] = (kind, h / q, q / s6)
        if l > cl:
            cl = l; worst["lower"] = (kind, h / q, q / s6)
    print(f"{trials} trials, |x|_inf <= 0.05: largest C needed: upper {cu:.3f}, lower {cl:.3f}")
    print("   attained at (kind, H/Q, Q/|x|_6^6):", worst)
