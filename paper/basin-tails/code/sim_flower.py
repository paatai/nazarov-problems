"""Evidence only: trace the descending separatrices of the saddles of U_f, f = g + h, g(z) = z(z^N - r^N), r = 1/2,
with a random polynomial perturbation h, sup_{|z|<=1}|h| <= eps = r^(N+1)/(100 N) (the size allowed in Proposition 3.7
of the paper).
For each k we locate the saddle near the ray arg z = 2 pi k / N by Newton's method on F = f' - conj(z) f, trace both
descending separatrices with an adaptive RK45 integrator (stopping within 0.05 r/N of a zero of f; the zeros of f are
obtained by Newton's method started at the zeros of g), and record which zero each one approaches.
Output: number of saddles k (in the box Q) whose separatrices end at (central zero, ring zero k); -1 if the zeros of f
could not be separated. scale > 1 exceeds the perturbation size covered by Proposition 3.7 (stress test)."""
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(1)


def make(N, scale=1.0):
    r = 0.5
    eps = scale * r ** (N + 1) / (100 * N)
    deg = N + 30
    a = rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1)
    a *= eps / np.sum(np.abs(a))            # sup_{|z|<=1} |h| <= sum |a_k| = eps
    g = np.zeros(N + 2, complex); g[N + 1] = 1; g[1] = -r ** N
    coef = np.zeros(deg + 1, complex); coef[:N + 2] += g; coef += a
    return coef, r, eps


def ev(coef, z):
    p = np.polynomial.polynomial
    f = p.polyval(z, coef)
    d1 = p.polyder(coef)
    fp = p.polyval(z, d1)
    fpp = p.polyval(z, p.polyder(d1))
    return f, fp, fpp


def rhs_factory(coef):
    def rhs(t, Y):
        z = Y[0] + 1j * Y[1]
        f, fp, _ = ev(coef, z)
        X = z - np.conj(fp / f)          # X = -grad U
        X = X / (1 + abs(X))             # time change (orbits unchanged)
        return [X.real, X.imag]
    return rhs


def saddle_newton(coef, z0, it=60):
    z = z0
    for _ in range(it):
        f, fp, fpp = ev(coef, z)
        F = fp - np.conj(z) * f
        dF = fpp - np.conj(z) * fp       # dF/dz
        dFb = -f                          # dF/dzbar
        # solve dF*dz + dFb*conj(dz) = -F (real 2x2 system)
        A = np.array([[(dF + dFb).real, (-dF + dFb).imag * -1], [(dF + dFb).imag, (dF - dFb).real]])
        # derivative wrt dx: dF + dFb ; wrt dy: i dF - i dFb
        J = np.array([[(dF + dFb).real, (1j * dF - 1j * dFb).real], [(dF + dFb).imag, (1j * dF - 1j * dFb).imag]])
        d = np.linalg.solve(J, [-F.real, -F.imag])
        z = z + d[0] + 1j * d[1]
        if abs(d[0]) + abs(d[1]) < 1e-15:
            break
    f, fp, fpp = ev(coef, z)
    w = (fpp / f) - (fp / f) ** 2
    return z, abs(w)


def run(N, scale=1.0):
    coef, r, eps = make(N, scale)
    # zeros of f in |z| < 0.9: Newton from the zeros of g (companion-matrix roots are too inaccurate here)
    zeros = np.concatenate([[0j], r * np.exp(2j * np.pi * np.arange(N) / N)])
    for _ in range(40):
        f0, f1, _ = ev(coef, zeros)
        zeros = zeros - f0 / f1
    if not np.min(np.abs(zeros[:, None] - zeros[None, :]) + np.eye(N + 1)) > 0.5 * r / N:
        return -1                            # Newton from the zeros of g did not separate the zeros of f
    rhs = rhs_factory(coef)
    good = 0
    c = 1 - r * r
    xc = np.log(c / N)
    for k in range(N):
        om = np.exp(2j * np.pi * k / N)
        z0 = om * r * np.exp(xc / N)
        s, aw = saddle_newton(coef, z0)
        vs = N * np.log(s / (r * om))
        inbox = abs(vs.real - xc) < 1 and abs(vs.imag) < 0.5 and aw > 1
        f, fp, fpp = ev(coef, s)
        w = fpp / f - (fp / f) ** 2
        # unstable direction of DX = -Hess U: eigenvector of Hess U for eigenvalue -1-|w|
        H = np.array([[w.real - 1, -w.imag], [-w.imag, -w.real - 1]])
        lam, V = np.linalg.eigh(H)
        u = V[:, 0]
        ends = []
        for sg in (1, -1):
            p = s + sg * 1e-9 * (u[0] + 1j * u[1])

            def near_zero(t, Y):
                z = Y[0] + 1j * Y[1]
                return np.min(np.abs(zeros - z)) - 0.05 * r / N
            near_zero.terminal = True

            def huge_field(t, Y):                # fallback: |X| ~ 1/dist near any simple zero
                z = Y[0] + 1j * Y[1]
                f0, f1, _ = ev(coef, z)
                return 1e5 - abs(z - np.conj(f1 / f0))
            huge_field.terminal = True
            sol = solve_ivp(rhs, (0, 3), [p.real, p.imag], rtol=1e-9, atol=1e-13, events=[near_zero, huge_field],
                            max_step=0.2 * r / N)
            zend = sol.y[0, -1] + 1j * sol.y[1, -1]
            j = np.argmin(np.abs(zeros - zend))
            ends.append((zeros[j], abs(zeros[j] - zend)))
        ring = om * r
        e = sorted(ends, key=lambda t: abs(t[0]))
        ok = inbox and abs(e[0][0]) < 0.25 and abs(e[1][0] - ring) < 3 * r / N and e[0][1] < 0.06 * r / N and e[1][1] < 0.06 * r / N
        good += ok
    return good


if __name__ == '__main__':
    import sys
    import time
    runs = [(30, 1.0), (60, 1.0), (100, 1.0), (100, 30.0), (100, 300.0), (100, 3000.0)]
    if len(sys.argv) > 1:
        runs = [(int(sys.argv[1]), float(sys.argv[2]))]
    for N, sc in runs:
        t0 = time.time()
        good = run(N, sc)
        print('N=%d, perturbation scale %.0f x eps_N: %d of %d saddles join the centre to their ring zero (%.0f s)'
              % (N, sc, good, N, time.time() - t0), flush=True)
