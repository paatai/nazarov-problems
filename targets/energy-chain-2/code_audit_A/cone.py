# Curated by Paata Ivanisvili
"""Cone estimate (7.1) and the two "elementary" facts used in Section 10, on computed solutions (evidence only).
For the unscaled chain with 0 <= f <= 1 we record for each tau the largest value, over all s, y, X with 2.9 tau <= X - y <= 4 tau, of
    Q_X(s+tau) - Q_y(s) - (X-y)^3/(27 tau^2),
and the total production  int sum_{k in window of l sites} (u_{k-1}-u_k)^2 dr / (l + |I|)  of Lemma 6.1."""
import numpy as np
rng = np.random.default_rng(5)
N, T, dt, sk = 900, 200.0, 0.02, 10


def rhs(u, f):
    d = np.empty_like(u)
    d[0] = f - u[0]*u[1]
    d[1:-1] = u[:-2]**2 - u[1:-1]*u[2:]
    d[-1] = u[-2]**2 - u[-1]**2
    return d


pat = np.array([int(c) for c in '101000000000010101010101010101'], float)
sw = rng.random(4000) < .7
cases = {
    'front (f=1, data 0)': (lambda t, u: 1.0, np.zeros(N)),
    'first-pass pattern, f=1': (lambda t, u: 1.0, np.tile(pat, 30)),
    'random data 0/1, random switching': (lambda t, u: float(sw[int(t/2)]), (rng.random(N) < .7)*1.0),
    'blocks of 60, square wave 40': (lambda t, u: float(int(t/20) % 2 == 0), ((np.arange(N)//60) % 2 == 0)*1.0),
    'data 1, f=0 (rarefaction)': (lambda t, u: 0.0, np.ones(N)),
    'feedback f = 1{u_0 < u_1}': (lambda t, u: float(u[0] < u[1]), np.ones(N)),
}
print('largest value of Q_X(s+tau) - Q_y(s) - tau L((X-y)/tau) for tau = 5, 10, 20, 40, 80; production ratio')
for name, (fun, u) in cases.items():
    steps = int(round(T/dt))
    U, Qm, qm, prod, mprod = [], [], 0.0, np.zeros(N), 0
    for s in range(steps + 1):
        f = fun(s*dt + 1e-9, u)
        if s % sk == 0:
            U.append(u.copy())
            Qm.append(qm)
        prod[1:] += dt*(u[:-1] - u[1:])**2
        k1 = rhs(u, f)
        k2 = rhs(u + .5*dt*k1, f)
        k3 = rhs(u + .5*dt*k2, f)
        k4 = rhs(u + dt*k3, f)
        un = u + dt/6*(k1 + 2*k2 + 2*k3 + k4)
        qm -= dt*f*(u[0] + un[0])
        u = un
    U = np.array(U)
    Q = np.concatenate([np.array(Qm)[:, None], np.array(Qm)[:, None] + np.cumsum(U**2, axis=1)], axis=1)   # column j = site j-1
    M = 600                                       # sites not influenced by the right end up to time T/1.5
    out = []
    for tau in (5, 10, 20, 40, 80):
        m = int(round(tau/(dt*sk)))
        best = -1e9
        for D in range(int(np.ceil(2.9*tau)), int(4*tau) + 1):
            diff = Q[m:, D:M] - Q[:-m, :M-D] - D**3/(27*tau**2)
            best = max(best, diff.max())
        out.append(best)
    l = 100
    c = np.concatenate([[0], np.cumsum(prod[:M])])
    print('%-36s' % name, ' '.join('%8.3f' % o for o in out), '   %.3f' % ((c[l:] - c[:-l]).max()/(l + T)), flush=True)
