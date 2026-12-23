"""Own test of Section 6.2 on a normalized block J = [1, 2) (|J| = 1), independent of code_v2.

Omega is given by its mean values on the 2^N0 smallest cells.  Everything else
follows the text: w(I) = <Omega>_I + e_I, maximal heavy cells c with |c| >= 2^-n,
r_c = ell(x_c), the measure of Lemma 6.1 (exact, by piecewise linear functions),
the potential with the kernel Phi, and the regular part of its (h.)'.
"""
import numpy as np, sys

# ---------- Lemma 6.1, exact: total mass as a piecewise linear function of t ----------
def node(S1, S2):
    """S1, S2 = (breakpoints s, values) of the total masses of the halves; result: same for the parent"""
    s = np.union1d(S1[0], S2[0])
    v = np.interp(s, *S1) + np.interp(s, *S2)
    return (s - v, v), (s, v)

def tree_measure(V):
    """V: values on 2^m leaves. Returns mu on the leaves (Lemma 6.1 with t = 0)."""
    m = int(np.log2(len(V))); assert 2**m == len(V)
    big = 10*(len(V) + 1)*(V.max() + 1)
    # leaf: mass (V - t)_+ ; the breakpoints reach far to the left so that interpolation never extrapolates
    lev = [[(np.array([-big, v, big]), np.array([v + big, 0., 0.])) for v in V]]
    aux = []
    for _ in range(m):
        cur = lev[-1]; nxt = []; a = []
        for i in range(0, len(cur), 2):
            f, g = node(cur[i], cur[i + 1]); nxt.append(f); a.append(g)
        lev.append(nxt); aux.append(a)
    # top down: parameter t of a node -> parameter t + z(t) of its halves
    t = np.array([0.0])
    for a in reversed(aux):
        new = np.empty(2*len(t))
        for i, ti in enumerate(t):
            s, v = a[i]
            si = np.interp(ti, s - v, s)
            new[2*i] = new[2*i + 1] = si
        t = new
    return np.maximum(V - t, 0)

def check_tree(V, mu):
    m = int(np.log2(len(V))); pot = np.zeros(len(V)); masses = []
    for l in range(m + 1):
        M = mu.reshape(2**l, -1).sum(axis=1); masses.append(M); pot += np.repeat(M, 2**(m - l))
    # beta: |c|-mean and the oscillations
    v = V.copy(); osc = []
    while len(v) > 1:
        osc.append(np.abs(v[::2] - v[1::2])/2); v = (v[::2] + v[1::2])/2
    e = np.sqrt(sum((o**2).sum() for o in osc))
    return (pot - V).min(), np.max(np.abs((pot - V)[mu > 1e-13*max(1, mu.max())]), initial=0), (mu.sum()/(V.mean() + e) if V.max() > 0 else 0.0)

# ---------- the kernel Phi and the regular part R of |D| Phi = pi delta + R ----------
def bump(s):
    f = lambda z: np.where(z > 0, np.exp(-1/np.maximum(z, 1e-300)), 0)
    return f(1 - s)/(f(1 - s) + f(s))
def chi(x): return bump(np.abs(x) - 1)
def Phi(x):
    a = np.maximum(np.abs(x), 1e-300); return chi(x)*np.log(4/a)*(a < 2)
def psi(x):                      # Phi - (1/2) log(1 + x^-2), smooth
    a = np.abs(x); aa = np.maximum(a, 1e-12)
    inner = np.log(4) - .5*np.log(1 + a*a)
    return np.where(a <= 1, inner, Phi(aa) - .5*np.log1p(1/aa**2))
def make_R():
    y = np.linspace(0, 60, 6001)
    # |D| psi (y) = (1/pi) int_0^inf (2 psi(y) - psi(y+r) - psi(y-r)) / r^2 dr ; graded mesh in r
    r = np.concatenate([np.linspace(0, 4, 4001)[1:] - .0005, np.geomspace(4, 4e4, 20001)])
    w = np.concatenate([np.full(4000, .001), np.gradient(r[4000:])])
    out = np.empty_like(y)
    for i, yy in enumerate(y):
        f = (2*psi(yy) - psi(yy + r) - psi(yy - r))/r**2
        out[i] = (f*w).sum()/np.pi + 2*psi(yy)/4e4/np.pi
    return y, out - 1/(1 + y*y)
yR, RR = make_R()
farR = RR[-1]*yR[-1]**2
def R(y):
    a = np.abs(y); return np.where(a < 60, np.interp(a, yR, RR), farR/np.maximum(a, 1)**2)

# ---------- the construction ----------
def construct(om, eta, n, name):
    N0 = int(np.log2(len(om)))
    av = [None]*(N0 + 1); av[N0] = om
    for l in range(N0 - 1, -1, -1): av[l] = (av[l + 1][::2] + av[l + 1][1::2])/2
    e2 = [None]*(N0 + 1); e2[N0] = np.zeros(2**N0)
    for l in range(N0 - 1, -1, -1):
        D = np.abs(av[l + 1][::2] - av[l + 1][1::2])/2
        e2[l] = D**2 + e2[l + 1][::2] + e2[l + 1][1::2]
    w = [av[l] + np.sqrt(e2[l]) for l in range(N0 + 1)]
    cells = []; covered = np.zeros(1, bool)
    for l in range(n + 1):
        if l: covered = np.repeat(covered, 2)
        new = (~covered) & (w[l] >= eta*2.0**-l)
        cells += [(l, i) for i in np.nonzero(new)[0]]; covered = covered | new
    if not cells: print(name, 'no heavy cells'); return
    L = np.array([2.0**-l for l, i in cells]); xc = 1 + np.array([(i + .5)*2.0**-l for l, i in cells])
    ell = lambda x: np.max(L[None]*(1 + np.abs(np.atleast_1d(x)[:, None] - xc[None])/L[None])**-1.5, axis=1)
    rc = ell(xc); sJ = (L**2).sum()
    wc = np.array([w[l][i] for l, i in cells])
    h = 2.0**-N0; leafx = 1 + (np.arange(2**N0) + .5)*h
    F = np.zeros(2**N0); mus = []; worst = [1e9, 0, 0]
    for (l, i), r in zip(cells, rc):
        a, b = i << (N0 - l), (i + 1) << (N0 - l)
        mu = tree_measure(om[a:b]); mus.append((a, b, mu))
        c1, c2, c3 = check_tree(om[a:b], mu)
        worst = [min(worst[0], c1), max(worst[1], c2), max(worst[2], c3)]
    # potential at the cell centres: cell-averaged kernel for the nearest cells
    for (a, b, mu), r in zip(mus, rc):
        lo = max(0, int(a - 2*r/h) - 2); hi = min(2**N0, int(b + 2*r/h) + 2)
        X = leafx[lo:hi]; T = leafx[a:b]; keep = mu > 0
        if not keep.any(): continue
        d = np.abs(X[:, None] - T[keep][None])
        K = Phi(np.maximum(d, h/4)/r)
        K = np.where(d < h/4, np.log(4*r/(h/2)) + 1, K)      # exact mean of the logarithm over the own cell
        F[lo:hi] += (K@mu[keep])/np.log(2)
    hm = np.zeros(2**N0, bool)
    for a, b, mu in mus: hm[a:b] = True
    margin = (F - om)[hm].min(); light = av[n][~covered].max(initial=0)*2.0**n/eta        # (6.5): means over the cells of length 2^-n
    # regular part of (h Omega_1)', on a grid that also leaves the block
    X = np.concatenate([np.linspace(.5, 2.5, 1501), xc, xc + rc, xc - rc, leafx[::max(1, 2**N0//1024)]])
    reg = np.zeros(len(X)); S = np.zeros(len(X))
    for (a, b, mu), r, l, x0 in zip(mus, rc, L, xc):
        keep = mu > 0; T = leafx[a:b][keep]
        reg += (R((X[:, None] - T[None])/r)@mu[keep])/r/np.log(2)
        S += l*r/(r*r + (X - x0)**2)
    # (6.7), (6.8)
    tt = np.concatenate([np.linspace(-3, 6, 4001), leafx[::max(1, 2**N0//2048)]]); et = ell(tt)
    ss = rng.integers(0, len(tt), (2, 40000)); d = np.abs(tt[ss[0]] - tt[ss[1]]) + 1e-300
    q8 = (et[ss[1]]/np.maximum(et[ss[0]], et[ss[0]]**.4*d**.6)).max()
    qs = []
    for x0 in np.concatenate([xc[rng.integers(0, len(xc), 12)], rng.uniform(.5, 2.5, 8)]):
        u = np.concatenate([-np.geomspace(1e-7, 1e4, 4000)[::-1], np.geomspace(1e-7, 1e4, 4000)])
        E = ell(x0 + u); f = E/(E**2 + u**2); qs.append(np.trapezoid(f, u))
    print(f"{name:9s} eta={eta} heavy={len(L):4d} |c| in [2^{np.log2(L.min()):.0f},2^{np.log2(L.max()):.0f}] s_J={sJ:.2e} r_c/|c|<={(rc/L).max():.1f}"
          f" | w/(eta|c|)<={(wc/(eta*L)).max():.2f}(4) | tree: slack {worst[0]:.1e} compl {worst[1]:.1e} mass/w {worst[2]:.3f}(1)"
          f" | Om1-1-<Om> on heavy >= {margin:.2e}, light max<Om>/(eta 2^-n)={light:.2f}(1)"
          f" | reg part of (hOm1)' in [{reg.min()/eta:.2f},{reg.max()/eta:.2f}]eta | (6.9) sum<={S.max():.2f} | (6.7) {q8:.2f}(3) | (6.8) {max(qs):.2f}", flush=True)
    return reg.min()/eta

def stress(rng, trials=300):
    """(6.7), (6.8), (6.9) for disjoint dyadic cells of up to 40 different sizes that accumulate at a point"""
    w7 = w8 = w9 = 0
    for _ in range(trials):
        cells = set()
        for i in range(3, int(rng.integers(6, 44))):
            for _ in range(rng.integers(0, 4)):
                k = int(2.0**i/3 + rng.choice([-1, 1])*2.0**rng.uniform(0, 6)); cells.add((i, k))
        keep = []                                         # keep the maximal ones, so that the cells are disjoint
        for i, k in sorted(cells):
            if not any((k >> (i - a)) == b for a, b in keep if a <= i): keep.append((i, k))
        if not keep: continue
        c0 = 1/3; L = np.array([2.0**-i for i, k in keep]); X = np.array([(k + .5)*2.0**-i - c0 for i, k in keep])
        ell = lambda x: np.max(L[None]*(1 + np.abs(np.atleast_1d(x)[:, None] - X[None])/L[None])**-1.5, axis=1)
        rc = ell(X); g = np.concatenate([-np.geomspace(1e-14, 1, 400), np.geomspace(1e-14, 1, 400), X]); eg = ell(g)
        a, b = rng.integers(0, len(g), (2, 5000)); d = np.abs(g[a] - g[b]) + 1e-300
        w7 = max(w7, (eg[b]/np.maximum(eg[a], eg[a]**.4*d**.6)).max())
        w9 = max(w9, (L[None]*rc[None]/(rc[None]**2 + (g[:, None] - X[None])**2)).sum(1).max())
        for x0 in rng.choice(g, 4):
            u = np.concatenate([-np.geomspace(1e-16, 1e3, 1500)[::-1], np.geomspace(1e-16, 1e3, 1500)])
            E = ell(x0 + u); w8 = max(w8, np.trapezoid(E/(E*E + u*u), u))
    print(f"stress test, {trials} families on up to 40 scales: (6.7) {w7:.2f} (must be <= 3), (6.8) {w8:.2f}, (6.9) {w9:.2f}", flush=True)

if __name__ == '__main__':
    rng = np.random.default_rng(7)
    stress(rng)
    # Lemma 6.1 alone
    bad = 0
    for _ in range(400):
        m = rng.integers(0, 7); V = rng.exponential(size=2**m)*(rng.random(2**m) < rng.choice([.1, .5, 1.]))
        mu = tree_measure(V); a, b, c = check_tree(V, mu); bad = max(bad, -a, b, c - 1)
    print(f"Lemma 6.1, 400 random trees: largest violation of (6.1), of the complementarity and of the mass bound: {bad:.1e}")
    N0 = 12; n = 10; h = 2.0**-N0; x = 1 + (np.arange(2**N0) + .5)*h
    spike = lambda c, r, q: q*np.maximum(0, np.log(r/np.maximum(np.abs(x - c), h/2/np.e)))
    worst = 0
    for eta in (1.0, 0.2):
        A = eta
        fam = {
         'spikes': A*.004*sum(spike(c, .02, 1.) for c in rng.uniform(1.1, 1.9, 12)),
         'onespike': A*.02*spike(1.37, .2, 1.),
         'noise': A*.01*np.abs(np.repeat(rng.standard_normal(2**9), 2**(N0 - 9))),
         'jump': A*np.where((x > 1.3) & (x < 1.302), .05, 0) + A*np.where((x > 1.5) & (x < 1.51), .004, 0),
         'geometric': A*sum(2.0**-i*.6*np.where(np.abs(x - 1.5 - 2.0**-(i - 2)*.3) < 2.0**-(i + 3), 1, 0) for i in range(4, 9)),
         'martingale': A*.012*np.exp(np.repeat(np.cumsum(rng.standard_normal(2**8)), 2**(N0 - 8))*.05),
        }
        for name, om in fam.items():
            c = construct(om, eta, n, name); worst = min(worst, c or 0)
    print('smallest value of (regular part)/eta over all examples:', round(worst, 2))
