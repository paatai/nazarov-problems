"""Numerical test of Theorem 1 (polynomial growth for tau-Leja sequences).

Sets are given by a grid on the outer boundary Gamma, parametrised by the exterior conformal map
(equilibrium measure uniform in theta), and the capacity.  For every n:
  M_n = max_Gamma log|w_n| - n log cap,
  m_n = min_k ( log|w_n'(x_k)| - (n-1) log cap ),
  Lebesgue constant at selected n.
Choice rules: 'leja' (tau=1, refined maximum), and adversaries for tau < 1 that choose among
admissible grid points (|w_n| >= tau max):
  'close'  : the admissible point closest to an earlier point,
  'left'   : the admissible point with smallest parameter,
  'bad'    : the admissible point (out of a sample) that makes the next maximum largest.
"""
import sys
import numpy as np


def make_set(name, G):
    """returns grid points on Gamma, capacity, a refine function (parameter -> point) and the parameters"""
    th = 2 * np.pi * (np.arange(G) + .5) / G
    if name == 'circle':
        f = lambda t: np.exp(1j * t); cap = 1.
    elif name == 'curve':                       # Psi(w) = w + .2/w + .15/w^2, univalent in |w| >= 1
        f = lambda t: np.exp(1j * t) + .2 * np.exp(-1j * t) + .15 * np.exp(-2j * t); cap = 1.
    elif name == 'ellipse':
        f = lambda t: np.exp(1j * t) + .5 * np.exp(-1j * t); cap = 1.
    elif name == 'interval':
        th = np.pi * (np.arange(G) + .5) / G
        th = np.concatenate([[0.], th, [np.pi]])
        f = lambda t: np.cos(t); cap = .5
    elif name == 'two':                         # {x : 0 <= x^2+x <= 2} = [-2,-1] u [0,1], masses 1/2
        s = np.pi * (np.arange(G // 2) + .5) / (G // 2)
        s = np.concatenate([[0.], s, [np.pi]])
        u = 1 + np.cos(s)                       # x^2 + x = u in [0,2]
        x = np.concatenate([(-1 + np.sqrt(1 + 4 * u)) / 2, (-1 - np.sqrt(1 + 4 * u)) / 2])
        th = np.arange(len(x)).astype(float)
        f = None; cap = np.sqrt(.5)
        return x.astype(complex), cap, None, th
    elif name == 'three':                       # T(x)=x^3-3x in [-1,2]: masses 2/3 and 1/3
        from numpy.polynomial import polynomial as P
        s = np.pi * (np.arange(G // 3) + .5) / (G // 3)
        s = np.concatenate([[0.], s, [np.pi]])
        u = .5 + 1.5 * np.cos(s)
        xs = []
        for v in u:
            r = P.polyroots([-v, -3, 0, 1]); xs.append(np.sort(r.real))
        x = np.array(xs).T.ravel(); th = np.arange(len(x)).astype(float)
        cap = (.75) ** (1 / 3)
        return x.astype(complex), cap, None, th
    return f(th).astype(complex), cap, f, th


def run(name, tau, rule, nmax, G, seed=0, leb=(), x0=None):
    z, cap, f, th = make_set(name, G)
    rng = np.random.default_rng(seed)
    lc = np.log(cap)
    F = np.zeros(len(z))
    X = np.zeros(nmax, complex)
    D = np.zeros(nmax)                          # log|w_n'(x_k)| - (n-1) log cap
    out = []
    for n in range(nmax):
        if n == 0:
            p = z[0] if x0 is None else x0
        else:
            m = F.max()
            if rule == 'leja':
                i = int(F.argmax())
                if f is not None:               # refine on the continuous parameter by golden section
                    a, b = th[max(i - 1, 0)], th[min(i + 1, len(th) - 1)]
                    if name in ('circle', 'curve', 'ellipse') and i in (0, len(th) - 1):
                        a, b = th[i] - 2 * np.pi / G, th[i] + 2 * np.pi / G
                    val = lambda t: np.log(np.maximum(np.abs(f(t) - X[:n]), 1e-300)).sum()
                    g = (np.sqrt(5) - 1) / 2
                    c, d = b - g * (b - a), a + g * (b - a)
                    vc, vd = val(c), val(d)
                    for _ in range(40):
                        if vc > vd:
                            b, d, vd = d, c, vc; c = b - g * (b - a); vc = val(c)
                        else:
                            a, c, vc = c, d, vd; d = a + g * (b - a); vd = val(d)
                    t = (a + b) / 2
                    p = f(t) if val(t) > F[i] + n * lc else z[i]
                else:
                    p = z[i]
            else:
                adm = np.nonzero(F >= m + np.log(tau))[0]
                if rule == 'close':
                    d = np.min(np.abs(z[adm][:, None] - X[None, :n]), axis=1) if n * len(adm) < 4e7 else np.abs(z[adm] - X[n - 1])
                    p = z[adm[int(np.argmin(d))]]
                elif rule == 'left':
                    p = z[adm[0]]
                elif rule == 'bad':
                    s = adm if len(adm) <= 48 else rng.choice(adm, 48, replace=False)
                    best, p = -np.inf, z[s[0]]
                    for i in s:
                        v = (F + np.log(np.maximum(np.abs(z - z[i]), 1e-300)))[::4].max()
                        if v > best:
                            best, p = v, z[i]
                elif rule == 'random':
                    p = z[rng.choice(adm)]
        lz = np.log(np.maximum(np.abs(z - p), 1e-300)) - lc
        F = F + lz
        if n > 0:
            dx = np.log(np.abs(X[:n] - p)) - lc
            D[:n] += dx
            D[n] = dx.sum()
        X[n] = p
        N = n + 1
        if N in leb:
            L = np.zeros(len(z)); W = F + N * lc
            for k in range(0, N, 64):
                kk = slice(k, min(k + 64, N))
                L += np.exp(W[:, None] - np.log(np.maximum(np.abs(z[:, None] - X[None, kk]), 1e-300)) - (D[kk] + (N - 1) * lc)[None, :]).sum(1)
            near = np.zeros(len(z), bool)
            out.append((N, F.max(), D[:N].min(), np.log(np.nanmax(L[np.isfinite(L)]))))
        elif N > 1 and (N & (N - 1)) == 0:
            out.append((N, F.max(), D[:N].min(), np.nan))
    return X, out


if __name__ == "__main__":
    np.seterr(all='ignore')
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 1024
    G = int(sys.argv[2]) if len(sys.argv) > 2 else 16384
    leb = (15, 31, 63, 127, 255, 511, 1023)
    print("columns: n, M_n = log(max|w_n|/cap^n), m_n = min_k log(|w_n'(x_k)|/cap^(n-1)), log Lambda_n;  log n for comparison")
    jobs = [('circle', 1., 'leja'), ('curve', 1., 'leja'), ('ellipse', 1., 'leja'), ('interval', 1., 'leja'), ('two', 1., 'leja'), ('three', 1., 'leja')]
    for tau in (.5, .1):
        for name in ('circle', 'interval'):
            for rule in ('close', 'left', 'bad', 'random'):
                jobs.append((name, tau, rule))
    if len(sys.argv) > 3:
        jobs = [j for j in jobs if j[0] in sys.argv[3].split(',') and j[2] in sys.argv[4].split(',')]
    for name, tau, rule in jobs:
        X, out = run(name, tau, rule, nmax, G, leb=leb)
        print(f"{name:9s} tau={tau:4.2f} {rule:7s} " + "  ".join("n=%d: M=%.2f m=%.2f L=%s (log n %.1f)" % (o[0], o[1], o[2], ('%.2f' % o[3]) if o[3] == o[3] else '-', np.log(o[0])) for o in out if o[3] == o[3]))
        sys.stdout.flush()
