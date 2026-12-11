"""HM_win test: for arbitrary strictly ordered q in (0,1), weights c, exterior point masses outside [0,1], pair r,
solve  (H eta)_s = 0 (s != r,r+1),  (H eta)_r + (H eta)_{r+1} = 0,  eta_{r+1} - eta_r = 1,
H = c_i c_l * (graph Laplacian with psi = beta|z|^{-1-beta}) + diag(c_i w_i), w_i = sum_e m_e psi(q_i - tau_e).
Check: (1) eta decreasing along r+1..N and along 1..r; (2) signs eta_N > 0 > eta_1."""
import numpy as np

rng = np.random.default_rng(3)


def eta_solve(q, c, ext, beta, r):
    N = len(q)
    d = np.abs(q[:, None] - q[None, :])
    np.fill_diagonal(d, 1.0)
    P = beta * d ** (-1 - beta)
    np.fill_diagonal(P, 0.0)
    w = np.zeros(N)
    for (m, tau) in ext:
        w += m * beta * np.abs(q - tau) ** (-1 - beta)
    H = -(c[:, None] * c[None, :]) * P
    np.fill_diagonal(H, c * (P @ c + w))
    v = np.zeros(N)
    v[r + 1], v[r] = 1.0, -1.0
    x = np.linalg.solve(H, v)
    return x / (x[r + 1] - x[r])


stats = {"mono_fail": 0, "sign_fail": 0, "trials": 0}
worst_sign = np.inf
for beta in (0.2, 0.5, 0.8, 0.95):
    for trial in range(4000):
        N = int(rng.integers(4, 40))
        q = np.sort(rng.uniform(0, 1, N))
        if np.min(np.diff(q)) < 1e-6:
            continue
        c = np.exp(rng.uniform(np.log(1e-4), np.log(10), N))
        ext = []
        for _ in range(int(rng.integers(1, 5))):
            side = rng.integers(0, 2)
            tau = -rng.exponential(0.3) - 1e-3 if side == 0 else 1 + rng.exponential(0.3) + 1e-3
            ext.append((np.exp(rng.uniform(np.log(1e-4), np.log(10))), tau))
        r = int(rng.integers(0, N - 1))
        e = eta_solve(q, c, ext, beta, r)
        stats["trials"] += 1
        right, left = e[r + 1:], e[: r + 1]
        if np.any(np.diff(right) > 1e-12) or np.any(np.diff(left) > 1e-12):
            stats["mono_fail"] += 1
        s = min(right[-1], -left[0])
        worst_sign = min(worst_sign, s)
        if right[-1] <= 0 or left[0] >= 0:
            stats["sign_fail"] += 1
line = f"{stats}; min over trials of min(eta_N, -eta_1) = {worst_sign:.3e}"
print(line)
open("exp_eta.txt", "w").write(line + "\n")
