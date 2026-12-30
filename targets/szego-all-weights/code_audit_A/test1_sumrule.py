# Curated by Paata Ivanisvili
# Test 1: the coefficient side sum_n t(w_n) against the spectral side
#   Lambda_A(J)=int log( sqrt(4-x^2)/(2 pi sigma') ) dnu + sum F_A(E_i)
# for half-line matrices with finitely many non-free entries, eigenvalues outside [-2,2] allowed.
# Spectral side computed independently: m-function by backward stripping, eigenvalues by the Jost function.
import numpy as np
from lib_audit import *
rng = np.random.default_rng(5)

def mfun(q, p, zeta):
    lam = zeta + 1 / zeta
    m = -zeta * np.ones_like(lam)
    for n in range(len(q) - 1, -1, -1):
        m = 1 / (q[n] - lam - p[n] ** 2 * m)
    return m

def jost(q, p, z):
    """u_{-1} (p_0:=1) of the solution u_n=z^n at infinity; zeros in the disc = eigenvalues."""
    N = len(q)
    lam = z + 1 / z
    up1 = z ** (N + 1); u = z ** N          # u_{N+1}, u_N free region n>=N
    pp = np.concatenate([[1.0], p, [1.0]])     # pp[n]=p_n, p_0=1, p_{N+1}=1
    # p_n u_{n-1} = (lam-q_n)u_n - p_{n+1}u_{n+1}
    un1, un = up1, u
    for n in range(N, -1, -1):
        qn = q[n] if n < N else 0.0
        um = ((lam - qn) * un - pp[n + 1] * un1) / pp[n] if n >= 0 else None
        un1, un = un, um
    return un  # u_{-1}

def eigs(q, p):
    zs = []
    for s in (1, -1):
        r = 1 - np.geomspace(1e-7, 1 - 0.12, 40000)
        v = np.array([jost(q, p, s * x) * x for x in r])
        for i in range(len(r) - 1):
            if v[i] * v[i + 1] < 0:
                a, b = r[i], r[i + 1]
                fa = v[i]
                for _ in range(80):
                    c = (a + b) / 2
                    fc = jost(q, p, s * c) * c
                    if fa * fc <= 0:
                        b = c
                    else:
                        a, fa = c, fc
                zs.append(s * (a + b) / 2)
    return [z + 1 / z for z in zs]

weights = {'x^2': [0, 0], '(x-1)^2': [1, 1], '(2-x)^2': [2, 2], '(2-x)^4': [2] * 4,
           '(4-x^2)^2': [2, 2, -2, -2], 'x^2(x-1)^4': [0, 0, 1, 1, 1, 1], '1': []}
worst = 0
for name, z in weights.items():
    W = Weight(z)
    for trial in range(4):
        N = 6
        amp = [0.15, 0.5, 0.9, 1.2][trial]
        q = amp * rng.uniform(-1, 1, N)
        p = np.exp(0.5 * amp * rng.uniform(-1, 1, N))
        lhs = Lambda_halfline(W, q, p)
        M = 200000
        th = (np.arange(M) + 0.5) * np.pi / M
        ze = np.exp(-1j * th)               # upper half plane: zeta=e^{-i theta}
        x = 2 * np.cos(th)
        im = mfun(q, p, ze).imag            # pi sigma'
        F0 = np.sum(np.log(2 * np.sin(th) / (2 * im)) * W.Aval(x) * 4 * np.sin(th) ** 2) * (np.pi / M) / (2 * np.pi)
        ev = eigs(q, p)
        rhs = F0 + sum(FA(W, e) for e in ev)
        worst = max(worst, abs(lhs - rhs) / (1 + abs(lhs)))
        print(f"{name:12s} amp={amp:4.2f} #ev={len(ev)} sum t={lhs:.10f} spectral={rhs:.10f} diff={lhs-rhs:.2e}")
print('worst relative difference', worst)
