"""Exp 05: per-site peak M_j = sup_t u_j(t) for fronts (f==1) running into periodic patterns.
Shows whether the boost from a structure ahead persists, compounds, or relaxes."""
import numpy as np, sys
import numba as nb
from core import rhs, forcing_at


@nb.njit(cache=True)
def persite(u0, fv, fdt, T, dt, bc):
    u = u0.copy(); N = u.shape[0]
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    M = u.copy(); tM = np.zeros(N)
    nsteps = int(np.ceil(T / dt)); t = 0.0
    for s in range(nsteps):
        fa = forcing_at(t + 1e-12, fv, fdt)
        rhs(u, fa, k1, bc)
        for j in range(N): tmp[j] = u[j] + 0.5 * dt * k1[j]
        rhs(tmp, fa, k2, bc)
        for j in range(N): tmp[j] = u[j] + 0.5 * dt * k2[j]
        rhs(tmp, fa, k3, bc)
        for j in range(N): tmp[j] = u[j] + dt * k3[j]
        rhs(tmp, fa, k4, bc)
        for j in range(N):
            u[j] += dt / 6.0 * (k1[j] + 2.0 * k2[j] + 2.0 * k3[j] + k4[j])
        t += dt
        for j in range(N):
            if u[j] > M[j]:
                M[j] = u[j]; tM[j] = t
    return M, tM


if __name__ == "__main__":
    T, dt = 120.0, 0.01
    N = 600
    for pat in ["0", "101000000000", "1010000000", "10100000", "100000", "1000", "10", "110000000000", "1110000000000000"]:
        P = len(pat)
        u0 = np.array([float(pat[j % P]) for j in range(N)])
        M, tM = persite(u0, np.array([1.0]), 1.0, T, dt, 1)
        jj = np.arange(0, 200)
        print(f"pattern {pat}: sup={M[:220].max():.5f} at j={np.argmax(M[:220])}")
        print("   M_j j=0..59:", " ".join(f"{x:.3f}" for x in M[:60]))
        print("   M_j j=160..199:", " ".join(f"{x:.3f}" for x in M[160:200]))
