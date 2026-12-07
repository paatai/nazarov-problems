"""Critical points of V_a(z) = sum log|z-a_i| - (N/2) log(1+|z|^2) on the Riemann sphere (numerical evidence only).

Critical points in C are the solutions of conj(z) = R(z), R = p'/(N p - z p'); they are fixed points of the
holomorphic map Q = Rbar o R, so we take the roots of z*B(z) - A(z) (Q = A/B) as candidates and polish them by
Newton's method on the real 2x2 system.  The point infinity is critical iff R(inf) = inf (i.e. sum a_i = 0 when
no a_i is infinite).  Points a_i equal to infinity are passed as None (then p has degree N-1).
"""
import numpy as np
from numpy.polynomial import polynomial as P


def polys(a):
    N = len(a)
    fin = [x for x in a if x is not None]
    p = np.array([1.0 + 0j])
    for x in fin:
        p = P.polymul(p, np.array([-x, 1.0]))
    dp = P.polyder(p)
    zdp = P.polymulx(dp)
    den = N * p - np.pad(zdp, (0, len(p) - len(zdp))) if len(zdp) <= len(p) else None
    if den is None:
        den = P.polysub(N * p, zdp)
    return p, dp, P.polytrim(den, 1e-300)


def R(z, a):
    p, dp, den = polys(a)
    return P.polyval(z, dp) / P.polyval(z, den)


def Rprime(z, a):
    p, dp, den = polys(a)
    num = P.polyval(z, dp)
    d = P.polyval(z, den)
    return (P.polyval(z, P.polyder(dp)) * d - num * P.polyval(z, P.polyder(den))) / d ** 2


def grad_dz(z, a):
    """dV/dz = (1/2)(sum 1/(z-a_i) - N conj(z)/(1+|z|^2))."""
    N = len(a)
    L = sum(1.0 / (z - x) for x in a if x is not None)
    return 0.5 * (L - N * np.conj(z) / (1 + abs(z) ** 2))


def hess_ratio(z, a):
    """|V_zz| / |V_zzbar| at z (equals |R'(z)| at critical points)."""
    N = len(a)
    Lp = -sum(1.0 / (z - x) ** 2 for x in a if x is not None)
    Vzz = 0.5 * Lp + 0.5 * N * np.conj(z) ** 2 / (1 + abs(z) ** 2) ** 2
    Vzzb = -0.5 * N / (1 + abs(z) ** 2) ** 2
    return abs(Vzz) / abs(Vzzb)


def critical_points(a, tol=1e-9):
    p, P1, P2 = polys(a)
    n = max(len(P1), len(P2)) - 1
    c1 = np.conj(np.pad(P1, (0, n + 1 - len(P1))))
    c2 = np.conj(np.pad(P2, (0, n + 1 - len(P2))))
    A = np.zeros(1, complex)
    B = np.zeros(1, complex)
    for k in range(n + 1):
        term = P.polymul(P.polypow(P1, k), P.polypow(P2, n - k))
        A = P.polyadd(A, c1[k] * term)
        B = P.polyadd(B, c2[k] * term)
    F = P.polysub(P.polymulx(B), A)
    F = F / np.max(np.abs(F))
    roots = P.polyroots(P.polytrim(F, 1e-14))
    out = []
    for z in roots:
        if not np.isfinite(z):
            continue
        # Newton polish on real system g(x,y) = (Re, Im) of dV/dz
        for _ in range(60):
            g = grad_dz(z, a)
            h = 1e-7 * max(1.0, abs(z))
            gx = (grad_dz(z + h, a) - grad_dz(z - h, a)) / (2 * h)
            gy = (grad_dz(z + 1j * h, a) - grad_dz(z - 1j * h, a)) / (2 * h)
            J = np.array([[gx.real, gy.real], [gx.imag, gy.imag]])
            try:
                d = np.linalg.solve(J, [-g.real, -g.imag])
            except np.linalg.LinAlgError:
                break
            z = z + d[0] + 1j * d[1]
            if abs(d[0] + 1j * d[1]) < 1e-15 * max(1, abs(z)):
                break
        if abs(grad_dz(z, a)) * (1 + abs(z) ** 2) < tol and all(x is None or abs(z - x) > 1e-6 for x in a):
            if all(abs(z - w) > 1e-7 * max(1, abs(z)) for w in out):
                out.append(z)
    return out


def classify(a):
    cps = critical_points(a)
    res = []
    for z in cps:
        r = hess_ratio(z, a)
        res.append((z, r, 'max' if r < 1 else 'saddle'))
    fin = [x for x in a if x is not None]
    if len(fin) == len(a) and abs(sum(fin)) < 1e-12:
        N = len(a)
        r = abs(sum(x * x for x in fin)) / N
        res.append((np.inf, r, 'max' if r < 1 else 'saddle'))
    return res


if __name__ == '__main__':
    rng = np.random.default_rng(1)
    # 1. |R'| = |V_zz/V_zzbar| at critical points, and conj(z) = R(z)
    for N in [3, 4, 5, 7]:
        a = list(rng.normal(size=N) + 1j * rng.normal(size=N))
        cps = critical_points(a)
        M = sum(hess_ratio(z, a) < 1 for z in cps)
        S = len(cps) - M
        err = max(abs(np.conj(z) - R(z, a)) for z in cps)
        err2 = max(abs(abs(Rprime(z, a)) - hess_ratio(z, a)) for z in cps)
        print(f"N={N}: #crit={len(cps)} M={M} S={S} S-(N+M-2)={S-(N+M-2)}  max|zbar-R|={err:.1e}  max||R'|-ratio|={err2:.1e}")
    # 2. N=3 family {-t,0,t}
    for t in [0.5, 1.0, 1.2, 1.3, np.sqrt(3), 3.0]:
        res = classify([-t, 0.0, t])
        print('t=%.3f' % t, [(np.round(z, 4), round(r, 4), ty) for z, r, ty in res])
    # 3. degenerate maximum candidate {+-1/sqrt3, +-i}
    a = [1 / np.sqrt(3), -1 / np.sqrt(3), 1j, -1j]
    print('degenerate candidate: |R\'(0)| =', abs(Rprime(0.0, a)), ' grad at 0 =', abs(grad_dz(0.0, a)))
    V = lambda z: sum(np.log(abs(z - x)) for x in a) - 2 * np.log(1 + abs(z) ** 2)
    th = np.linspace(0, 2 * np.pi, 721)
    for r in [1e-1, 3e-2, 1e-2]:
        print('  r=%g  max_{|z|=r} V(z)-V(0) = %.3e' % (r, max(V(r * np.exp(1j * x)) - V(0.0) for x in th)))
