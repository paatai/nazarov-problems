"""Core integrators for Nazarov's chain
    u_0' = f(t) - u_0 u_1,   u_j' = u_{j-1}^2 - u_j u_{j+1}  (j >= 1),
truncated at j = N-1 (array length N).  Right boundary closure (bc):
    bc = 0 : u_N := 0        (wall: energy piles up at the last site -- only valid if nothing reaches it)
    bc = 1 : u_N := u_{N-1}  (outflow u_{N-1}^2: transparent for constant states)
Forcing is piecewise constant: f(t) = fv[k] for t in [k*fdt, (k+1)*fdt), and fv[-1] after the end.
All routines track sup_{j,t} u_j(t) at every RK sub-step end.
"""
import numpy as np
import numba as nb


@nb.njit(cache=True, fastmath=False)
def rhs(u, f, du, bc):
    N = u.shape[0]
    du[0] = f - u[0] * u[1]
    for j in range(1, N - 1):
        du[j] = u[j - 1] * u[j - 1] - u[j] * u[j + 1]
    last = u[N - 1] if bc == 1 else 0.0
    du[N - 1] = u[N - 2] * u[N - 2] - u[N - 1] * last


@nb.njit(cache=True)
def forcing_at(t, fv, fdt):
    k = int(t / fdt)
    if k >= fv.shape[0]:
        k = fv.shape[0] - 1
    if k < 0:
        k = 0
    return fv[k]


@nb.njit(cache=True)
def rk4_run(u0, fv, fdt, T, dt, bc, jwatch, jmeas=-1):
    """Integrate to time T. Returns (u_final, supval, jsup, tsup, maxlast)
    sup is taken over j < jmeas (all j if jmeas < 0);
    maxlast = max over time of u at index jwatch (to monitor truncation)."""
    u = u0.copy()
    N = u.shape[0]
    JM = N if (jmeas < 0 or jmeas > N) else jmeas
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    nsteps = int(np.ceil(T / dt - 1e-12))
    supv = 0.0; js = 0; ts = 0.0
    for j in range(JM):
        if u[j] > supv:
            supv = u[j]; js = j
    maxw = 0.0
    t = 0.0
    for s in range(nsteps):
        # forcing evaluated at the left end of the step (steps aligned with fdt by caller)
        fa = forcing_at(t + 1e-12, fv, fdt)
        rhs(u, fa, k1, bc)
        for j in range(N):
            tmp[j] = u[j] + 0.5 * dt * k1[j]
        rhs(tmp, fa, k2, bc)
        for j in range(N):
            tmp[j] = u[j] + 0.5 * dt * k2[j]
        rhs(tmp, fa, k3, bc)
        for j in range(N):
            tmp[j] = u[j] + dt * k3[j]
        rhs(tmp, fa, k4, bc)
        for j in range(N):
            u[j] += dt / 6.0 * (k1[j] + 2.0 * k2[j] + 2.0 * k3[j] + k4[j])
        t += dt
        for j in range(JM):
            if u[j] > supv:
                supv = u[j]; js = j; ts = t
        if jwatch >= 0 and u[jwatch] > maxw:
            maxw = u[jwatch]
    return u, supv, js, ts, maxw


@nb.njit(cache=True)
def rk4_snap(u0, fv, fdt, T, dt, bc, nsnap):
    """Same as rk4_run but returns nsnap+1 snapshots (including t=0) and running max per time."""
    u = u0.copy()
    N = u.shape[0]
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    nsteps = int(np.ceil(T / dt - 1e-12))
    every = max(1, nsteps // nsnap)
    nout = nsteps // every + 1
    snaps = np.zeros((nout, N))
    times = np.zeros(nout)
    maxt = np.zeros(nsteps + 1)
    argmaxt = np.zeros(nsteps + 1, dtype=np.int64)
    snaps[0] = u
    maxt[0] = u.max(); argmaxt[0] = np.argmax(u)
    t = 0.0
    io = 1
    for s in range(nsteps):
        fa = forcing_at(t + 1e-12, fv, fdt)
        rhs(u, fa, k1, bc)
        for j in range(N):
            tmp[j] = u[j] + 0.5 * dt * k1[j]
        rhs(tmp, fa, k2, bc)
        for j in range(N):
            tmp[j] = u[j] + 0.5 * dt * k2[j]
        rhs(tmp, fa, k3, bc)
        for j in range(N):
            tmp[j] = u[j] + dt * k3[j]
        rhs(tmp, fa, k4, bc)
        for j in range(N):
            u[j] += dt / 6.0 * (k1[j] + 2.0 * k2[j] + 2.0 * k3[j] + k4[j])
        t += dt
        maxt[s + 1] = u.max(); argmaxt[s + 1] = np.argmax(u)
        if (s + 1) % every == 0 and io < nout:
            snaps[io] = u
            times[io] = t
            io += 1
    return snaps, times, maxt, argmaxt


@nb.njit(cache=True, parallel=True)
def rk4_batch(U0, FV, fdt, T, dt, bc, jmeas=-1):
    """Batch version: U0 (B,N) initial data, FV (B,K) forcing values. Returns sup per member."""
    B = U0.shape[0]
    out = np.zeros(B)
    for b in nb.prange(B):
        u, supv, js, ts, mw = rk4_run(U0[b], FV[b], fdt, T, dt, bc, -1, jmeas)
        out[b] = supv
    return out


@nb.njit(cache=True, parallel=True)
def rk4_batch_full(U0, FV, fdt, T, dt, bc, jmeas=-1):
    """Batch version returning (sup, jsup, tsup) per member."""
    B = U0.shape[0]
    out = np.zeros((B, 3))
    for b in nb.prange(B):
        u, supv, js, ts, mw = rk4_run(U0[b], FV[b], fdt, T, dt, bc, -1, jmeas)
        out[b, 0] = supv; out[b, 1] = js; out[b, 2] = ts
    return out


def scipy_check(u0, fv, fdt, T, bc=1, method="DOP853", rtol=1e-10, atol=1e-12):
    """Independent check with scipy adaptive integrator, integrating piece by piece across forcing switches."""
    from scipy.integrate import solve_ivp
    N = len(u0)

    def F(t, u, f):
        du = np.empty_like(u)
        du[0] = f - u[0] * u[1]
        du[1:-1] = u[:-2] ** 2 - u[1:-1] * u[2:]
        last = u[-1] if bc == 1 else 0.0
        du[-1] = u[-2] ** 2 - u[-1] * last
        return du

    u = np.array(u0, float)
    supv = u.max()
    t = 0.0
    k = 0
    while t < T - 1e-12:
        t1 = min(T, (k + 1) * fdt) if k < len(fv) - 1 else T
        f = fv[min(k, len(fv) - 1)]
        sol = solve_ivp(F, (t, t1), u, method=method, rtol=rtol, atol=atol, args=(f,), dense_output=True)
        tt = np.linspace(t, t1, max(3, int((t1 - t) / 0.002)))
        vals = sol.sol(tt)
        supv = max(supv, vals.max())
        u = sol.y[:, -1]
        t = t1
        k += 1
    return u, supv
