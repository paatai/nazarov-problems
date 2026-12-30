# Curated by Paata Ivanisvili
# N013, hostile audit 2, part (C3): continuation in the number of atoms.
# Start from the best configuration with n + n atoms, insert atoms, re-optimize N / max(calA, Test, Test*).
# The same procedure for r = 1 (known theorem: the sequence must stay bounded) and r = 2 (new) makes the growth comparable.
import sys, time
sys.path.insert(0, '/cursor/stores/self/exchange/n013_audit2_code')
from ratio_opt import *

def split(x, types, r):
    N = len(types); g = np.asarray(jax.nn.softmax(x[:N])); y = x[N+1:].reshape(N, -1)
    types = np.array(types); par = np.zeros_like(y); par[types == 0] = y[:np.sum(types == 0)]; par[types == 1] = y[np.sum(types == 0):]
    return g, x[N], list(types), par

def join(g, e, types, par):
    types = np.array(types); par = np.array(par)
    return np.concatenate([np.log(np.array(g)), [e], par[types == 0].ravel(), par[types == 1].ravel()]), list(types)

def insert(x, types, r, m, rng):
    """insert m atoms of each type."""
    g, e, types, par = split(x, types, r); g, par = list(g), [p.copy() for p in par]
    for ty in [0, 1]*m:
        i = int(rng.integers(len(types))) if rng.random() < .6 else int(np.argmax(g))
        s = 10.0**(-rng.random()*3) if rng.random() < .7 else rng.random()
        if rng.random() < .5: s = 1-s
        same = [k for k in range(len(types)) if types[k] == ty]
        k = min(same, key=lambda q: min(abs(q-i), len(types)-abs(q-i)))
        p = par[k]*(1+.2*rng.normal(size=par[k].shape)); p[0] = par[k][0]-rng.random()*4
        if rng.random() < .4: p[1:] = rng.normal(size=p[1:].shape)*np.linalg.norm(p[1:])/np.sqrt(len(p)-1)
        g[i:i+1] = [g[i]*s, g[i]*(1-s)]; types.insert(i, ty); par.insert(i, p)
    return join(g, e, types, par)

def optimize(vg, x, ps=(20., 80., 400., 2000.), iters=300):
    for p in ps:
        def f(z):
            v, gr = vg(z, p); return float(v), np.nan_to_num(np.asarray(gr, dtype=float))
        res = minimize(f, x, jac=True, method='L-BFGS-B', options=dict(maxiter=iters, maxcor=30))
        if np.isfinite(res.fun): x = res.x
    return x

def exact(x, types, r):
    """independent evaluation with numpy: finer grid for calA, all arcs by SVD (orthonormal bases of the affine functions)."""
    size, vg, pc, unpack, iS, iW = build(types, r); t, eps, A, B = [np.asarray(v) for v in unpack(jnp.array(x))]; assert 0 < eps < 1
    ts, tw = t[iS], t[iW]; n, m = len(ts), len(tw)
    D = ts[None]-tw[:, None]; D -= np.round(D)
    ker = 1/(np.exp(2j*np.pi*tw)[:, None]*(-np.expm1(2j*np.pi*D)+eps*np.exp(2j*np.pi*D)))
    M = np.einsum('lji,kjq,lk->likq', B.conj(), A, ker).reshape(m*r, n*r); N = np.linalg.norm(M, 2)
    def test(M, C, z):
        K = len(z); Cs = np.swapaxes(C.conj(), 1, 2); best = 0
        for L in range(1, K+1):
            for s in range(K if L < K else 1):
                k = (s+np.arange(L)) % K; ix = (k[:, None]*r+np.arange(r)).ravel()
                w = np.sum(np.abs(Cs[k])**2, axis=(1, 2)); c = np.sum(w*z[k])/np.sum(w); d = z[k]-c
                sc = np.abs(d).max() if L > 1 else 1.0; sc = sc if sc > 0 else 1.0
                X = np.concatenate([Cs[k], (d/sc)[:, None, None]*Cs[k]], axis=2).reshape(-1, 2*r)
                u, sv, _ = np.linalg.svd(X/np.linalg.norm(X, axis=0).clip(1e-300), full_matrices=False)
                best = max(best, np.linalg.norm(M[:, ix] @ u[:, sv > 1e-7*sv.max()], 2))
        return best
    T1 = test(M, A, np.exp(-2j*np.pi*ts)); T2 = test(M.conj().T, B, np.exp(2j*np.pi*tw))
    Sk, Wk = A @ np.swapaxes(A.conj(), 1, 2), B @ np.swapaxes(B.conj(), 1, 2); a2 = 0
    al = np.sort(np.concatenate([ts, tw])); gmin = np.diff(np.concatenate([al, [al[0]+1]])).min()
    cen = np.concatenate([al]+[al+q*np.diff(np.concatenate([al, [al[0]+1]])) for q in (.25, .5, .75)]); h = 1.0
    while h > gmin/3:
        P = lambda tt, S: np.einsum('gk,kij->gij', (2*h-h*h)/(h*h+4*(1-h)*np.sin(np.pi*(tt[None]-cen[:, None]))**2), S)
        a2 = max(a2, np.linalg.eigvals(P(ts, Sk) @ P(tw, Wk)).real.max()); h /= 1.25
    a = np.sqrt(a2); return N/max(a, T1, T2), N/(a+T1+T2), N, a, T1, T2

def search(r, ns, budget, seed, start=None):
    """for each n: many short runs from insertions into the best configurations of smaller n (or random starts), then refinement of the best three."""
    rng = np.random.default_rng(seed); pool = [] if start is None else [start]; t0 = time.time()
    for i, n in enumerate(ns):
        t1 = time.time(); cand = []
        while time.time()-t1 < budget*.7 or len(cand) < 4:
            if pool and rng.random() < .75:
                x, types = pool[int(rng.integers(len(pool)))]; m = len(types)//2
                if m < n: x, types = insert(x, types, r, n-m, rng)
                else: x = x*(1+.1*rng.normal(size=len(x)))
            else:
                types = [0, 1]*n
                if rng.random() < .5: rng.shuffle(types)
                size = build(types, r)[0]; x = rng.normal(size=size)*rng.choice([.4, .8]); x[:2*n] *= rng.choice([1, 3]); x[2*n] = -25.
            size, vg, pc, unpack, iS, iW = build(types, r)
            x = optimize(vg, x, ps=(15., 60.), iters=120); R = ratios(pc, x)
            if np.isfinite(R[0]): cand.append((R[0], x, list(types)))
        k = len(cand); cand.sort(key=lambda z: -z[0]); fin = []
        for c in cand[:3]:
            size, vg, pc, unpack, iS, iW = build(c[2], r); x = optimize(vg, c[1], ps=(60., 300., 2000.), iters=300); fin.append((ratios(pc, x)[0], x, c[2]))
        fin.sort(key=lambda z: -z[0]); b = fin[0]; pool = [(f[1], f[2]) for f in fin]; E = exact(b[1], b[2], r)
        print(f"r={r} n={n}: N/max={E[0]:.4f} N/sum={E[1]:.4f} (optimizer {b[0]:.4f}; {k} runs, best three {[round(float(f[0]), 3) for f in fin]}) N={E[2]:.3g} A={E[3]:.3g} T={E[4]:.3g} T*={E[5]:.3g} time {time.time()-t0:.0f}s", flush=True)
        np.savez(f"/tmp/n013/grow_r{r}_n{n}_s{seed}.npz", x=b[1], types=np.array(b[2]), R=np.array(E))

if __name__ == "__main__":
    r = int(sys.argv[1]); ns = [int(v) for v in sys.argv[2].split(',')]; budget = float(sys.argv[3]); seed = int(sys.argv[4]); start = None
    if len(sys.argv) > 5: z = np.load(sys.argv[5]); start = (z['x'], [int(v) for v in z['types']])
    search(r, ns, budget, seed, start)
