"""Audit B, test 3: Theorem A, Lemma 6.1 and Corollary 8.2 recomputed in the normalised w-plane.
U_c(w) = log|w^3-1| - (3/2) log(|w-w_c|^2 + rho^2) (Proposition 2'), (w_c, rho) = upper half-space coordinates of g(c) in Ch0.
Critical points: h0(w) = J_c(w), J_c(w) = w_c - rho^2/conj(w - w_c), i.e. fixed points of Phi(w) = conj(N/D),
N = conj(w_c) - K w^2, D = 1 - w_c w^2, K = |w_c|^2 + rho^2; they are among the roots of the degree-5 polynomial
E = (w - w_c)(D^2 - conj(w_c) N^2) + rho^2 N^2, solved in 50-digit arithmetic.
Same samples as t2_theoremA.py for equal MODE and seed (the random-number stream is replayed). Evidence only.
Usage: python3 t3_wplane.py MODE n seed"""
import sys
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp
from alib import unif_sphere, rand_rot, normalise, config_from_ball, X_from_ball, ball_from_X, in_Ch0, region, sig, ZW

mp.mp.dps = 50
LBL = ["1", "w", "w2"]


def gamma_point(w, tau):
    P = sig(w); Q = sig(1 / w ** 2)
    p = np.concatenate([[1.0], P]); q = np.concatenate([[1.0], Q])
    ip = -p[0] * q[0] + p[1:] @ q[1:]
    return (np.exp(-tau) * p + np.exp(tau) * q) / np.sqrt(-2 * ip)


def tau_star(w):
    r = abs(w)
    return -0.5 * np.log(2 * r * (1 + r * r) / (1 + r ** 4))


def sample_omega(rng):
    while True:
        r = np.sqrt(rng.uniform()); th = rng.uniform(0, np.pi / 3)
        w = r * np.exp(1j * th)
        if r < 1e-3 or r > 1 - 1e-4 or th < 1e-4 or th > np.pi / 3 - 1e-4:
            continue
        ts = tau_star(w)
        if not in_Ch0(ball_from_X(gamma_point(w, ts))):
            raise RuntimeError("key lemma failed")
        lo = ts - 1.0
        while in_Ch0(ball_from_X(gamma_point(w, lo))):
            lo -= 1.0
        a, b = lo, ts
        for _ in range(60):
            m = 0.5 * (a + b)
            if in_Ch0(ball_from_X(gamma_point(w, m))):
                b = m
            else:
                a = m
        t0 = b
        u = rng.uniform()
        u = u ** 2 if rng.uniform() < 0.3 else (1 - (1 - u) ** 2 if rng.uniform() < 0.5 else u)
        tau = t0 + (ts - t0) * min(max(u, 1e-4), 1 - 1e-4)
        xb = ball_from_X(gamma_point(w, tau))
        if in_Ch0(xb):
            return xb, w


def wc_rho(xg):
    X = X_from_ball(xg)
    a = X[0] - X[3]
    return (X[1] + 1j * X[2]) / a, 1.0 / a


def pmul(a, b):
    out = [mp.mpc(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def padd(a, b):
    n = max(len(a), len(b))
    a = a + [mp.mpc(0)] * (n - len(a)); b = b + [mp.mpc(0)] * (n - len(b))
    return [x + y for x, y in zip(a, b)]


def crit_w(wc, rho):
    """critical points of U_c in the w-plane (list of mpc), Hessian determinants and |Phi(w) - w| residuals."""
    c = mp.mpc(wc.real, wc.imag); r2 = mp.mpf(rho) ** 2
    K = abs(c) ** 2 + r2
    N = [mp.conj(c), mp.mpc(0), -K]                 # ascending coefficients
    D = [mp.mpc(1), mp.mpc(0), -c]
    D2, N2 = pmul(D, D), pmul(N, N)
    E = padd(pmul([-c, mp.mpc(1)], padd(D2, [-mp.conj(c) * x for x in N2])), [r2 * x for x in N2])
    desc = list(reversed(E))
    while abs(desc[0]) < mp.mpf(10) ** (-40) * max(abs(x) for x in desc):
        desc = desc[1:]
    roots = mp.polyroots(desc, maxsteps=400, extraprec=200)
    out = []
    for w in roots:
        Nw = N[0] + N[2] * w ** 2; Dw = D[0] + D[2] * w ** 2
        for _ in range(30):                          # Newton on F(w) = conj(N/D) - w (real 2x2 system)
            Nw = N[0] + N[2] * w ** 2; Dw = D[0] + D[2] * w ** 2
            q = Nw / Dw
            dq = (2 * N[2] * w * Dw - Nw * 2 * D[2] * w) / Dw ** 2
            F = mp.conj(q) - w
            a, b = mp.re(dq), mp.im(dq)
            J = mp.matrix([[a - 1, -b], [-b, -a - 1]])   # d(Re F, Im F)/d(x, y) for F = conj(q(w)) - w
            try:
                st = mp.lu_solve(J, mp.matrix([-mp.re(F), -mp.im(F)]))
            except ZeroDivisionError:
                break
            w = w + mp.mpc(st[0], st[1])
            if abs(mp.mpc(st[0], st[1])) < mp.mpf(10) ** (-45) * (1 + abs(w)):
                break
        Nw = N[0] + N[2] * w ** 2; Dw = D[0] + D[2] * w ** 2
        res = abs(mp.conj(Nw / Dw) - w)
        if res < mp.mpf(10) ** (-30) * (1 + abs(w)):
            if all(abs(w - y) > mp.mpf(10) ** (-20) for y, _, _ in out):
                out.append((w, hess_det(w, c, r2), res))
    return out


def grad_w(w, c, r2):
    F1 = 3 * w ** 2 / (w ** 3 - 1)
    v = w - c
    s = abs(v) ** 2 + r2
    gx = mp.re(F1) - 3 * mp.re(v) / s
    gy = -mp.im(F1) - 3 * mp.im(v) / s
    return gx, gy


def hess_w(w, c, r2):
    F2 = -3 * w * (w ** 3 + 2) / (w ** 3 - 1) ** 2
    v = w - c
    a, b = mp.re(v), mp.im(v)
    s = a * a + b * b + r2
    hxx = mp.re(F2) - 3 / s + 6 * a * a / s ** 2
    hyy = -mp.re(F2) - 3 / s + 6 * b * b / s ** 2
    hxy = -mp.im(F2) + 6 * a * b / s ** 2
    return hxx, hxy, hyy


def hess_det(w, c, r2):
    hxx, hxy, hyy = hess_w(w, c, r2)
    return hxx * hyy - hxy * hxy


def desc_seps(s, crit_all, wc, rho):
    """endpoints of the two descending separatrices of the saddle s (float complex) in the w-plane."""
    c = complex(wc); r2 = rho * rho

    def gradf(w):
        F1 = 3 * w ** 2 / (w ** 3 - 1)
        v = w - c
        sden = abs(v) ** 2 + r2
        return np.array([F1.real - 3 * v.real / sden, -F1.imag - 3 * v.imag / sden])

    others = [y for y in crit_all if abs(y - s) > 1e-12]
    dmin = min([abs(y - s) for y in others] + [abs(z - s) for z in ZW] + [1.0])
    hxx, hxy, hyy = [float(t) for t in hess_w(mp.mpc(s.real, s.imag), mp.mpc(c.real, c.imag), mp.mpf(r2))]
    lam, V = np.linalg.eigh(np.array([[hxx, hxy], [hxy, hyy]]))
    v = V[:, 0]
    stol = min(1e-6, 1e-3 * dmin)               # near the walls a separatrix may pass close to another saddle
    ztol = 1e-3
    out = []
    for sgn in (1, -1):
        x0 = np.array([s.real, s.imag]) + sgn * v * 1e-8 * dmin

        def rhs(t, x):
            g = -gradf(complex(x[0], x[1]))
            n = np.linalg.norm(g)
            return g / n if n > 0 else g
        evs = []
        for z in ZW:
            def ev(t, x, z=z):
                return abs(complex(x[0], x[1]) - z) - ztol
            ev.terminal = True
            evs.append(ev)
        for y in others:
            def ev2(t, x, y=y):
                return abs(complex(x[0], x[1]) - y) - stol
            ev2.terminal = True
            evs.append(ev2)
        sol = solve_ivp(rhs, (0, 40.0), x0, method="DOP853", events=evs, rtol=1e-11, atol=1e-13,
                        max_step=min(0.02, max(0.1 * dmin, 2e-3)))
        lab = "none"
        for k in range(3):
            if len(sol.t_events[k]) > 0:
                lab = LBL[k]
        for j in range(len(others)):
            if len(sol.t_events[3 + j]) > 0:
                lab = "crit"
        out.append(lab)
    return tuple(sorted(out))


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "uniform"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    rng = np.random.default_rng(seed)
    stats = dict(n=0, M1=0, M2=0, region_fail=0, excl_fail=0, s2_150_fail=0, d2_fail=0, d5_fail=0, nondeg_fail=0)
    types = {}
    fails = []
    rho_min, ncrit = 1.0, {}
    for it in range(n):
        if it % 200 == 0:
            print("progress", it, file=sys.stderr, flush=True)
        if mode == "uniform":
            A = unif_sphere(rng, 3)
        elif mode == "cluster":
            A = unif_sphere(rng, 3)
            eps = 10 ** rng.uniform(-2, -0.3)
            rand_rot(rng)
            for k in (1, 2):
                if rng.uniform() < 0.7:
                    v = A[k] - A[0] * (A[0] @ A[k]); v /= np.linalg.norm(v)
                    ang = np.arccos(np.clip(A[0] @ A[k], -1, 1)) * eps
                    A[k] = A[0] * np.cos(ang) + v * np.sin(ang)
        else:
            xb, _ = sample_omega(rng)
            A, _ = config_from_ball(xb)
        gg, M, xc, xg = normalise(A)
        if gg is None:
            continue
        for _ in range(3):                      # replay the random rotations drawn by t2's critical-point solver
            rand_rot(rng)
        wc, rho = wc_rho(xg)
        rho_min = min(rho_min, rho)
        cps = crit_w(wc, rho)
        ncrit[len(cps)] = ncrit.get(len(cps), 0) + 1
        rec = []
        for w, hd, res in cps:
            if abs(hd) < mp.mpf(10) ** (-25):
                stats["nondeg_fail"] += 1
            rec.append(("max" if hd > 0 else "sad", complex(w)))
        stats["n"] += 1
        Mn = sum(1 for r in rec if r[0] == "max")
        regs = sorted((t, region(w)) for t, w in rec)
        if Mn == 1:
            stats["M1"] += 1
            want = sorted([("max", "S0out"), ("sad", "S2in"), ("sad", "S5in")])
        elif Mn == 2:
            stats["M2"] += 1
            want = sorted([("max", "S0out"), ("max", "S0in"), ("sad", "S0in"), ("sad", "S2in"), ("sad", "S5in")])
        else:
            want = None
        if regs != want:
            stats["region_fail"] += 1
            fails.append(("regions", it, regs, wc, rho))
            continue
        for t, w in rec:
            reg = region(w)
            if reg[:2] in ("S1", "S3", "S4"):
                stats["excl_fail"] += 1
            if reg[:2] == "S2" and not (150 < np.degrees(np.angle(w)) % 360 < 180):
                stats["s2_150_fail"] += 1
        allw = [w for _, w in rec]
        ends = {}
        for t, w in rec:
            if t == "sad":
                ends[region(w)] = desc_seps(w, allw, wc, rho)
        if ends.get("S2in") != ("w", "w2"):
            stats["d2_fail"] += 1; fails.append(("d2", it, ends, wc, rho))
        if ends.get("S5in") != ("1", "w2"):
            stats["d5_fail"] += 1; fails.append(("d5", it, ends, wc, rho))
        if Mn == 2:
            key = ends.get("S0in")
            types[key] = types.get(key, 0) + 1
            if key != ("1", "w"):
                fails.append(("dsprime", it, ends, wc, rho))
    print("mode", mode, "n", n, "seed", seed)
    print(stats)
    print("number of critical points:", ncrit, " min rho:", rho_min)
    print("endpoints of delta(s') for M = 2:", types)
    for f in fails[:30]:
        print("FAIL", f)


if __name__ == "__main__":
    main()
