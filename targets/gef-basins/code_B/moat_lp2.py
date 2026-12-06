"""Diagnostics for the moat LP: which constraint family is binding (design tool only)."""
import sys
import numpy as np
from scipy.optimize import linprog

def run(rho, lam, K, bmax, use=("moat", "outer", "center", "Us", "Uxs", "Uxxs"), nth=181, center_shift=0.0):
    ks = np.arange(1, K + 1)
    nv = K + 2
    A_ub, b_ub, A_eq, b_eq = [], [], [], []
    base = lambda z: np.log(np.abs(z)) - 0.5 * np.abs(z) ** 2
    th = np.linspace(0, 2 * np.pi, nth, endpoint=False)[1:]
    if "moat" in use:
        for t_ in th:
            z = rho + rho * np.exp(1j * t_)
            if abs(z) < 0.05 * rho: continue
            row = np.zeros(nv); row[:K] = np.real(z ** ks); row[K] = -1; row[K + 1] = (1 - np.cos(t_)) / 2
            A_ub.append(row); b_ub.append(-base(z))
    if "outer" in use:
        for t_ in np.linspace(0, 2 * np.pi, 2 * nth, endpoint=False):
            z = rho + lam * rho * np.exp(1j * t_)
            row = np.zeros(nv); row[:K] = -np.real(z ** ks); row[K] = 1; row[K + 1] = 1
            A_ub.append(row); b_ub.append(base(z))
    if "center" in use:
        z = rho + center_shift
        row = np.zeros(nv); row[:K] = -np.real(z ** ks); row[K] = 1; row[K + 1] = 1
        A_ub.append(row); b_ub.append(base(z))
    s = 2 * rho
    if "Us" in use:
        row = np.zeros(nv); row[:K] = s ** ks; row[K] = -1
        A_eq.append(row); b_eq.append(-base(s))
    if "Uxs" in use:
        row = np.zeros(nv); row[:K] = ks * s ** (ks - 1)
        A_eq.append(row); b_eq.append(-(1 / s - s))
    if "Uxxs" in use:
        row = np.zeros(nv); row[:K] = -(ks * (ks - 1) * s ** (ks - 2.0)); row[K + 1] = 1
        A_ub.append(row); b_ub.append(-(1 / s ** 2 + 1))
    bounds = [(-bmax, bmax)] * K + [(None, None), (None, 1.0)]
    cobj = np.zeros(nv); cobj[K + 1] = -1
    res = linprog(cobj, A_ub=np.array(A_ub) if A_ub else None, b_ub=np.array(b_ub) if b_ub else None,
                  A_eq=np.array(A_eq) if A_eq else None, b_eq=np.array(b_eq) if b_eq else None,
                  bounds=bounds, method="highs")
    return res

if __name__ == "__main__":
    rho, lam, K, bmax = 0.5, 1.8, 14, 200
    full = ("moat", "outer", "center", "Us", "Uxs", "Uxxs")
    for drop in [None, "moat", "outer", "center", "Us", "Uxs", "Uxxs"]:
        use = tuple(u for u in full if u != drop)
        r = run(rho, lam, K, bmax, use)
        print("drop", drop, "status", r.status, "t=", None if r.status else round(r.x[-1], 4))
