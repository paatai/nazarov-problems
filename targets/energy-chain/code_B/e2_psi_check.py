"""E2: checks for the mass-corrected functional
    Psi(u) = sup_{0<=i<=j} [ sum_{k=i}^j u_k (u_k - 1) - u_{j+1}/2 ]      (u_{-1} = sqrt f)
Claimed (Theorem B2): at every maximizing window, d/dt Psi_{i,j} <= c* ~ 1.1464.
(a) finite-difference check of the exact derivative formula on random states;
(b) random/adversarial bounded states: max over maximizing windows of dPsi_{i,j}/dt;
(c) along trajectories (front, record data, random data): increments of Psi(t).
"""
import numpy as np
from numba import njit
from coreB import rhs, rk4_step


@njit(cache=True)
def psi_max(u, s, nmax):
    """returns (Psi, i, j) over windows with j+1 < len(u), j < nmax."""
    best = -1e300; bi = 0; bj = 0
    cur = -1e300; ci = 0
    for k in range(nmax):
        v = u[k] * (u[k] - 1.0)
        if cur < 0.0:
            cur = v; ci = k
        else:
            cur += v
        val = cur - 0.5 * u[k + 1]
        if val > best:
            best = val; bi = ci; bj = k
    return best, bi, bj


@njit(cache=True)
def dpsi(u, s, i, j):
    """exact d/dt of Psi_{i,j} = sum_{k=i}^j u_k(u_k-1) - u_{j+1}/2."""
    N = u.shape[0]
    du = np.empty(N)
    rhs(u, s, du)
    tot = 0.0
    for k in range(i, j + 1):
        tot += (2.0 * u[k] - 1.0) * du[k]
    tot -= 0.5 * du[j + 1]
    return tot


@njit(cache=True)
def split_bound(u, s, i, j):
    """L + R from the decomposition (dissipation dropped): exact derivative = L + R - diss/2."""
    x = s if i == 0 else u[i - 1]
    A = u[i]
    L = 2 * x * x * A - x * x - 0.5 * A * A
    B = u[j]; z = u[j + 1]; w = u[j + 2]
    R = -2 * B * B * z + 0.5 * B * B + B * z - 0.5 * (B * B - z * w)
    diss = 0.0
    for k in range(i, j):
        diss += (u[k] - u[k + 1]) ** 2
    return L, R, diss


def part_a():
    rng = np.random.default_rng(1)
    err = 0.0; err2 = 0.0
    for trial in range(200):
        N = 30
        u = rng.random(N) * rng.choice([0.5, 1, 2, 4])
        s = rng.random()
        i = rng.integers(0, 20); j = rng.integers(i, 25)
        # finite difference of Psi_{i,j} along the flow
        h = 1e-6
        def P(v):
            return np.sum(v[i:j + 1] * (v[i:j + 1] - 1)) - 0.5 * v[j + 1]
        du = np.empty(N); rhs(u, s, du)
        fd = (P(u + h * du) - P(u - h * du)) / (2 * h)
        ex = dpsi(u, s, i, j)
        L, R, d = split_bound(u, s, i, j)
        err = max(err, abs(fd - ex)); err2 = max(err2, abs(ex - (L + R - 0.5 * d)))
    print("(a) max |finite-diff - exact| = %.2e ; max |exact - (L+R-diss/2)| = %.2e" % (err, err2))


def part_b(ntr=400000, seed=2):
    rng = np.random.default_rng(seed)
    worst = -1e9; wstate = None
    for trial in range(ntr):
        N = 14
        kind = trial % 4
        if kind == 0:
            u = rng.random(N) * rng.choice([1.0, 2.0, 3.0, 6.0])
        elif kind == 1:
            u = rng.choice([0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0], N)
        elif kind == 2:
            u = np.abs(rng.normal(1.0, 1.0, N))
        else:
            u = rng.random(N) ** 3 * 4
        u[-3:] = 0.0
        s = rng.random() ** 0.5
        P, i, j = psi_max(u, s, N - 3)
        val = dpsi(u, s, i, j)
        if val > worst:
            worst = val; wstate = (u.copy(), s, i, j, P)
    print("(b) random states: max dPsi at maximizing window = %.5f" % worst)
    u, s, i, j, P = wstate
    print("    worst state:", np.round(u, 3), "s=%.3f i=%d j=%d Psi=%.3f" % (s, i, j, P))
    return wstate


def local_ascent(wstate, iters=20000, seed=3):
    """hill-climb on the state to maximize dPsi at the (current) maximizing window."""
    rng = np.random.default_rng(seed)
    u, s, i, j, P = wstate
    u = u.copy()
    best = dpsi(u, s, *psi_max(u, s, len(u) - 3)[1:])
    for it in range(iters):
        v = u.copy(); k = rng.integers(0, len(u) - 3)
        v[k] = max(0.0, v[k] + rng.normal(0, 0.1))
        s2 = min(1.0, max(0.0, s + rng.normal(0, 0.02))) if rng.random() < 0.1 else s
        P2, i2, j2 = psi_max(v, s2, len(v) - 3)
        val = dpsi(v, s2, i2, j2)
        if val > best:
            best = val; u = v; s = s2
    P2, i2, j2 = psi_max(u, s, len(u) - 3)
    print("(b') hill-climbed max dPsi = %.5f ; state" % best, np.round(u, 3), "s=%.3f window [%d,%d] Psi=%.3f" % (s, i2, j2, P2))


@njit(cache=True)
def run_psi(u0, sv, dt, nmax, every):
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    ns = sv.shape[0]
    out = np.zeros((ns // every + 1, 4))
    r = 0
    for n in range(ns + 1):
        if n % every == 0 and r < out.shape[0]:
            s = sv[min(n, ns - 1)]
            P, i, j = psi_max(u, s, nmax)
            out[r, 0] = n * dt; out[r, 1] = P; out[r, 2] = dpsi(u, s, i, j); out[r, 3] = u[:nmax].max()
            r += 1
        if n < ns:
            rk4_step(u, sv[n], dt, k1, k2, k3, k4, tmp)
    return out


def part_c():
    dt = 0.002
    cases = {
        "front f=1 zero data": (np.zeros(300), 1.0, 80.0),
        "record data f=1": (np.concatenate([[1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.4119, 0.0001, 0.9784, 0, 0.9999, 0.0659, 0.9965, 0.0785, 0.9607, 0.189], np.zeros(200)]), 1.0, 30.0),
        "101 f=1": (np.concatenate([[1.0, 0, 1], np.zeros(200)]), 1.0, 30.0),
    }
    rng = np.random.default_rng(5)
    for n in range(3):
        cases["random bernoulli data, f=1, seed%d" % n] = (np.concatenate([rng.integers(0, 2, 60).astype(float), np.zeros(240)]), 1.0, 40.0)
    for name, (u0, f, T) in cases.items():
        ns = int(T / dt)
        out = run_psi(u0.astype(float), np.full(ns, np.sqrt(f)), dt, len(u0) - 30, 5)
        inc = np.diff(out[:, 1]) / np.diff(out[:, 0])
        print("(c) %-34s Psi max %.4f | max dPsi(window) %.4f | max increment rate %.4f | max u %.4f" %
              (name, out[:, 1].max(), out[:, 2].max(), inc.max(), out[:, 3].max()))


if __name__ == "__main__":
    part_a()
    ws = part_b()
    local_ascent(ws)
    part_c()
