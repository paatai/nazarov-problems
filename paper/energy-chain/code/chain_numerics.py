"""Numerical evidence quoted in Section 7 of the paper (evidence only, not part of any proof).

The chain is truncated to sites 0..N-1 with one of two closures for the missing value u_N:
    copy closure  u_N := u_{N-1}   (the truncated chain satisfies the inequalities of Theorems B(i), C, F exactly)
    zero closure  u_N := 0         (wall: produces spurious growth at the last sites)
Integrator: classical RK4 (numba), forcing piecewise constant and aligned with the steps.

Run:  python3 chain_numerics.py > chain_numerics_output.txt
"""
import numpy as np
import numba as nb

CSTAR = 1.1218706108374151


@nb.njit(cache=True)
def rhs(u, f, du, closure):
    N = u.shape[0]
    du[0] = f - u[0] * u[1]
    for j in range(1, N - 1):
        du[j] = u[j - 1] * u[j - 1] - u[j] * u[j + 1]
    last = u[N - 1] if closure == 1 else 0.0
    du[N - 1] = u[N - 2] * u[N - 2] - u[N - 1] * last


@nb.njit(cache=True)
def step(u, f, dt, closure, k1, k2, k3, k4, tmp):
    N = u.shape[0]
    rhs(u, f, k1, closure)
    for j in range(N):
        tmp[j] = u[j] + 0.5 * dt * k1[j]
    rhs(tmp, f, k2, closure)
    for j in range(N):
        tmp[j] = u[j] + 0.5 * dt * k2[j]
    rhs(tmp, f, k3, closure)
    for j in range(N):
        tmp[j] = u[j] + dt * k3[j]
    rhs(tmp, f, k4, closure)
    for j in range(N):
        u[j] += dt * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]) / 6.0


@nb.njit(cache=True)
def run_sitemax(u0, fvals, fdt, T, dt, closure):
    """returns final state, per-site running max (sampled at every step) and the time of each site max"""
    u = u0.copy()
    N = u.shape[0]
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    smax = u.copy(); tmax = np.zeros(N)
    n = int(round(T / dt))
    for s in range(n):
        t = s * dt
        kf = min(int(t / fdt + 1e-9), fvals.shape[0] - 1)
        step(u, fvals[kf], dt, closure, k1, k2, k3, k4, tmp)
        for j in range(N):
            if u[j] > smax[j]:
                smax[j] = u[j]; tmax[j] = t + dt
    return u, smax, tmax


@nb.njit(cache=True)
def functionals(u, jmax_psi):
    """S = sup_{i<=j} sum_{k=i}^j (u_k^2 - 1) over all windows (Kadane);
    Psi = sup_{i<=j<=jmax_psi} [sum_{k=i}^j (u_k^2 - u_k) - u_{j+1}/2]."""
    N = u.shape[0]
    best = -1e300; cur = -1e300
    for k in range(N):
        v = u[k] * u[k] - 1.0
        cur = v if cur < 0 else cur + v
        if cur > best:
            best = cur
    S = best
    P = 0.0; minP = 0.0; psi = -1e300
    for j in range(min(jmax_psi + 1, N - 1)):
        P += u[j] * u[j] - u[j]
        val = P - minP - 0.5 * u[j + 1]
        if val > psi:
            psi = val
        if P < minP:
            minP = P
    return S, psi


@nb.njit(cache=True)
def run_monotone(u0, fvals, fdt, T, dt, closure, jmax_psi):
    """max one-step increments of G = sqrt(1+S) - t and H = Psi - c_* t, and the maxima of S, Psi, u"""
    u = u0.copy()
    N = u.shape[0]
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    S, psi = functionals(u, jmax_psi)
    G = np.sqrt(1.0 + S); H = psi
    dGmax = -1e300; dHmax = -1e300; Smax = S; Psimax = psi; umax = u.max()
    n = int(round(T / dt))
    for s in range(n):
        t = s * dt
        kf = min(int(t / fdt + 1e-9), fvals.shape[0] - 1)
        step(u, fvals[kf], dt, closure, k1, k2, k3, k4, tmp)
        S, psi = functionals(u, jmax_psi)
        Gn = np.sqrt(1.0 + S) - (t + dt); Hn = psi - CSTAR * (t + dt)
        dGmax = max(dGmax, Gn - G); dHmax = max(dHmax, Hn - H)
        G = Gn; H = Hn
        Smax = max(Smax, S); Psimax = max(Psimax, psi); umax = max(umax, u.max())
    return dGmax, dHmax, Smax, Psimax, umax


@nb.njit(cache=True)
def run_entropy(u0, f, T, dt, closure, c):
    """max over the time grid of e^{ct} W(t) / W(0), W = sum_k 2^{-k} (u_k - c)^2 over all N sites"""
    u = u0.copy()
    N = u.shape[0]
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    W0 = 0.0
    for k in range(N):
        W0 += 2.0 ** (-k) * (u[k] - c) ** 2
    ratio = 1.0
    n = int(round(T / dt))
    for s in range(n):
        step(u, f, dt, closure, k1, k2, k3, k4, tmp)
        W = 0.0
        for k in range(N):
            W += 2.0 ** (-k) * (u[k] - c) ** 2
        ratio = max(ratio, np.exp(c * (s + 1) * dt) * W / W0)
    return ratio, u


@nb.njit(cache=True)
def refine_peak(u0, f, j, t0, t1, dt_coarse, dt_fine, closure):
    """RK4 with step dt_coarse up to t0, then step dt_fine on [t0, t1]; returns max of u_j on [t0, t1] and its time"""
    u = u0.copy()
    N = u.shape[0]
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    n0 = int(round(t0 / dt_coarse))
    for s in range(n0):
        step(u, f, dt_coarse, closure, k1, k2, k3, k4, tmp)
    best = u[j]; tb = n0 * dt_coarse
    n1 = int(round((t1 - n0 * dt_coarse) / dt_fine))
    for s in range(n1):
        step(u, f, dt_fine, closure, k1, k2, k3, k4, tmp)
        if u[j] > best:
            best = u[j]; tb = n0 * dt_coarse + (s + 1) * dt_fine
    return best, tb


record = np.array([1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.4119, 0.0001, 0.9784, 0, 0.9999, 0.0659, 0.9965, 0.0785,
                   0.9607, 0.189])
one = np.ones(1)


def padded(data, N):
    u = np.zeros(N); u[:len(data)] = data
    return u


print("== 1. record data (f = 1), sup over sites j <= N-40 and t <= 12 ==")
for N in [140, 220]:
    for closure in [1, 0]:
        for dt in [2e-3, 1e-3]:
            _, smax, tmax = run_sitemax(padded(record, N), one, 1.0, 12.0, dt, closure)
            j = int(np.argmax(smax[:N - 40]))
            print("   N=%d closure=%s dt=%.0e: sup = %.7f at j = %d, t = %.4f" % (N, "copy" if closure else "zero", dt,
                                                                             smax[j], j, tmax[j]))

best, tb = refine_peak(padded(record, 140), 1.0, 10, 5.11, 5.13, 1e-3, 1e-6, 1)
print("   refined (dt = 1e-6 on [5.11, 5.13]): sup u_10 = %.7f at t = %.5f" % (best, tb))
best, tb = refine_peak(padded(record, 140), 1.0, 10, 5.11, 5.13, 5e-4, 5e-7, 1)
print("   refined (dt = 5e-4, then 5e-7):       sup u_10 = %.7f at t = %.5f" % (best, tb))

print("== 2. steady front (f = 1, zero data), N = 420, T = 150, dt = 1e-3, copy closure ==")
_, smax, tmax = run_sitemax(np.zeros(420), one, 1.0, 150.0, 1e-3, 1)
for j in [10, 50, 100, 150, 200, 250, 280]:
    print("   site %3d: max_t u_j = %.7f (at t = %.3f; front speed j/t = %.4f)" % (j, smax[j], tmax[j], j / tmax[j]))
print("   global sup over sites <= 280: %.7f" % smax[:281].max())
best, tb = refine_peak(np.zeros(420), 1.0, 200, 101.78, 101.82, 1e-3, 1e-6, 1)
print("   refined at site 200 (dt = 1e-6 near the peak): %.7f at t = %.5f" % (best, tb))

print("== 3. truncation artefact (f = 1, zero data, T = 60, dt = 1e-3) ==")
for N in [30, 60]:
    for closure in [1, 0]:
        ratio, u = run_entropy(np.zeros(N), 1.0, 60.0, 1e-3, closure, 1.0)
        print("   N=%d closure=%s: u_{N-1}(60) = %.4f, max_k u_k(60) = %.4f, max_t e^t W(t)/W(0) = %.3e" %
              (N, "copy" if closure else "zero", u[N - 1], u.max(), ratio))

print("== 4. monotonicity of G = sqrt(1+S) - t and H = Psi - c_* t (copy closure, Psi over j <= N-40) ==")
rng = np.random.default_rng(1)
cases = [("record data, f = 1", padded(record, 200), one, 1.0),
         ("zero data, f = 1", np.zeros(200), one, 1.0),
         ("random data in [0,1], bang-bang f", rng.random(200), (rng.random(40) < 0.5).astype(float), 0.25),
         ("binary data 10100000000010101010, f = 1", padded(np.array([float(ch) for ch in "10100000000010101010"]), 200), one, 1.0),
         ("data (1,...,1,3,0,...) outside [0,1], f = 1", padded(np.array([1.0] * 10 + [3.0]), 200), one, 1.0)]
for name, u0, fv, fdt in cases:
    dG, dH, Smax, Pmax, umax = run_monotone(u0, fv, fdt, 10.0, 5e-4, 1, 160)
    print("   %-45s max step increment of G = %+.1e, of H = %+.1e; max S = %.4f, max Psi = %.4f, max u = %.4f"
          % (name, dG, dH, Smax, Pmax, umax))

print("== 5. site-wise margins against 1 + 1.2 sqrt(k+5) (record data and zero data, f = 1, T = 60) ==")
for name, u0 in [("record", padded(record, 200)), ("zero", np.zeros(200))]:
    _, smax, _ = run_sitemax(u0, one, 1.0, 60.0, 1e-3, 1)
    k = np.arange(0, 120)
    ratio = smax[k] / (1 + 1.2 * np.sqrt(k + 5))
    print("   %s data: max_k max_t u_k / (1 + 1.2 sqrt(k+5)) over k < 120 = %.4f (at k = %d)" % (name, ratio.max(), int(np.argmax(ratio))))
