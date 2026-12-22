"""Curated by Paata Ivanisvili
Evidence for blind_reconstruction_B.md (nothing here is used in the proofs).

Sets with C^infinity outer boundary; every component is parametrised on the circle, an arc by z = F(cos t).  The equilibrium
measure and the capacity are computed by a spectral method (the singular part of the logarithmic kernel is diagonal in the
Fourier basis), and then tau-Leja sequences are computed on a fine grid that is refined near old nodes.

Output for each set, tau and starting point: the excess M_n = log(||w_n||/c^n), M_n/(1+log n), the smallest
log(|w_n'(x_k)|/c^(n-1))/(1+log n), the Lebesgue constant exponent log(Lambda_n)/log(n), and the largest value of the quotient of
Lemma 6,  [alpha U(x-a)+beta U(x+b)-U(x)] / (lambda a b + ell(1+log 1/d) + D), over random x, a, b."""
import sys
import numpy as np

rng = np.random.default_rng(1)


def ellipse(a, b, c=0):
    return ('curve', lambda t: c + a*np.cos(t) + 1j*b*np.sin(t))


def arc(F):
    return ('arc', lambda t: F(np.cos(t)))


def curve(f):
    return ('curve', f)


SETS = {
    'ellipse 2:1': [ellipse(2, 1)],
    'non-convex curve': [curve(lambda t: np.exp(1j*t)*(1+.3*np.cos(3*t)+.1*np.sin(2*t)))],
    'parabolic arc': [arc(lambda s: s+1j*1.5*s*s)],
    'spiral arc': [arc(lambda s: np.exp((.4+2.6j)*s))],
    'two hyperbola arcs': [arc(lambda s: np.sqrt(s+.5j)), arc(lambda s: -np.sqrt(s+.5j))],
    'disc and parabolic arc': [ellipse(1, 1), arc(lambda s: 2.2+.6*s+1j*(s*s+.3*s))],
    'two ellipses': [ellipse(1, .5), ellipse(.4, .8, 2)],
}


def equilibrium(comps, n=256):
    """density p on each circle (w.r.t. dt/2pi), log capacity; trigonometric collocation with n points per component"""
    N = len(comps); t = 2*np.pi*np.arange(n)/n
    Z = [f(t) for _, f in comps]
    A = np.zeros((N*n+1, N*n+1))
    # kernel log|e^{it}-e^{iu}| du/2pi in the trigonometric basis: circulant matrix R with symbol -1/(2|k|), 0 at k=0
    k = np.fft.fftfreq(n, 1/n); sym = np.where(k == 0, 0, -.5/np.maximum(np.abs(k), 1))
    row = np.fft.ifft(sym).real
    R = np.array([np.roll(row, j) for j in range(n)])            # R[i,j] = row[i-j]
    for a in range(N):
        for b in range(N):
            if a != b:
                B = np.log(np.abs(Z[a][:, None]-Z[b][None]))/n
            else:
                T, U = t[:, None], t[None]
                h = 1e-5
                if comps[a][0] == 'curve':
                    with np.errstate(divide='ignore', invalid='ignore'):
                        q = np.abs(Z[a][:, None]-Z[a][None])/np.abs(np.exp(1j*T)-np.exp(1j*U))
                    d = np.abs(comps[a][1](t+h)-comps[a][1](t-h))/(2*h); q[np.arange(n), np.arange(n)] = d
                    B = R+np.log(q)/n
                else:
                    with np.errstate(divide='ignore', invalid='ignore'):
                        q = np.abs(Z[a][:, None]-Z[a][None])/np.abs(np.cos(T)-np.cos(U))/2
                    bad = np.abs(np.cos(T)-np.cos(U)) < 1e-12
                    s = np.cos(t); s1 = np.clip(s+h, -1, 1); s2 = np.clip(s-h, -1, 1)
                    F = lambda x: comps[a][1](np.arccos(x))
                    d = np.abs(F(s1)-F(s2))/(s1-s2)/2
                    q = np.where(bad, d[:, None], q)
                    P = np.zeros((n, n)); P[np.arange(n), (-np.arange(n)) % n] = 1
                    B = R+R@P+np.log(q)/n
            A[a*n:(a+1)*n, b*n:(b+1)*n] = B
    A[:-1, -1] = -1; A[-1, :-1] = 1/n
    # on arcs only the even part is determined: least squares picks the even solution
    rhs = np.zeros(N*n+1); rhs[-1] = 1
    sol = np.linalg.lstsq(A, rhs, rcond=1e-11)[0]
    return [sol[a*n:(a+1)*n] for a in range(N)], sol[-1], np.abs(A@sol-rhs).max()


class Param:
    """re-parametrisation in which the equilibrium measure is p_i dt/2pi on every component (Lemma 1)"""
    def __init__(self, comps):
        self.kind = [k for k, _ in comps]; dens, self.logc, self.res = equilibrium(comps)
        self.p = [d.mean() for d in dens]; self.f = [f for _, f in comps]; self.tab = []; self.co = []
        for d in dens:
            n = len(d); m = 8192; h = np.fft.rfft(d)/n; k = np.arange(len(h)); u = 2*np.pi*np.arange(m+1)/m
            prim = h[0].real*u+sum(2*(h[j]*(np.exp(1j*j*u)-1)/(1j*j)).real for j in range(1, len(h)-1))
            self.tab.append((prim/h[0].real, u)); self.co.append(h[:-1]/h[0].real)
        self.minden = min(d.min() for d in dens)

    def z(self, i, x):
        g, u = self.tab[i]; x = np.mod(x, 2*np.pi); u = np.interp(x, g, u); h = self.co[i]; j = np.arange(1, len(h))
        for _ in range(3):                                        # Newton iteration for H(u) = x (H = distribution function)
            E = np.exp(1j*np.multiply.outer(u, j)); u = u-(u+2*((E-1)@(h[1:]/(1j*j))).real-x)/(1+2*(E@h[1:]).real)
        return self.f[i](u)


def run(name, tau, x0, nmax, checks):
    P = Param(SETS[name]); N = len(P.f); ell = 1+np.log(1/tau)
    half = [np.pi if k == 'arc' else 2*np.pi for k in P.kind]
    G = [np.linspace(0, h, 6001 if h < 4 else 12000, endpoint=h < 4) for h in half]
    Zg = [P.z(i, G[i]) for i in range(N)]
    zz = np.concatenate(Zg); ii = np.concatenate([np.full(len(G[i]), i) for i in range(N)]); tt = np.concatenate(G)
    nodes = []; pos = []
    if x0 is None:
        nodes.append(zz[0]); pos.append((int(ii[0]), tt[0]))
    else:
        nodes.append(x0); pos.append(None)
    U = np.log(np.abs(zz-nodes[0])+1e-300)-P.logc; lam = [0.]; out = []
    for n in range(1, nmax+1):
        j = int(np.argmax(U)); M = U[j]
        lam.append(M)
        if n in checks:
            X = np.array(nodes); D = np.abs(X[:, None]-X[None])+np.eye(n)
            lw = np.log(D).sum(1)-(n-1)*P.logc
            sub = slice(None, None, 7)
            with np.errstate(divide='ignore'):
                E = U[sub][:, None]-np.log(np.abs(zz[sub][:, None]-X[None])+1e-300)+P.logc-lw[None]   # log|L_k|, up to the factor below 1 from the grid
            Leb = np.exp(E).sum(1).max()
            out.append((n, M, M/(1+np.log(n)), lw.min()/(1+np.log(n)), np.log(Leb)/np.log(n) if n > 1 else 0., lemma6(P, nodes, pos, max(lam), ell)))
        if n == nmax:
            break
        if tau < 1:            # an adversarial tau-Leja choice: a random admissible grid point
            adm = np.flatnonzero(U >= M+np.log(tau)); j = int(rng.choice(adm)); node = zz[j]; ps = (int(ii[j]), tt[j])
        else:                  # refine the maximum
            i, h = ii[j], half[ii[j]]/6000; loc = np.linspace(tt[j]-h, tt[j]+h, 401); zl = P.z(i, loc)
            v = np.log(np.abs(zl[:, None]-np.array(nodes)[None])+1e-300).sum(1); q = int(np.argmax(v)); node = zl[q]; ps = (int(i), loc[q])
        nodes.append(node); pos.append(ps); U = U+np.log(np.abs(zz-node)+1e-300)-P.logc
    print(f'{name}; tau={tau}; x0={x0}; cap={np.exp(P.logc):.6f}; masses {np.round(P.p,4)}; residual {P.res:.1e}; min density {P.minden:.3f}')
    for o in out:
        print('   n=%4d  M_n=%7.3f  M_n/(1+log n)=%6.3f  min_k U_n^(k)/(1+log n)=%7.3f  log Leb/log n=%6.3f  Lemma 6 quotient=%6.3f' % o)
    sys.stdout.flush()


def lemma6(P, nodes, pos, lam, ell, trials=1500):
    X = np.array(nodes); n = len(X); worst = -np.inf
    for _ in range(trials):
        i = rng.integers(len(P.f)); x = rng.uniform(0, 2*np.pi) if rng.random() < .5 or pos[-1] is None else None
        if x is None:          # base point close to a node
            q = pos[rng.integers(n)]
            if q is None:
                continue
            i, x = q[0], q[1]+rng.choice([-1, 1])*10**rng.uniform(-4, -.5)
        a, b = 10**rng.uniform(-3, 0, 2); A, B = 2*np.tan(a/2), 2*np.tan(b/2); al, be = B/(A+B), A/(A+B)
        z = P.z(i, np.array([x-a, x+b, x])); V = np.log(np.abs(z[:, None]-X[None])+1e-300).sum(1)-n*P.logc
        d = 1.
        for q in pos[1:]:
            if q is not None and q[0] == i:
                for s in ((q[1], -q[1]) if P.kind[i] == 'arc' else (q[1],)):
                    d = min(d, abs((x-s+np.pi) % (2*np.pi)-np.pi))
        if d < 1e-6:
            continue
        D = max(0, -np.log(abs(z[2]-X[0])+1e-300))
        worst = max(worst, (al*V[0]+be*V[1]-V[2])/(lam*a*b+ell*(1+np.log(1/d))+D))
    return worst


if __name__ == '__main__':
    nmax = int(sys.argv[1]); checks = [n for n in (2, 8, 32, 64, 128, 256, 512) if n <= nmax]
    for name in SETS:
        run(name, 1., None, nmax, checks)
    run('ellipse 2:1', 1., 0.3+0.2j, nmax, checks)
    run('ellipse 2:1', 1., 1.9999+0j, nmax, checks)
    run('disc and parabolic arc', 1., 0.999j, nmax, checks)
    run('disc and parabolic arc', .5, .1+0j, nmax, checks)
    run('two hyperbola arcs', .2, None, nmax, checks)
