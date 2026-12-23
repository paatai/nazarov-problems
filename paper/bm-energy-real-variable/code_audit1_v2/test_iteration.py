"""Own test of Section 4 (Lemmas 4.1 and 4.2), independent of code_v2.

Functions on X = (0, L) are piecewise constant on a uniform grid with step dx.
The operator P_eps* on odd functions is applied with the exact cell integrals
of the kernel K_eps(x, t) = P_eps(x-t) - P_eps(x+t), averaged also over the
cell of x, so that the discrete operator is symmetric and positive.  The
discrete iteration then satisfies the same algebra as the continuous one.

Reported for each k and eta:
  mono_J : largest increase of J_eps in one step (must be <= 0 up to rounding)
  order  : min over the grid of F^{eps} - F^{2 eps}  (must be >= 0)
  mass   : left side minus right side of (4.4)       (must be <= 0)
  super  : min of g - P_eps*g + eps*eta/x over all eps used (must be >= 0)
  Hg     : -min Hg / (eta + b)
  hu     : -min (hu)' / (eta + b), (hu)' measured as (u - P_d*u)/d, d = 4 dx
  edge   : maximum of g on the last tenth of the window (0 = the window is large enough)
"""
import numpy as np, sys

def primitive2(z, e):
    # second primitive of P_e: G'' = P_e
    return (z*np.arctan(z/e) - 0.5*e*np.log(z*z + e*e))/np.pi

def kernel(n, dx, e):
    """cell-averaged Toeplitz kernel A_m = dx^-1 int int P_e(x-y), cells at distance m"""
    m = np.arange(-1, 2*n + 2)*dx
    G = primitive2(m, e)
    A = (G[2:] - 2*G[1:-1] + G[:-2])/dx      # index m = 0 .. 2n
    return A

class Op:
    def __init__(self, n, dx, e):
        A = kernel(n, dx, e)
        i = np.arange(n)
        self.K = A[np.abs(i[:, None] - i[None, :])] - A[i[:, None] + i[None, :] + 1]
        self.e = e
    def __call__(self, g): return self.K@g

def energy(op, g, dx, Pg=None):
    # E_eps(g) = (1/2eps) int_R g (g - P*g) = (1/eps) int_X g (g - P*g)
    return dx*np.dot(g, g - (op(g) if Pg is None else Pg))/op.e

def run(name, k, x, dx, eta, ms, full=False):
    n = len(x); inv = np.log((x + dx/2)/np.maximum(x - dx/2, 1e-300))/dx
    inv[0] = 2/dx                                   # only a finite stand-in for 1/x in the first cell
    ops = {m: Op(n, dx, 2.0**-m) for m in ms}
    prev = None; worstJ = -1e9; order = 1e9; iters = 0
    mass_k = dx*np.sum(k*inv)
    for m in ms:
        op = ops[m]; e = op.e; F = k.copy(); PF = op(F); J = energy(op, F, dx, PF) + 2*eta*dx*np.sum(F*inv)
        for it in range(200000):
            N = np.maximum(F, PF - e*eta*inv); PF = op(N)
            J1 = energy(op, N, dx, PF) + 2*eta*dx*np.sum(N*inv)
            worstJ = max(worstJ, J1 - J); J = J1
            d = np.max(N - F); F = N; iters += 1
            if d < 1e-12*max(1, F.max()): break
        if prev is not None: order = min(order, np.min(F - prev))
        prev = F
    g = prev
    sup = min(np.min(g - ops[m](g) + ops[m].e*eta*inv) for m in ms)
    # energy E(k)/(4 pi) as the limit of E_eps(k): use the finest eps as a lower bound
    opf = ops[ms[-1]]
    E4pi = energy(opf, k, dx)
    b = dx*np.sum(g*inv)
    mass = b - (mass_k + E4pi/(2*eta))
    # Hilbert transform of the odd g at cell centres, exact for piecewise constants
    ed = np.arange(n + 1)*dx
    xc = x
    lg = np.log(np.abs(xc[:, None] - ed[None, :]))
    lp = np.log(xc[:, None] + ed[None, :])
    Hg = (-(lg[:, 1:] - lg[:, :-1]) - (lp[:, 1:] - lp[:, :-1]))@g/np.pi
    # -(1/pi) int_X g(t)/(x+t) dt from the negative half line (g odd): included above
    u = x*g
    d = 4*dx; A = kernel(n, dx, d); i = np.arange(n)
    Ke = A[np.abs(i[:, None] - i[None, :])] + A[i[:, None] + i[None, :] + 1]
    hu = (u - Ke@u)/d
    core = x < 0.8*x[-1]
    edge = g[x > 0.9*x[-1]].max()                   # > 0: the window is too small (killing at x = L destroys P_e*P_e = P_2e)
    out = dict(k=name, eta=eta, eps=2.0**-ms[-1], it=iters, mono_J=worstJ, order=order, mass=mass, sup=sup,
               b=b, mass_k=mass_k, Hg=-Hg[core].min()/(eta + b), hu=-hu[core].min()/(eta + b), hu_max=hu[core].max(), edge=edge)
    print(' '.join(f"{a}={v}" if isinstance(v, (str, int)) else f"{a}={v:.3g}" for a, v in out.items()), flush=True)
    return x, g, u, hu

def examples(n, L):
    dx = L/n; x = (np.arange(n) + .5)*dx
    rng = np.random.default_rng(1)
    def logspike(c, r, h, q): return h*np.minimum(1, q*np.maximum(0, np.log(r/np.maximum(np.abs(x - c), 1e-12))))
    walk = np.zeros(n); m = int(round(6/dx)); walk[:m] = np.abs(np.cumsum(rng.standard_normal(m)))*0.02
    return x, dx, {
        'spike':  logspike(3, 0.5, 1.0, 0.35)/x,
        'bump0':  np.maximum(0, 1 - np.abs(x - 0.6)/0.5),            # comes close to x = 0
        'jumps':  np.where((x > 2) & (x < 2.6), 0.5, 0) + np.where((x > 4) & (x < 4.2), 0.8, 0),
        'rough':  walk,
        'comb':   sum(logspike(c, 0.05, 0.6, 0.5) for c in np.arange(1.0, 5.0, 0.25)),
    }

if __name__ == '__main__':
    ms = [0, 1, 2, 3, 4, 5]
    x, dx, ks = examples(1600, 16.0)
    print('window (0,16)')
    for name, k in ks.items():
        for q in (0.15, 0.5, 2.0): run(name, k, x, dx, round(q*k.max(), 4), ms)
    print('window (0,32), the cases that reached the end of the first window')
    x, dx, ks = examples(3200, 32.0)
    for name in ('jumps', 'rough', 'comb'): run(name, ks[name], x, dx, round(0.15*ks[name].max(), 4), ms)
