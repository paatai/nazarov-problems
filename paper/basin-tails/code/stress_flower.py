"""Evidence only: stress test of the flower configuration of Proposition 3.7 under large perturbations, with each
perturbation h normalised by its true sup norm on the closed unit disc, sup_{|z|<=1}|h| = s eps_N, eps_N = r^(N+1)/(100N),
r = 1/2. By the maximum principle this sup norm is the maximum of |h| on |z| = 1, evaluated at 2^14 equally spaced points.

Part 1 recomputes the six perturbations of sim_flower.py (same random stream) and prints their true sup norms on the closed
unit disc and their maxima on the circle |z| = 0.47, divided by s eps_N (sim_flower.py normalises by sum_k |h_k| instead).

Part 2 traces separatrices for f = g + h, g(z) = z(z^N - r^N), s = 3000, N in {20, 40, 100}, and three types of h:
  const     the constant e^{i theta}, theta = 2 pi j/8, j = 0, ..., 7;
  blaschke  e^{i theta} (z - a)/(1 - conj(a) z), theta = 2 pi j/8, where a = r e^{x_*/N} is the saddle of the model U_g in
            the sector of the positive axis; Taylor polynomial of degree N + 60 (|a| < 0.48, so on |z| <= 1 the truncation
            error is below 0.48^(N+60));
  iid       independent standard complex Gaussian coefficients, degree N + 30 (the type of sim_flower.py), three draws.
Since g(omega z) = omega g(z), for the first two types the sector of a and the phase are the only free parameters, and
only the phase matters. The zeros of f in |z| < 0.9 are found by Newton's method started at the zeros of g and at the
companion-matrix roots, and their number is checked against N + 1 (Rouche on |z| = 0.9). Saddles and separatrices are
computed as in sim_flower.py. A saddle k counts if it lies in omega^k phi(Q) and its two descending separatrices end at the
zero o of f of smallest modulus and at the zero within 3r/N of r omega^k. The output also gives |o|.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from sim_flower import ev, rhs_factory, saddle_newton

R = 0.5
NPTS = 2 ** 14
S = 3000.0


def circle_max(h, rad=1.0):
    k = np.arange(len(h))
    return np.abs(np.fft.fft(h * rad ** k, max(NPTS, 8 * len(h)))).max()


def table1_norms():
    rng = np.random.default_rng(1)
    out = []
    for N, sc in [(30, 1.0), (60, 1.0), (100, 1.0), (100, 30.0), (100, 300.0), (100, 3000.0)]:
        deg = N + 30
        eps = sc * R ** (N + 1) / (100 * N)
        a = rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1)
        a *= eps / np.sum(np.abs(a))
        out.append((N, sc, circle_max(a) / eps, circle_max(a, 0.47) / eps))
    return out


def model_saddle_x(N):
    c = 1 - R * R
    ell = np.log(c / N)
    f = lambda x: N * np.exp(x) / (1 - np.exp(x)) - 1 + R * R * np.exp(2 * x / N)
    return brentq(f, ell - 1, ell + 1)


def perturbation(kind, N, j):
    if kind == 'const':
        h = np.array([np.exp(2j * np.pi * j / 8)])
    elif kind == 'blaschke':
        a = R * np.exp(model_saddle_x(N) / N)
        n = np.arange(1, N + 61)
        h = np.concatenate([[-a], a ** (n - 1) * (1 - a * a)]) * np.exp(2j * np.pi * j / 8)
    else:
        rng = np.random.default_rng(100 * N + j)
        h = rng.normal(size=N + 31) + 1j * rng.normal(size=N + 31)
    return h * (S * R ** (N + 1) / (100 * N) / circle_max(h))


def zeros_of(coef, N):
    cand = [np.concatenate([[0j], R * np.exp(2j * np.pi * np.arange(N) / N)])]
    try:
        rts = np.roots(coef[::-1])
        cand.append(rts[np.isfinite(rts) & (np.abs(rts) < 0.95)])
    except np.linalg.LinAlgError:
        pass
    z = np.concatenate(cand)
    with np.errstate(all='ignore'):
        for _ in range(100):
            f0, f1, _ = ev(coef, z)
            z = z - f0 / f1
        f0, f1, _ = ev(coef, z)
        z = z[np.isfinite(z) & (np.abs(z) < 0.9) & (np.abs(f0 / f1) < 1e-12)]
    zs = []
    for w in z[np.argsort(np.abs(z))]:
        if all(abs(w - u) > 1e-8 for u in zs):
            zs.append(w)
    return np.array(zs)


def count(coef, N, zeros):
    r = R
    rhs = rhs_factory(coef)
    o = zeros[np.argmin(np.abs(zeros))]
    ell = np.log((1 - r * r) / N)
    good = 0
    for k in range(N):
        om = np.exp(2j * np.pi * k / N)
        s, aw = saddle_newton(coef, om * r * np.exp(ell / N))
        vs = N * np.log(s / (r * om))
        inbox = abs(vs.real - ell) < 1 and abs(vs.imag) < 0.5 and aw > 1
        if not inbox:
            continue
        f, fp, fpp = ev(coef, s)
        w = fpp / f - (fp / f) ** 2
        H = np.array([[w.real - 1, -w.imag], [-w.imag, -w.real - 1]])
        u = np.linalg.eigh(H)[1][:, 0]
        ends = []
        for sg in (1, -1):
            p = s + sg * 1e-9 * (u[0] + 1j * u[1])

            def near_zero(t, Y):
                return np.min(np.abs(zeros - (Y[0] + 1j * Y[1]))) - 0.05 * r / N
            near_zero.terminal = True

            def huge_field(t, Y):
                z = Y[0] + 1j * Y[1]
                f0, f1, _ = ev(coef, z)
                return 1e5 - abs(z - np.conj(f1 / f0))
            huge_field.terminal = True
            sol = solve_ivp(rhs, (0, 3), [p.real, p.imag], rtol=1e-9, atol=1e-13, events=[near_zero, huge_field],
                            max_step=0.2 * r / N)
            zend = sol.y[0, -1] + 1j * sol.y[1, -1]
            j = np.argmin(np.abs(zeros - zend))
            ends.append((zeros[j], abs(zeros[j] - zend)))
        hit_o = [e for e in ends if e[0] == o]
        other = [e for e in ends if e[0] != o]
        good += (len(hit_o) == 1 and len(other) == 1 and abs(other[0][0] - om * r) < 3 * r / N
                 and hit_o[0][1] < 0.06 * r / N and other[0][1] < 0.06 * r / N)
    return good, abs(o)


def run(kind, N, j):
    h = perturbation(kind, N, j)
    coef = np.zeros(max(N + 2, len(h)), complex)
    coef[N + 1] = 1
    coef[1] = -R ** N
    coef[:len(h)] += h
    zeros = zeros_of(coef, N)
    if len(zeros) != N + 1:
        return None, len(zeros), None
    good, mod_o = count(coef, N, zeros)
    return good, len(zeros), mod_o


if __name__ == '__main__':
    import sys
    import time
    if len(sys.argv) == 1:
        print('Part 1: the six perturbations of sim_flower.py (Table 1), normalised there by sum_k |h_k| = s eps_N')
        for N, sc, m1, m47 in table1_norms():
            print('  N=%3d s=%5.0f: sup_{|z|<=1}|h| = %.3f s eps_N, max_{|z|=0.47}|h| = %.4f s eps_N'
                  % (N, sc, m1, m47))
        print()
        print('Part 2: s = 3000, h normalised by sup_{|z|<=1}|h| = s eps_N; saddles joining o to their ring zero')
    Ns = [int(a) for a in sys.argv[1:]] or [20, 40, 100]
    for N in Ns:
        for kind, js in [('const', range(8)), ('blaschke', range(8)), ('iid', range(3))]:
            for j in js:
                t0 = time.time()
                good, nz, mod_o = run(kind, N, j)
                lab = ('theta = 2pi*%d/8' % j) if kind != 'iid' else ('draw %d' % (j + 1))
                if good is None:
                    print('  N=%3d %-8s %-16s: %d zeros in |z|<0.9, not N+1; not traced' % (N, kind, lab, nz),
                          flush=True)
                else:
                    print('  N=%3d %-8s %-16s: %3d of %3d saddles; |o| = %.3f (%.0f s)'
                          % (N, kind, lab, good, N, mod_o, time.time() - t0), flush=True)
