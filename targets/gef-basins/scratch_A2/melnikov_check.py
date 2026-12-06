"""Numerical sanity check of the first-variation formula (Lemma 3.2 of constructor_A2.md).

Toy: f(z) = ((z-1)^2+0.09)((z+1)^2+0.09) (real coefficients), U = log|f| - |z|^2/2, F = -grad U = z - conj(f'/f).
The real axis is invariant; s1 = 0 is a saddle (U_xx(0) < -2) and the real segment from s1 to the saddle s2 ~ 0.95
(local min of U on R) is a saddle-saddle connection.  Perturb f -> f + eps*P and measure the splitting
d(eps) = sigma_u - sigma_s on the vertical section Re z = x0 (n = i, since F(x0) > 0).
Prediction: d'(0) = M(P)/|F(x0)|, M(P) = Im int e^{-2t} (P/f)'(gamma(t)) gamma'(t) dt, gamma(0) = x0.
"""
import numpy as np
from numpy.polynomial import polynomial as Pl
from scipy.integrate import solve_ivp

f0 = Pl.polymul([1.0 + 0.09, -2.0, 1.0], [1.0 + 0.09, 2.0, 1.0])  # coefficients, increasing degree
X0 = 0.5


def make(eps, Pc):
    c = np.array(f0, dtype=complex)
    Pc = np.array(Pc, dtype=complex)
    n = max(len(c), len(Pc))
    c = np.pad(c, (0, n - len(c)))
    c = c + eps * np.pad(Pc, (0, n - len(Pc)))
    d1 = Pl.polyder(c)
    d2 = Pl.polyder(d1)
    f = lambda z: Pl.polyval(z, c)
    fp = lambda z: Pl.polyval(z, d1)
    fpp = lambda z: Pl.polyval(z, d2)
    F = lambda z: z - np.conj(fp(z) / f(z))
    g1 = lambda z: fpp(z) / f(z) - (fp(z) / f(z)) ** 2  # (f'/f)'
    DF = lambda z, v: v - np.conj(g1(z) * v)  # real-linear differential of F
    return f, fp, F, DF


def jac(DF, z):
    c1 = DF(z, 1.0)
    c2 = DF(z, 1j)
    return np.array([[c1.real, c2.real], [c1.imag, c2.imag]])


def newton(F, DF, z):
    for _ in range(60):
        J = jac(DF, z)
        r = F(z)
        dz = np.linalg.solve(J, -np.array([r.real, r.imag]))
        z = z + dz[0] + 1j * dz[1]
        if abs(dz[0]) + abs(dz[1]) < 1e-15:
            break
    return z


def hit_section(F, z0, sign):
    def rhs(t, y):
        w = F(y[0] + 1j * y[1]) * sign
        return [w.real, w.imag]
    ev = lambda t, y: y[0] - X0
    ev.terminal = True
    sol = solve_ivp(rhs, [0, 200], [z0.real, z0.imag], method='DOP853', rtol=1e-13, atol=1e-15, events=ev)
    return sol.y_events[0][0][1]


def splitting(eps, Pc, h=1e-7):
    f, fp, F, DF = make(eps, Pc)
    s1 = newton(F, DF, 0.0 + 0j)
    s2 = newton(F, DF, 0.95 + 0j)
    w, V = np.linalg.eig(jac(DF, s1))
    eu = V[:, np.argmax(w.real)]
    eu = eu if eu[0] > 0 else -eu
    w2, V2 = np.linalg.eig(jac(DF, s2))
    es = V2[:, np.argmin(w2.real)]
    es = es if es[0] < 0 else -es
    su = hit_section(F, s1 + h * (eu[0] + 1j * eu[1]), +1)
    ss = hit_section(F, s2 + h * (es[0] + 1j * es[1]), -1)
    return su - ss, s1, s2


def melnikov(Pc, T=40.0, n=400001):
    f, fp, F, DF = make(0.0, [0])
    Pc = np.array(Pc, dtype=complex)
    P = lambda z: Pl.polyval(z, Pc)
    Pp = lambda z: Pl.polyval(z, Pl.polyder(Pc)) if len(Pc) > 1 else 0 * z
    dPf = lambda z: Pp(z) / f(z) - P(z) * fp(z) / f(z) ** 2
    rhs = lambda t, y: [F(y[0] + 0j).real]
    tf = np.linspace(0, T, n)
    tb = np.linspace(0, -T, n)
    yf = solve_ivp(rhs, [0, T], [X0], t_eval=tf, method='DOP853', rtol=1e-13, atol=1e-15).y[0]
    # relative accuracy only: x(t) -> s1 = 0 exponentially and is multiplied by e^{-2t} in the integrand
    yb = solve_ivp(rhs, [0, -T], [X0], t_eval=tb, method='DOP853', rtol=1e-13, atol=1e-300).y[0]
    t = np.concatenate([tb[::-1], tf[1:]])
    x = np.concatenate([yb[::-1], yf[1:]])
    integrand = np.imag(np.exp(-2 * t) * dPf(x + 0j) * F(x + 0j))
    M = np.trapezoid(integrand, t)
    return M / abs(F(X0 + 0j))


if __name__ == '__main__':
    d0, s1, s2 = splitting(0.0, [0])
    print("eps=0: splitting %.3e, s1=%s, s2=%s" % (d0, s1, s2))
    for name, Pc in [("P=1", [1]), ("P=i", [1j]), ("P=i z", [0, 1j]), ("P=(1+2i) z^2", [0, 0, 1 + 2j])]:
        pred = melnikov(Pc)
        fd = []
        for e in [1e-4, 1e-5]:
            dp, _, _ = splitting(e, Pc)
            dm, _, _ = splitting(-e, Pc)
            fd.append((dp - dm) / (2 * e))
        print("%-14s predicted d'(0) = % .8f   finite differences: % .8f (eps=1e-4), % .8f (eps=1e-5)"
              % (name, pred, fd[0], fd[1]))
