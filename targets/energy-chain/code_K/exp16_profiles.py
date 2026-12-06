"""Exp 16: precise steady-front peak (DOP853, rtol 1e-12, dense output + local maximization) and the local profile
(u_{j-2..j+3}) at the moment of the per-site maximum, for the steady front and for the record configuration."""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar


def F(t, u, f):
    du = np.empty_like(u)
    du[0] = f - u[0] * u[1]
    du[1:-1] = u[:-2] ** 2 - u[1:-1] * u[2:]
    du[-1] = u[-2] ** 2 - u[-1] * u[-1]
    return du


def run(u0, fpieces, T, N):
    """fpieces: list of (t_end, f). Returns list of (t0, t1, dense sol)."""
    sols = []
    u = np.zeros(N); u[:len(u0)] = u0
    t = 0.0
    for (t1, f) in fpieces:
        t1 = min(t1, T)
        if t1 <= t: continue
        s = solve_ivp(F, (t, t1), u, method="DOP853", rtol=1e-12, atol=1e-14, args=(f,), dense_output=True)
        sols.append((t, t1, s.sol)); u = s.y[:, -1]; t = t1
        if t >= T: break
    return sols


def site_max(sols, j):
    best = (-1, None)
    for (t0, t1, sol) in sols:
        tt = np.linspace(t0, t1, int((t1 - t0) / 0.01) + 3)
        v = sol(tt)[j]
        i = int(np.argmax(v))
        a, b = tt[max(0, i - 1)], tt[min(len(tt) - 1, i + 1)]
        r = minimize_scalar(lambda s: -sol(s)[j], bounds=(a, b), method="bounded", options={"xatol": 1e-12})
        if -r.fun > best[0]:
            best = (-r.fun, r.x, sol)
    return best


if __name__ == "__main__":
    # steady front
    N, T = 260, 100.0
    sols = run([], [(T, 1.0)], T, N)
    print("steady front: per-site sup_t u_j(t) and local profile at that time")
    for j in [120, 140, 160, 180]:
        m, ts, sol = site_max(sols, j)
        prof = sol(ts)[j - 3:j + 4]
        print(f"  j={j}: M_j={m:.10f} at t={ts:.6f}; u_(j-3..j+3)={np.round(prof, 6).tolist()};"
              f" check u_(j-1)^2 - u_j u_(j+1) = {prof[2]**2 - prof[3]*prof[4]:.2e}")
    # front speed via site-max times
    ts = [site_max(sols, j)[1] for j in [140, 180]]
    print(f"  speed from peak times: {(180-140)/(ts[1]-ts[0]):.10f}")
    # record configuration
    res = json.load(open("res09_1010000000001010101010_K24_s1.json"))
    data = res["data"]; fv = res["forcing"]; fdt = res["fdt"]
    pieces = [((k + 1) * fdt, fv[k]) for k in range(len(fv) - 1)] + [(1e9, fv[-1])]
    sols = run(data, pieces, 12.0, 120)
    best = (-1,)
    for j in range(0, 40):
        m, t_, sol = site_max(sols, j)
        if m > best[0]: best = (m, j, t_, sol)
    m, j, t_, sol = best
    print(f"record: sup={m:.10f} at j={j}, t={t_:.6f}; u_(j-3..j+4)={np.round(sol(t_)[j-3:j+5], 5).tolist()}")
    print("record: data:", data)
