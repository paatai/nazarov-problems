"""Numerical sanity (evidence only): random perturbations f = g + h, h(z) = sum_{k<=12} c_k z^k scaled so that
sum |c_k| R^k = eps (hence sup_{|z|<=R}|h| <= eps).  Locate saddles near the certified boxes by Newton on
F(z) = f'(z) - conj(z) f(z) and trace separatrices (DOP853 on the arclength-normalised field).
Usage: python3 trace_sanity.py D|B eps ntrials"""
import sys
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(12345)


def make(which, eps):
    K = 12
    c = rng.standard_normal(K + 1) + 1j * rng.standard_normal(K + 1)
    R = 3.0 if which == "D" else 3.5
    c *= eps / np.sum(np.abs(c) * R ** np.arange(K + 1))
    hc = c
    h1c = np.array([k * hc[k] for k in range(1, K + 1)])
    h2c = np.array([k * (k - 1) * hc[k] for k in range(2, K + 1)])
    pv = lambda cc, z: np.polyval(cc[::-1], z) if len(cc) else 0 * z
    if which == "D":
        C = 41 / 20
        def f012(z):
            E = np.exp(z ** 4 / 5)
            q = z * z - C
            P1, P2 = 4 * z ** 3 / 5, 12 * z * z / 5
            return (q * E + pv(hc, z), (2 * z + q * P1) * E + pv(h1c, z),
                    (2 + 4 * z * P1 + q * P2 + q * P1 * P1) * E + pv(h2c, z))
    else:
        def f012(z):
            E = np.exp(z)
            return z * E + pv(hc, z), (1 + z) * E + pv(h1c, z), (2 + z) * E + pv(h2c, z)
    return f012


def grad(f012, z):
    f, f1, _ = f012(z)
    return np.conj(f1 / f) - z


def wfun(f012, z):
    f, f1, f2 = f012(z)
    return f2 / f - (f1 / f) ** 2


def newton_crit(f012, z):
    for _ in range(60):
        g = grad(f012, z)
        w = wfun(f012, z)
        # Jacobian of (U_x, U_y): [[Re w - 1, -Im w], [-Im w, -Re w - 1]]
        J = np.array([[w.real - 1, -w.imag], [-w.imag, -w.real - 1]])
        d = np.linalg.solve(J, [g.real, g.imag])
        z = z - (d[0] + 1j * d[1])
        if abs(d[0] + 1j * d[1]) < 1e-15:
            break
    return z


def trace(f012, z0, sign, stop, tmax=60.0):
    def rhs(t, y):
        z = y[0] + 1j * y[1]
        v = sign * grad(f012, z)
        v = v / abs(v)
        return [v.real, v.imag]
    ev = lambda t, y: stop(y[0] + 1j * y[1])
    ev.terminal = True
    sol = solve_ivp(rhs, (0, tmax), [z0.real, z0.imag], method="DOP853", rtol=1e-11, atol=1e-13, events=ev, max_step=0.01)
    return sol.y[0, -1] + 1j * sol.y[1, -1]


def separatrices(f012, s, sign):
    """sign=-1 descending (eigenvalue -1-|w| of Hess), +1 ascending."""
    w = wfun(f012, s)
    Hm = np.array([[w.real - 1, -w.imag], [-w.imag, -w.real - 1]])
    ev, V = np.linalg.eigh(Hm)
    v = V[:, 0] if sign < 0 else V[:, 1]
    v = v[0] + 1j * v[1]
    return [s + 1e-6 * v, s - 1e-6 * v]


def run(which, eps, n):
    out = []
    for t in range(n):
        f012 = make(which, eps)
        if which == "D":
            zeros = [np.sqrt(41 / 20), -np.sqrt(41 / 20)]
            stopz = lambda z: min(abs(z - zeros[0]), abs(z - zeros[1])) - 0.02
            res = []
            for s0 in (0.2677668j, -0.2677668j):
                s = newton_crit(f012, s0)
                ends = [trace(f012, p, -1, stopz) for p in separatrices(f012, s, -1)]
                res.append((s, sorted(np.sign(e.real) for e in ends), [round(abs(e - zeros[0 if e.real > 0 else 1]), 3) for e in ends]))
            ok = all(r[1] == [-1.0, 1.0] for r in res)
            out.append(ok)
            print("trial %d: saddles %s ; desc. ends sides %s ; dist to zero %s ; double edge: %s" % (
                t, [np.round(r[0], 6) for r in res], [r[1] for r in res], [r[2] for r in res], ok))
        else:
            mx = newton_crit(f012, (1 + np.sqrt(5)) / 2)
            s = newton_crit(f012, (1 - np.sqrt(5)) / 2)
            stopm = lambda z: abs(z - mx) - 0.01
            ends = [trace(f012, p, +1, stopm) for p in separatrices(f012, s, +1)]
            ok = all(abs(e - mx) < 0.02 for e in ends)
            out.append(ok)
            print("trial %d: saddle %s, max %s, |w(max)| %.4f ; asc. ends %s ; bridge: %s" % (
                t, np.round(s, 6), np.round(mx, 6), abs(wfun(f012, mx)), np.round(ends, 4), ok))
    print("SUMMARY %s eps=%g: %d/%d trials show the configuration" % (which, eps, sum(out), n))


if __name__ == "__main__":
    run(sys.argv[1], float(sys.argv[2]), int(sys.argv[3]))
