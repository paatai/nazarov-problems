"""Exp 17: closed-loop bang-bang forcing synchronized with the chain's state, plus greedy look-ahead (MPC) control.
Feedback laws (evaluated every substep): f = 1 if S(u) < theta else 0, for several state functionals S.
MPC: every tau, choose f in {0,1} maximizing the sup over a look-ahead horizon H (simulated)."""
import numpy as np
import numba as nb
from core import rhs, rk4_run


@nb.njit(cache=True)
def run_feedback(u0, law, theta, T, dt):
    u = u0.copy(); N = u.shape[0]
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    best = u.max()
    nsteps = int(T / dt)
    for s in range(nsteps):
        if law == 0:
            S = u[1]
        elif law == 1:
            S = u[0] * u[1]
        elif law == 2:
            S = u[0]
        elif law == 3:
            S = u[1] - u[0]
        else:
            S = u[2] - u[1]
        f = 1.0 if S < theta else 0.0
        rhs(u, f, k1, 1)
        for j in range(N): tmp[j] = u[j] + 0.5 * dt * k1[j]
        rhs(tmp, f, k2, 1)
        for j in range(N): tmp[j] = u[j] + 0.5 * dt * k2[j]
        rhs(tmp, f, k3, 1)
        for j in range(N): tmp[j] = u[j] + dt * k3[j]
        rhs(tmp, f, k4, 1)
        for j in range(N):
            u[j] += dt / 6.0 * (k1[j] + 2.0 * k2[j] + 2.0 * k3[j] + k4[j])
        m = u.max()
        if m > best: best = m
    return best


T, dt, N = 150.0, 0.005, 600
print("feedback laws: law, theta -> sup (zero data / data 101 prefix)")
res = []
for law, name in enumerate(["u1<th", "u0u1<th", "u0<th", "u1-u0<th", "u2-u1<th"]):
    for theta in np.linspace(-0.5, 1.5, 21):
        for dname, d in [("zero", []), ("101", [1.0, 0.0, 1.0])]:
            u0 = np.zeros(N); u0[:len(d)] = d
            s = run_feedback(u0, law, theta, T, dt)
            res.append((s, name, theta, dname))
res.sort(key=lambda r: -r[0])
for r in res[:8]:
    print(f"   {r[1]:>9} theta={r[2]:+.2f} data={r[3]}: sup={r[0]:.5f}")

# greedy MPC with look-ahead
print("MPC (tau, H): sup")
for tau, H in [(0.5, 4.0), (0.25, 3.0), (1.0, 8.0)]:
    u = np.zeros(300); hist = []
    best = 0.0
    for step in range(int(40 / tau)):
        cands = []
        for f in [0.0, 1.0]:
            # look ahead: apply f for tau, then f=1 for H-tau
            fv = np.array([f, 1.0])
            _, s, _, _, _ = rk4_run(u, fv, tau, H, 0.01, 1, -1, -1)
            cands.append(s)
        f = 1.0 if cands[1] >= cands[0] else 0.0
        hist.append(f)
        u, s, _, _, _ = rk4_run(u, np.array([f]), tau, tau, 0.01, 1, -1, -1)
        best = max(best, s)
    print(f"   tau={tau}, H={H}: realized sup={best:.5f}; fraction f=1: {np.mean(hist):.2f}")
