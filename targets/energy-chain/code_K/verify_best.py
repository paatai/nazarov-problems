"""Independent verification of record configurations with scipy (DOP853 / Radau), both right-boundary
closures and two truncation sizes.  Usage: python3 verify_best.py res09_*.json"""
import sys, json
import numpy as np
from scipy.integrate import solve_ivp
from core import rk4_run

res = json.load(open(sys.argv[1]))
data = np.array(res["data"]); fvals = np.array(res["forcing"]); fdt = res.get("fdt", 1.0)
T = float(sys.argv[2]) if len(sys.argv) > 2 else 15.0


def F(t, u, f, bc):
    du = np.empty_like(u)
    du[0] = f - u[0] * u[1]
    du[1:-1] = u[:-2] ** 2 - u[1:-1] * u[2:]
    du[-1] = u[-2] ** 2 - u[-1] * (u[-1] if bc == 1 else 0.0)
    return du


for N in [120, 400]:
    for bc in [0, 1]:
        for method in ["DOP853", "Radau"]:
            u = np.zeros(N); u[:len(data)] = data
            t = 0.0; k = 0; sup = u.max(); arg = (int(np.argmax(u)), 0.0)
            while t < T - 1e-12:
                t1 = min(T, (k + 1) * fdt) if k < len(fvals) - 1 else T
                f = fvals[min(k, len(fvals) - 1)]
                sol = solve_ivp(F, (t, t1), u, method=method, rtol=1e-11, atol=1e-13, args=(f, bc), dense_output=True)
                tt = np.linspace(t, t1, max(5, int((t1 - t) / 0.0005)))
                vals = sol.sol(tt)
                i, j = np.unravel_index(np.argmax(vals), vals.shape)
                if vals[i, j] > sup:
                    sup = vals[i, j]; arg = (int(i), float(tt[j]))
                u = sol.y[:, -1]; t = t1; k += 1
            print(f"N={N} bc={bc} {method}: sup={sup:.9f} at j={arg[0]} t={arg[1]:.4f}", flush=True)
u0 = np.zeros(400); u0[:len(data)] = data
for dt in [0.01, 0.005, 0.0025]:
    u, s, js, ts, mw = rk4_run(u0, fvals, fdt, T, dt, 1, -1, -1)
    print(f"RK4 dt={dt}: sup={s:.9f} at j={js} t={ts:.4f}")
