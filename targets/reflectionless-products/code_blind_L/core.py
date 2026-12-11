"""Blind reconstruction L: numerical checks (evidence only).
Phi_1, psi via truncated series + Euler-Maclaurin tail; equilibria by damped Newton."""
import numpy as np

M_TERMS = 60


def _em_tail(fun, ifun, dfun, a):
    # sum_{n>=a} fun(n) ~ int_a^inf fun + fun(a)/2 - fun'(a)/12
    return ifun(a) + fun(a) / 2 - dfun(a) / 12


def Phi1(y, b):
    """1-periodic odd kernel; y array."""
    y = np.asarray(y, dtype=float)
    z = np.mod(y, 1.0)
    out = np.zeros_like(z)
    mask = (z > 0)
    zz = z[mask]
    n = np.arange(M_TERMS)[:, None]
    s = ((zz + n) ** (-b) - (1 - zz + n) ** (-b)).sum(axis=0)
    M = M_TERMS
    f = lambda x: (zz + x) ** (-b) - (1 - zz + x) ** (-b)
    If = lambda x: -((zz + x) ** (1 - b) - (1 - zz + x) ** (1 - b)) / (1 - b)
    df = lambda x: -b * ((zz + x) ** (-b - 1) - (1 - zz + x) ** (-b - 1))
    s = s + _em_tail(f, If, df, M)
    out[mask] = s
    return out


def psi(y, b):
    y = np.asarray(y, dtype=float)
    z = np.mod(y, 1.0)
    n = np.arange(M_TERMS)[:, None]
    zz = z.ravel()
    s = ((zz + n) ** (-b - 1) + (1 - zz + n) ** (-b - 1)).sum(axis=0)
    M = M_TERMS
    f = lambda x: (zz + x) ** (-b - 1) + (1 - zz + x) ** (-b - 1)
    If = lambda x: ((zz + x) ** (-b) + (1 - zz + x) ** (-b)) / b
    df = lambda x: -(b + 1) * ((zz + x) ** (-b - 2) + (1 - zz + x) ** (-b - 2))
    s = s + _em_tail(f, If, df, M)
    return (b * s).reshape(z.shape)


def field(q, c, b):
    D = q[:, None] - q[None, :]
    P = Phi1(D, b)
    np.fill_diagonal(P, 0.0)
    return P @ c


def equilibrium(c, b, q0=None, tol=1e-13, maxit=200):
    c = np.asarray(c, float)
    n = len(c)
    if q0 is None:
        cc = np.cumsum(c) / c.sum()
        q0 = np.concatenate([[0.0], cc[:-1]])
        q0 = q0 + (c / c.sum()) / 2 - c[0] / c.sum() / 2
    q = q0.copy()
    for it in range(maxit):
        E = field(q, c, b)
        if np.max(np.abs(E)) < tol:
            break
        D = q[:, None] - q[None, :]
        Ps = psi(D, b)
        np.fill_diagonal(Ps, 0.0)
        J = Ps * c[None, :]           # dE_s/dq_t = c_t psi
        np.fill_diagonal(J, -(Ps * c[None, :]).sum(axis=1))
        # fix q_0
        dq = np.zeros(n)
        dq[1:] = np.linalg.solve(J[1:, 1:], -E[1:])
        t = 1.0
        while True:
            qn = q + t * dq
            gaps = np.diff(np.concatenate([qn, [qn[0] + 1]]))
            if np.all(gaps > 0) and np.max(np.abs(field(qn, c, b))) < (1 - 0.3 * t) * np.max(np.abs(E)) + 1e-15:
                break
            t /= 2
            if t < 1e-12:
                break
        q = qn
    return q, np.max(np.abs(field(q, c, b)))


def gaps(q):
    return np.diff(np.concatenate([q, [q[0] + 1]]))


def harmonic_eta(q, c, b, r):
    """eta with eta_r=0, eta_{r+1}=1, harmonic elsewhere (conductances c_s c_t psi)."""
    n = len(q)
    D = q[:, None] - q[None, :]
    Ps = psi(D, b)
    np.fill_diagonal(Ps, 0.0)
    C = Ps * c[None, :] * c[:, None]
    L = np.diag(C.sum(axis=1)) - C
    bnd = [r % n, (r + 1) % n]
    I = [s for s in range(n) if s not in bnd]
    eta = np.zeros(n)
    eta[bnd[1]] = 1.0
    rhs = -L[np.ix_(I, bnd)] @ eta[bnd]
    eta[I] = np.linalg.solve(L[np.ix_(I, I)], rhs)
    return eta
