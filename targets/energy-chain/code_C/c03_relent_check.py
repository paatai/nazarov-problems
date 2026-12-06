"""c03: checks of the exact identities of constructor C.
(I1) relative entropy, f == c^2, data = c outside a finite set:
     d/dt sum_k (u_k-c)^2 = -c[(u_0-c)^2 + sum_k (u_k-u_{k+1})^2]
(I2) two solutions u,v with the same forcing, e = u - v (finite support of e not needed, l^2):
     d/dt (1/2) sum e_j^2 = sum_j (u_j e_j e_{j+1} - u_{j+1} e_j^2)   (same value with v in place of u)
Checked by finite differences along RK4 trajectories (dt small), and the monotone decrease of V.
"""
import numpy as np
from coreC import run_snaps, rhs

rng = np.random.default_rng(3)
dt = 1e-3

def check_I1(c, N=400, T=20.0):
    u0 = np.full(N, c)
    L = 40
    u0[:L] = rng.random(L)            # perturbation in [0,1] on sites 0..39
    ns = int(T / dt)
    sv = np.full(ns, c)
    S = run_snaps(u0, sv, dt, 10)     # snapshots every 0.01
    V = ((S[:, :N - 60] - c) ** 2).sum(axis=1)
    # predicted derivative
    pred = -c * ((S[:, 0] - c) ** 2 + ((S[:, :N - 61] - S[:, 1:N - 60]) ** 2).sum(axis=1))
    fd = (V[2:] - V[:-2]) / (2 * 10 * dt)
    err = np.abs(fd - pred[1:-1]).max()
    return V[0], V.max(), V[-1], np.diff(V).max(), err, (S[:, :N - 60] - c).__abs__().max(), np.sqrt(V[0])


for c in (1.0, 0.7, 0.3):
    V0, Vmax, VT, dVmax, err, devmax, bound = check_I1(c)
    print("I1 c=%.1f: V(0)=%.4f maxV=%.4f V(T)=%.4f max increment=%.2e |fd-pred|=%.1e ; sup|u-c|=%.4f <= sqrt(V0)=%.4f"
          % (c, V0, Vmax, VT, dVmax, err, devmax, bound))


def check_I2(N=300, T=10.0, s=1.0):
    u0 = rng.random(N); v0 = u0.copy()
    v0[50:90] = rng.random(40)        # e supported on 50..89 initially
    ns = int(T / dt)
    sv = np.full(ns, s)
    U = run_snaps(u0, sv, dt, 10); Vv = run_snaps(v0, sv, dt, 10)
    E = U - Vv
    H = 0.5 * (E[:, :N - 60] ** 2).sum(axis=1)
    Q = (U[:, :N - 61] * E[:, :N - 61] * E[:, 1:N - 60] - U[:, 1:N - 60] * E[:, :N - 61] ** 2).sum(axis=1)
    Qv = (Vv[:, :N - 61] * E[:, :N - 61] * E[:, 1:N - 60] - Vv[:, 1:N - 60] * E[:, :N - 61] ** 2).sum(axis=1)
    fd = (H[2:] - H[:-2]) / (2 * 10 * dt)
    return np.abs(fd - Q[1:-1]).max(), np.abs(Q - Qv).max(), H[0], H.max()


err, sym, H0, Hmax = check_I2()
print("I2: |fd-Q_u|=%.1e, |Q_u-Q_v|=%.1e, (1/2)|e|^2: start %.4f, max %.4f (can grow: fronts)" % (err, sym, H0, Hmax))
