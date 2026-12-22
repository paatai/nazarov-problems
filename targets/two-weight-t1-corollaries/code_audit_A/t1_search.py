# Curated by Paata Ivanisvili
# Attempts to refute numerically (evidence only, not a proof):
#   mode 1: n = 1, Theorem B of constructor_A.md:   N / (sqrt A + sqrt A* + T + T^t)  for several elliptic kernels (not gradient elliptic, not odd);
#   mode 2: n = 2, Theorem 1.1 of arXiv:2612.32079v1:   N / (T0 + T0*)  for the vector Riesz transform;
#   mode 4: n = 1, (H) with Proposition 6.1 for DEGENERATE kernels:   N / (sqrt A + sqrt A* + T + T^t)   for sin(6 log|x-y|)/(x-y) and for
#           kernels with random signs eps(s,i) eta(s,j)/|x-y|, s = scale of x-y, i, j = positions at scale 2^-s/2 (a multi-scale version of D2);
#   mode 3: n = 1, the strengthening B+ of the audit (no A_2 term):   N / (T + T^t)   and   (sqrt A + sqrt A*) / (T + T^t).
# Finite atomic measures on multi-scale point sets with L levels (fixed positions, plus a few position perturbations); the masses are optimized
# by gradient ascent for the ratio (soft suprema over cubes).  The suprema in the denominators are taken over finite families of cubes and
# without truncation, so the printed ratios are UPPER estimates of the true ratio up to the omitted truncations.  Question: do they grow with L?
import os, sys, time
os.environ['XLA_FLAGS'] = '--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1'
import numpy as np, jax, jax.numpy as jnp
jax.config.update('jax_enable_x64', True)

def cantor(L, r, n):
    pts = np.zeros((1, n))
    corners = np.array(np.meshgrid(*[[0, 1]]*n)).reshape(n, -1).T
    for j in range(L): pts = (pts[:, None]+(1-r)*r**j*corners[None]).reshape(-1, n)
    return pts

def cubes(P, n):
    # closed cubes spanned by pairs of points, several alignments of the shorter sides
    I, J = np.triu_indices(len(P)); lo = np.minimum(P[I], P[J]); hi = np.maximum(P[I], P[J]); s = (hi-lo).max(1, keepdims=True)
    out = []
    als = [None] if n == 1 else [np.array(a) for a in ((0., 0.), (1., 1.), (0., 1.), (1., 0.), (.5, .5))]
    for a in als:
        c0 = lo if a is None else lo-(s-(hi-lo))*a
        out.append(np.hstack([c0, s]))
    Q = np.unique(np.round(np.vstack(out), 12), axis=0)
    return Q[:, :n], Q[:, n:]

def setup(X, Y, kern, n):
    lo, s = cubes(np.vstack([X, Y]), n); e = 1e-9
    Sx = ((X[None] >= lo[:, None]-e) & (X[None] <= lo[:, None]+s[:, None]+e)).all(2); Sy = ((Y[None] >= lo[:, None]-e) & (Y[None] <= lo[:, None]+s[:, None]+e)).all(2)
    c = lo+s/2; rx = s+np.linalg.norm(X[None]-c[:, None], axis=2); ry = s+np.linalg.norm(Y[None]-c[:, None], axis=2)
    dx = np.where(Sx, 0, 1/np.where(Sx, 1, rx)**(2*n)); dy = np.where(Sy, 0, 1/np.where(Sy, 1, ry)**(2*n))
    return [jnp.array(a, dtype=jnp.float64) for a in (Sx, Sy, dx, dy, kern(X, Y))]

def ratio_fn(data, use_A2, p, num='N'):
    Sx, Sy, dx, dy, K = data          # K: m x Mx x My
    def f(z):
        Mx = Sx.shape[1]; lw, ls = z[:Mx], z[Mx:]; w = jnp.exp(lw-lw.max()); s = jnp.exp(ls-ls.max())
        A = (jnp.sqrt(w)[None, :, None]*K*jnp.sqrt(s)[None, None, :]).reshape(-1, Sy.shape[1])
        N2 = jnp.linalg.eigvalsh(A.T@A)[-1]
        sQ, wQ = Sy@s, Sx@w; ok1, ok2 = Sy.sum(1) > 0, Sx.sum(1) > 0
        G = jnp.einsum('qj,mij->mqi', Sy*s, K); T = ((G**2)*(Sx*w)[None]).sum((0, 2))/jnp.where(ok1, sQ, 1)
        H = jnp.einsum('qi,mij->mqj', Sx*w, K); Tt = ((H**2)*(Sy*s)[None]).sum((0, 2))/jnp.where(ok2, wQ, 1)
        qs = [T*ok1, Tt*ok2]
        As = [wQ*(dy@s), sQ*(dx@w)]
        if use_A2: qs += As
        if num == 'A': N2 = sum(jnp.sqrt(q.max()) for q in As)**2
        den = sum(jnp.exp(jax.scipy.special.logsumexp(p*jnp.log(q+1e-200))/(2*p)) for q in qs); hard = sum(jnp.sqrt(q.max()) for q in qs)
        return 0.5*jnp.log(N2)-jnp.log(den), jnp.sqrt(N2)/hard
    return f

def optimize(data, use_A2, seeds, steps, T0, num='N'):
    best = 0
    f = [ratio_fn(data, use_A2, p, num) for p in (8., 60.)]; g = [jax.jit(jax.value_and_grad(h, has_aux=True)) for h in f]
    n = data[0].shape[1]+data[0].shape[1]*0+data[1].shape[1]
    for sd in range(seeds):
        rng = np.random.default_rng(sd); z = jnp.array(rng.normal(size=n)*[0.1, 1, 3][sd % 3]); m = v = 0
        for t in range(1, steps+1):
            (_, r), d = g[0 if t < steps/2 else 1](z); d = jnp.nan_to_num(d); best = max(best, float(r) if np.isfinite(float(r)) else 0)
            m = .9*m+.1*d; v = .99*v+.01*d*d; lr = .15*(1-t/steps)+.003; z = z+lr*(m/(1-.9**t))/(jnp.sqrt(v/(1-.99**t))+1e-9)
        if time.time() > T0: break
    return best

def k1(name):
    def f(X, Y):
        if name == 'rotating':          # R^2-valued, |k| = 1/|x-y|, direction turns with log|x-y| and with the sign of x-y
            d = X[:, 0][:, None]-Y[:, 0][None]; off = d != 0; a = np.where(off, np.abs(d), 1); ph = 4*np.log(a)+1.3*(d > 0)
            return np.stack([np.cos(ph)/a*off, np.sin(ph)/a*off])
        if name.startswith('signs'):
            d = X[:, 0][:, None]-Y[:, 0][None]; off = d != 0; a = np.where(off, np.abs(d), 1); sc = np.floor(-np.log2(a)).astype(int); h = 2.0**sc*2
            H = lambda s, i, c: 1-2*((np.sin(12.9898*s+78.233*i+c*37.719+3.1*float(name[5:]))*43758.5453 % 1) > .5)
            return (H(sc, np.floor(h*X[:, 0][:, None]), 0)*H(sc, np.floor(h*Y[:, 0][None]), 1)/a*off)[None]
        if name == 'degen': 
            d = X[:, 0][:, None]-Y[:, 0][None]; off = d != 0; a = np.where(off, np.abs(d), 1); return (np.sin(6*np.log(a))/np.where(off, d, 1)*off)[None]
        d = X[:, 0][:, None]-Y[:, 0][None]; a = np.where(d != 0, np.abs(d), 1); lg = np.log(a); off = d != 0
        k = {'hilbert': 1/np.where(off, d, 1), 'even': 1/a, 'flat': (1+.95*np.sin(1.05*lg*6))/np.where(off, d, 1), 'mix': np.where(d > 0, 1, -.3)*(1+.9*np.sin(6*lg))/a,
             'nonconv': (1+.9*np.sin(6*lg+20*X[:, 0][:, None])*np.cos(3*lg-9*Y[:, 0][None]))/np.where(off, d, 1)}[name]
        return (k*off)[None]
    return f
def riesz(X, Y):
    d = X[:, None]-Y[None]; r = np.linalg.norm(d, axis=2); off = r > 1e-12
    return np.moveaxis(np.where(off[..., None], d/np.where(off, r, 1)[..., None]**3, 0), 2, 0)

if __name__ == '__main__':
    mode = int(sys.argv[1]); budget = float(sys.argv[2]); t0 = time.time()
    if mode in (1, 3, 4):
        jobs = [(nm, 'N') for nm in ('hilbert', 'even', 'flat', 'mix', 'nonconv')] if mode == 1 else [(nm, 'N') for nm in ('degen', 'signs1', 'signs2', 'signs3')] if mode == 4 else [(nm, q) for nm in ('hilbert', 'even', 'mix', 'nonconv', 'rotating') for q in 'NA']
        for name, num in jobs:
            res = []
            for L in (1, 2, 3, 4, 5):
                b = 0
                for r, sh in ((1/3, .37), (1/4, .5), (.45, .21)):
                    Y = cantor(L, r, 1); X = Y+sh*r**(L-1)*(1-2*r if sh > .3 else 1); rng = np.random.default_rng(L); X = np.vstack([X, Y[:max(1, len(Y)//4)]])   # some common atoms
                    b = max(b, optimize(setup(X, Y, k1(name), 1), mode != 3, 3 if mode == 1 else 2, 300, t0+1e9, num))
                res.append(round(b, 3))
                if time.time()-t0 > budget: break
            print('n=1 %-8s %s, levels 1..%d: %s   (%.0f s)' % (name, 'N/(A2+T+T^t)' if mode != 3 else {'N': 'N/(T+T^t)', 'A': 'A2/(T+T^t)'}[num], len(res), res, time.time()-t0)); sys.stdout.flush()
    else:
        for r, sh in ((1/3, (.37, .11)), (1/4, (.5, .5)), (.45, (.21, .0)), (1/4, (.0, .0))):
            res = []
            for L in (1, 2, 3):
                Y = cantor(L, r, 2); X = Y+np.array(sh)*r**(L-1)
                if sh == (.0, .0): X = Y+0
                if L == 3: rng = np.random.default_rng(0); i = rng.permutation(64)[:32]; X = X[np.sort(i)]; Y = Y[np.sort(rng.permutation(64)[:32])]
                res.append(round(optimize(setup(X, Y, riesz, 2), False, 4 if L < 3 else 2, 300, t0+1e9), 3))
                if time.time()-t0 > budget: break
            print('n=2 Riesz vector, r=%.2f shift %s: N/(T0+T0*), levels 1..%d: %s   (%.0f s)' % (r, sh, len(res), res, time.time()-t0)); sys.stdout.flush()
