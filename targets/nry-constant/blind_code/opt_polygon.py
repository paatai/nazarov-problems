"""Numerical exploration: maximize c_p - c_a over convex polygons K with
projection [-1,0] onto the x-axis and nondecreasing vertical cross-section
length on [-1,0] (the class of sets Omega_0 in the NRY outline).

K = {(t,y): -1<=t<=0, v(t)<=y<=u(t)}, u concave, v convex, piecewise linear
on the uniform grid t_i=-1+i/N.  Vertical sides at t=-1 (length u_0-v_0) and
t=0 (length u_N-v_N, the side E_0) are part of the boundary.

Usage: python3 opt_polygon.py N H   (H = l(0) fixed; H<=0 means free)
"""
import sys
import numpy as np
from scipy.optimize import minimize


def functional(u, v):
    N = len(u) - 1
    t = np.linspace(-1.0, 0.0, N + 1)
    h = 1.0 / N
    l = u - v
    # area and first moment (exact for piecewise linear l)
    A = np.sum(h * (l[:-1] + l[1:]) / 2)
    Ma = np.sum(h / 6 * (t[:-1] * (2 * l[:-1] + l[1:]) + t[1:] * (l[:-1] + 2 * l[1:])))
    du = np.diff(u)
    dv = np.diff(v)
    su = np.sqrt(h * h + du * du)
    sv = np.sqrt(h * h + dv * dv)
    mid = (t[:-1] + t[1:]) / 2
    P = su.sum() + sv.sum() + l[0] + l[-1]
    Mp = np.sum((su + sv) * mid) - l[0]
    return Mp / P - Ma / A


def run(N, H, seed=0, x0=None):
    rng = np.random.default_rng(seed)
    t = np.linspace(-1.0, 0.0, N + 1)
    if x0 is None:
        a = rng.uniform(0, 0.5)
        Hs = H if H > 0 else rng.uniform(0.5, 20)
        l0 = Hs * (a + (1 - a) * (1 + t))
        g = rng.uniform(-1, 1) * Hs * t
        u0 = l0 / 2 + g
        v0 = -l0 / 2 + g
        x0 = np.concatenate([u0, v0])

    def obj(x):
        return -functional(x[: N + 1], x[N + 1 :])

    cons = []
    # u concave: u_{i-1}-2u_i+u_{i+1} <= 0
    D2 = np.zeros((N - 1, N + 1))
    for i in range(1, N):
        D2[i - 1, i - 1] = 1
        D2[i - 1, i] = -2
        D2[i - 1, i + 1] = 1
    Z = np.zeros_like(D2)
    Au = np.hstack([-D2, Z])  # -D2 u >= 0
    Av = np.hstack([Z, D2])  # D2 v >= 0
    D1 = np.zeros((N, N + 1))
    for i in range(N):
        D1[i, i] = -1
        D1[i, i + 1] = 1
    Al = np.hstack([D1, -D1])  # l nondecreasing
    e0 = np.zeros(2 * N + 2)
    e0[0] = 1
    e0[N + 1] = -1  # l_0 >= 0
    Aineq = np.vstack([Au, Av, Al, e0])
    cons.append({"type": "ineq", "fun": lambda x: Aineq @ x, "jac": lambda x: Aineq})
    # center E_0 vertically
    ec = np.zeros(2 * N + 2)
    ec[N] = 1
    ec[2 * N + 1] = 1
    Aeq = [ec]
    if H > 0:
        eh = np.zeros(2 * N + 2)
        eh[N] = 1
        eh[2 * N + 1] = -1
        Aeq.append(eh)
        beq = np.array([0.0, H])
    else:
        beq = np.array([0.0])
    Aeq = np.array(Aeq)
    cons.append({"type": "eq", "fun": lambda x: Aeq @ x - beq, "jac": lambda x: Aeq})
    res = minimize(obj, x0, method="SLSQP", constraints=cons,
                   options={"maxiter": 3000, "ftol": 1e-14})
    return -res.fun, res.x


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    H = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    best = None
    for seed in range(int(sys.argv[3]) if len(sys.argv) > 3 else 8):
        val, x = run(N, H, seed)
        if best is None or val > best[0]:
            best = (val, x)
        print(f"seed {seed}: {val:.10f}  l(0)={x[N]-x[2*N+1]:.4f}", flush=True)
    val, x = best
    u, v = x[: N + 1], x[N + 1 :]
    print("best", val)
    t = np.linspace(-1, 0, N + 1)
    for i in range(0, N + 1, max(1, N // 20)):
        print(f"t={t[i]:+.3f} u={u[i]:+.5f} v={v[i]:+.5f} l={u[i]-v[i]:.5f}")
