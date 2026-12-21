"""Evidence only: the robust star of claim G4 for moderate N, with a random polynomial perturbation.

f = z^N - R^N + h, where h is a random polynomial of degree 3N with sup_{|z|<=R+1/2} |h| <= eta_rel * R^N
(guaranteed by the triangle inequality on the coefficients).  The script
  * finds the critical point m of U = log|f| - |z|^2/2 near 0 and checks |w| < 1 (local maximum);
  * finds the N saddles near the model positions R exp((x_c + i pi (2k+1))/N) and checks |w| > 1;
  * finds the N zeros near R omega^k by Newton;
  * traces, for every saddle, both descending separatrices (they must end at two consecutive zeros) and
    the inward ascending separatrix (it must converge to m).
If all checks pass, every one of the N zeros is the end of a descending separatrix of a saddle whose
ascending separatrix starts at m, so M(m) >= N (Lemma 4.6 of blind_reconstruction_A.md, or [P, Lemma sides]).

Run: nice -n 10 python3 star_sim.py
"""
import numpy as np


def make_f(N, R, eta_rel, rng, mono=None):
    """mono=None: random h with random moduli and phases; mono=j: h = eta_rel R^N e^{i alpha} (z/S)^j."""
    D = 3 * N
    S = R + 0.5
    if mono is None:
        c = rng.standard_normal(D + 1) + 1j * rng.standard_normal(D + 1)
        c /= S ** np.arange(D + 1)
        c *= eta_rel * R**N / np.sum(np.abs(c) * S ** np.arange(D + 1))  # sum_k |c_k| S^k = eta_rel R^N
    else:
        c = np.zeros(D + 1, dtype=complex)
        c[mono] = eta_rel * R**N * np.exp(2j * np.pi * rng.random()) / S**mono
    p = np.zeros(D + 1, dtype=complex)  # ascending coefficients
    p[: D + 1] += c
    p[N] += 1.0
    p[0] -= R**N
    P0 = p[::-1]  # numpy.polyval order
    P1 = np.polyder(P0)
    P2 = np.polyder(P1)
    return P0, P1, P2


def ev(P, z):
    return np.polyval(P, z)


def newton_crit(Ps, z, iters=60):
    """Newton for G(z) = f'/f - conj(z) = 0 (critical points of U); dG/dz = w, dG/dzbar = -1."""
    P0, P1, P2 = Ps
    for _ in range(iters):
        f, f1, f2 = ev(P0, z), ev(P1, z), ev(P2, z)
        L = f1 / f
        G = L - np.conj(z)
        a = f2 / f - L**2
        b = -1.0
        # solve a*v + b*conj(v) = -G for v = p + i q
        A = np.array([[(a + b).real, (1j * (a - b)).real], [(a + b).imag, (1j * (a - b)).imag]])
        rhs = np.array([-G.real, -G.imag])
        p, q = np.linalg.solve(A, rhs)
        z = z + p + 1j * q
        if abs(p + 1j * q) < 1e-15 * max(1, abs(z)):
            break
    f, f1, f2 = ev(P0, z), ev(P1, z), ev(P2, z)
    return z, f2 / f - (f1 / f) ** 2


def newton_zero(Ps, z, iters=60):
    P0, P1, _ = Ps
    for _ in range(iters):
        dz = ev(P0, z) / ev(P1, z)
        z = z - dz
        if np.all(np.abs(dz) < 1e-15 * np.maximum(1, np.abs(z))):
            break
    return z


def grad(Ps, z):
    P0, P1, _ = Ps
    return np.conj(ev(P1, z) / ev(P0, z)) - z


def trace(Ps, z0, sign, targets, tol, hmax, nmax=400000):
    """Unit-speed RK4 for dz/ds = sign * gradU/|gradU|; stops when within tol of a target."""
    z = z0.copy()
    alive = np.ones(z.shape, bool)
    hit = -np.ones(z.shape, int)

    def F(zz):
        g = sign * grad(Ps, zz)
        return g / np.abs(g)

    for _ in range(nmax):
        if not alive.any():
            break
        zz = z[alive]
        d = np.min(np.abs(zz[:, None] - targets[None, :]), axis=1)
        h = np.minimum(hmax, 0.25 * d)
        k1 = F(zz)
        k2 = F(zz + 0.5 * h * k1)
        k3 = F(zz + 0.5 * h * k2)
        k4 = F(zz + h * k3)
        zz = zz + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        z[alive] = zz
        dist = np.abs(zz[:, None] - targets[None, :])
        j = np.argmin(dist, axis=1)
        done = dist[np.arange(len(zz)), j] < tol
        idx = np.flatnonzero(alive)
        hit[idx[done]] = j[done]
        alive[idx[done]] = False
    return hit


def run(N, R, eta_rel, seed, mono=None):
    rng = np.random.default_rng(seed)
    Ps = make_f(N, R, eta_rel, rng, mono)
    kappa = R**2 / N
    xc = np.log(kappa / (1 - kappa))
    m, wm = newton_crit(Ps, 0.0 + 0.0j)
    k = np.arange(N)
    zeros = newton_zero(Ps, R * np.exp(2j * np.pi * k / N))
    sad = []
    ws = []
    for kk in k:
        s, w = newton_crit(Ps, R * np.exp((xc + 1j * np.pi * (2 * kk + 1)) / N))
        sad.append(s)
        ws.append(w)
    sad, ws = np.array(sad), np.array(ws)
    spacing = 2 * np.pi * R / N
    ok_zero_distinct = len(np.unique(np.round(zeros / spacing * 1e3))) == N
    zp = ws / np.abs(ws)
    up = np.exp(-0.5j * np.angle(ws))  # Hess eigvector for eigenvalue -1+|w| (>0): ascending
    dn = 1j * up  # descending direction
    eps = 1e-6 * spacing
    hit_d1 = trace(Ps, sad + eps * dn, -1, zeros, 0.02 * spacing, 0.02 * spacing)
    hit_d2 = trace(Ps, sad - eps * dn, -1, zeros, 0.02 * spacing, 0.02 * spacing)
    inward = np.where(np.real(np.conj(up) * sad) < 0, 1, -1)  # choose the branch pointing to smaller |z|
    hit_a = trace(Ps, sad + inward * eps * up, +1, np.array([m]), 1e-3 * abs(sad[0]), 0.02 * spacing)
    ends = set(hit_d1.tolist()) | set(hit_d2.tolist())
    consecutive = all({hit_d1[i], hit_d2[i]} == {i, (i + 1) % N} for i in range(N))
    passed = (abs(wm) < 1 and np.abs(ws).min() > 1 and ok_zero_distinct and consecutive
              and len(ends - {-1}) == N and int((hit_a == 0).sum()) == N)
    return passed, (f"N={N:3d} R={R:7.4f} eta_rel*N={eta_rel * N:8.1e} h={'random' if mono is None else 'z^%d' % mono:7s} "
                    f"seed={seed} |m|={abs(m):.1e} |w(m)|={abs(wm):.1e} min|w(s)|={np.abs(ws).min():6.2f} "
                    f"consec={consecutive} zeros_reached={len(ends - {-1})} asc_to_m={int((hit_a == 0).sum())} "
                    f"PASS={passed}")


if __name__ == "__main__":
    for N in (24, 40):
        for R in (0.5, np.sqrt(N) / 3):
            for c in (1e-3, 1e-1, 1.0, 10.0):
                for mono in (None, 1, 2, N // 2, N - 1, N, N + 1, 2 * N):
                    ok, line = run(N, R, c / N, seed=7, mono=mono)
                    if mono is None or not ok or c >= 1.0:
                        print(line, flush=True)
