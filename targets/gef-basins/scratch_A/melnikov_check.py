"""
Numerical sanity check of the Melnikov identity used in constructor_A.md, Lemma 3.2:

    X_f(p) ^ d/dt [p^u(f+th) - p^s(f+th)]_{t=0}
        = int_{-inf}^{inf} e^{-2 tau} Im( G(gamma) * conj((h/f)'(gamma)) ) d tau,

for a saddle connection gamma of the gradient flow dZ/dtau = X_f(Z) = Z - conj(f'/f)(Z),
with G = f'/f - conj(z), wedge a^b = Im(conj(a) b), gamma(0) = p on the level {U = ell}.

Exact connections are produced by real-coefficient polynomials: then U(conj z) = U(z), the
real axis is invariant, and between a saddle s1 on R whose unstable direction is R
(U_xx < -2) and the next real critical point s2 which is a saddle with stable direction R
(U_xx > 0), with no zero of f in between, the real segment is a saddle connection.
The perturbation h = i z^j breaks the symmetry and splits the connection.
Numerics are evidence only.
"""
import numpy as np
from math import factorial
from scipy.integrate import solve_ivp

rng = np.random.default_rng(12345)
N = 40
coef = rng.standard_normal(N + 1) / np.sqrt([float(factorial(k)) for k in range(N + 1)])


def poly_eval(c, z):
    return np.polyval(c[::-1], z)


def deriv(c):
    return np.array([k * c[k] for k in range(1, len(c))]) if len(c) > 1 else np.zeros(1)


def make(cf):
    c0 = np.asarray(cf, dtype=complex)
    c1 = deriv(c0)
    c2 = deriv(c1)
    f = lambda z: poly_eval(c0, z)
    fp = lambda z: poly_eval(c1, z)
    fpp = lambda z: poly_eval(c2, z)
    return f, fp, fpp


def U_of(f, z):
    return np.log(abs(f(z))) - abs(z) ** 2 / 2


def X_of(f, fp, z):
    return z - np.conj(fp(z) / f(z))


def DX_of(f, fp, fpp, z):
    # X = z - conj(g), g = f'/f;  dX(v) = v - conj(g'(z) v)
    gp = fpp(z) / f(z) - (fp(z) / f(z)) ** 2
    # real 2x2 matrix of v -> v - conj(gp v)
    a, b = gp.real, gp.imag
    # conj(gp v) = (a vx - b vy) - i(b vx + a vy)
    M = np.array([[1 - a, b], [b, 1 + a]])
    return M


def newton_crit(f, fp, fpp, z0, it=60):
    z = complex(z0)
    for _ in range(it):
        Xv = X_of(f, fp, z)
        M = DX_of(f, fp, fpp, z)
        dz = np.linalg.solve(M, np.array([Xv.real, Xv.imag]))
        z = z - complex(dz[0], dz[1])
        if abs(dz[0]) + abs(dz[1]) < 1e-15:
            break
    return z


def branch_point(f, fp, fpp, s, kind, sign_ref, ell, eps=1e-6):
    """kind='u': descending separatrix (unstable branch), integrate forward to level ell.
    kind='s': ascending separatrix (stable branch), integrate backward to level ell.
    sign_ref: complex direction used to pick the branch (choose eigenvector w with Re(w conj(sign_ref))>0)."""
    M = DX_of(f, fp, fpp, s)
    ev, evec = np.linalg.eig(M)
    idx = np.argmax(ev.real) if kind == 'u' else np.argmin(ev.real)
    w = complex(evec[0, idx].real, evec[1, idx].real)
    w /= abs(w)
    if (w * np.conj(sign_ref)).real < 0:
        w = -w
    z0 = s + eps * w
    direction = 1.0 if kind == 'u' else -1.0

    def rhs(tau, y):
        z = complex(y[0], y[1])
        v = direction * X_of(f, fp, z)
        return [v.real, v.imag]

    def ev_level(tau, y):
        return U_of(f, complex(y[0], y[1])) - ell
    ev_level.terminal = True
    sol = solve_ivp(rhs, [0, 200], [z0.real, z0.imag], method='DOP853', rtol=1e-13, atol=1e-15,
                    events=ev_level)
    if sol.status != 1:
        raise RuntimeError('level not reached')
    y = sol.y_events[0][0]
    return complex(y[0], y[1])


def main():
    f, fp, fpp = make(coef)
    # real critical points: F(x) = f'(x) - x f(x) on R (real polynomial)
    c = coef.astype(float)
    cfp = deriv(c)
    Fpoly = np.zeros(N + 2)
    Fpoly[:len(cfp)] += cfp
    Fpoly[1:N + 2] -= c
    roots = np.roots(Fpoly[::-1])
    xr = np.sort(roots[np.abs(roots.imag) < 1e-9].real)
    xr = xr[np.abs(xr) < 3.0]
    zeros = np.roots(c[::-1])
    real_zeros = np.sort(zeros[np.abs(zeros.imag) < 1e-9].real)

    def Uxx(x):
        # d^2/dx^2 log|f(x)| - 1
        fx, f1, f2 = f(x).real, fp(x).real, fpp(x).real
        return (f2 * fx - f1 ** 2) / fx ** 2 - 1.0

    info = [(x, Uxx(x)) for x in xr]
    print('real critical points (x, U_xx):')
    for x, u in info:
        print(f'   {x: .6f}  {u: .4f}  ({"saddle, unstable along R" if u < -2 else ("saddle, stable along R" if u > 0 else "local max")})')
    pairs = []
    for i in range(len(info) - 1):
        (x1, u1), (x2, u2) = info[i], info[i + 1]
        no_zero = not np.any((real_zeros > min(x1, x2)) & (real_zeros < max(x1, x2)))
        if no_zero and ((u1 < -2 and u2 > 0) or (u1 > 0 and u2 < -2)):
            pairs.append((x1, x2) if u1 < -2 else (x2, x1))
    print('connections found (s1 -> s2):', pairs)
    results = []
    for (x1, x2) in pairs:
        s1, s2 = complex(x1), complex(x2)
        U1, U2 = U_of(f, s1), U_of(f, s2)
        ell = 0.5 * (U1 + U2)
        dirn = complex(np.sign(x2 - x1))
        # point p on the connection at level ell
        p0 = branch_point(f, fp, fpp, s1, 'u', dirn, ell)
        # connection trajectory with tau=0 at p0 : integrate backward and forward from p0
        def rhs(tau, y):
            z = complex(y[0], y[1])
            v = X_of(f, fp, z)
            return [v.real, v.imag]
        T = 40.0
        solb = solve_ivp(rhs, [0, -T], [p0.real, p0.imag], method='DOP853', rtol=1e-13, atol=1e-16, dense_output=True)
        solf = solve_ivp(rhs, [0, T], [p0.real, p0.imag], method='DOP853', rtol=1e-13, atol=1e-16, dense_output=True)
        for j in range(3):
            hc = np.zeros(j + 1, dtype=complex)
            hc[j] = 1j
            hfun = lambda z: poly_eval(hc, z)
            hpfun = lambda z: poly_eval(deriv(hc), z) if j > 0 else 0.0 * z

            def integrand(tau, z):
                G = fp(z) / f(z) - np.conj(z)
                Fp = (hpfun(z) * f(z) - hfun(z) * fp(z)) / f(z) ** 2
                return np.exp(-2 * tau) * (G * np.conj(Fp)).imag

            taus_b = np.linspace(-T, 0, 400001)
            taus_f = np.linspace(0, T, 400001)
            zb = solb.sol(taus_b); zb = zb[0] + 1j * zb[1]
            zf = solf.sol(taus_f); zf = zf[0] + 1j * zf[1]
            Mb = np.trapezoid(integrand(taus_b, zb), taus_b)
            Mf = np.trapezoid(integrand(taus_f, zf), taus_f)
            Mint = Mb + Mf
            tail_b = abs(integrand(-T, zb[0]))
            # splitting by finite differences
            dlt = 1e-4
            D = []
            for t in (dlt, -dlt):
                ct = coef.astype(complex).copy()
                ct[:j + 1] += t * hc
                ft, fpt, fppt = make(ct)
                s1t = newton_crit(ft, fpt, fppt, s1)
                s2t = newton_crit(ft, fpt, fppt, s2)
                pu = branch_point(ft, fpt, fppt, s1t, 'u', dirn, ell)
                ps = branch_point(ft, fpt, fppt, s2t, 's', -dirn, ell)
                D.append(pu - ps)
            Dp = (D[0] - D[1]) / (2 * dlt)
            Xp = X_of(f, fp, p0)
            wedge = (np.conj(Xp) * Dp).imag
            results.append((x1, x2, j, wedge, Mint, tail_b))
            print(f'pair ({x1:.4f}->{x2:.4f}), h = i z^{j}:  X(p)^Delta\'(0) = {wedge:.10e},  Melnikov integral = {Mint:.10e},  rel.diff = {abs(wedge-Mint)/abs(Mint):.2e}  (integrand at tau=-T: {tail_b:.1e})')
    return results


if __name__ == '__main__':
    main()
