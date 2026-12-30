# Curated by Paata Ivanisvili
# N013, hostile audit 2, part (C): search for a counterexample to Theorem 1 by gradient ascent.
# sigma = sum A_k A_k^* delta_{zeta_k}, w = sum B_l B_l^* delta_{xi_l}, A_k, B_l in C^{r x r}.
# T_rho in the coordinates A_k^* f(zeta_k), B_l^* g(xi_l) is the block matrix M_{lk} = B_l^* A_k/(xi_l - rho zeta_k).
# Ratio = |T| / max(calA, Test, Test*).   (Theorem 1: bounded by 3 C(r).)
# Positions are given by the logarithms of the gaps, so all scales are available.
import os, sys, time
os.environ.setdefault("XLA_FLAGS", "--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, jax, jax.numpy as jnp
from scipy.optimize import minimize
jax.config.update("jax_enable_x64", True)

def arcs(n):
    out = [[1.0]*n]
    for L in range(1, n):
        for s in range(n):
            v = [0.0]*n
            for i in range(L): v[(s+i) % n] = 1.0
            out.append(v)
    return np.array(out)

def pattern(types):
    types = np.array(types); return np.where(types == 0)[0], np.where(types == 1)[0]

_cache = {}
def build(types, r):
    """compiled once for each (r, n, m); the pattern of the atoms is passed at run time."""
    iS, iW = pattern(types); key = (r, len(iS), len(iW))
    if key not in _cache: _cache[key] = _build(r, len(iS), len(iW))
    size, vg0, pc0, unpack = _cache[key]
    return size, (lambda x, p: vg0(x, p, iS, iW)), (lambda x: pc0(x, iS, iW)), unpack, iS, iW

def _build(r, n, m):
    N = n+m
    arcS, arcW = jnp.array(arcs(n)), jnp.array(arcs(m))
    I, J = np.triu_indices(N, 1)
    size = N + 1 + (n+m)*(1+2*r*r)
    def unpack(x):
        gaps = jax.nn.softmax(x[:N]); t = jnp.cumsum(gaps)
        eps = jax.nn.sigmoid(x[N])                # 1-rho, so 0 < rho < 1
        y = x[N+1:].reshape(n+m, 1+2*r*r)
        C = (y[:, 1:1+r*r] + 1j*y[:, 1+r*r:]).reshape(n+m, r, r)
        C = C*jnp.exp(y[:, 0])[:, None, None]
        return t, eps, C[:n], C[n:]
    def dist(a, b):                               # signed difference on the circle, computed from gaps
        d = a - b
        return d - jnp.round(d)
    def pieces(x, iS, iW):
        t, eps, A, B = unpack(x)
        ts, tw = t[iS], t[iW]
        # xi - rho zeta = xi (1 - rho e^{2 pi i (ts-tw)}),  |xi|=1; keep the phase of xi and zeta
        D = dist(ts[None, :], tw[:, None])        # (m,n)
        e = -jnp.expm1(2j*jnp.pi*D) + eps*jnp.exp(2j*jnp.pi*D)     # 1 - rho e^{..}
        ker = 1/(jnp.exp(2j*jnp.pi*tw)[:, None]*e)
        M = jnp.einsum('lji,kjq,lk->likq', B.conj(), A, ker).reshape(m*r, n*r)
        MM = M.conj().T @ M; NN = M @ M.conj().T
        N2 = jnp.linalg.eigvalsh(MM)[-1]
        def test(MM, C, z, arcm, conjz):
            zz = z.conj() if conjz else z
            Cs = jnp.swapaxes(C.conj(), 1, 2)     # A_k^*
            K = Cs.shape[0]
            def one(a):
                # centre and scale the affine function on the arc (same span, better conditioned)
                mass = jnp.sum(jnp.abs(Cs)**2, axis=(1, 2))*a
                c0 = jnp.sum(mass*zz)/jnp.sum(mass)
                sc = jnp.sqrt(jnp.sum(mass*jnp.abs(zz-c0)**2)/jnp.sum(mass) + 1e-300)
                X = jnp.concatenate([Cs, ((zz-c0)/(sc+1e-30))[:, None, None]*Cs], axis=2)*a[:, None, None]
                X = X.reshape(K*r, 2*r)
                G = X.conj().T @ X
                G = G + 1e-11*jnp.trace(G).real*jnp.eye(2*r)
                L = jnp.linalg.cholesky(G)
                H = X.conj().T @ MM @ X
                Y = jax.scipy.linalg.solve_triangular(L, H, lower=True)
                Y = jax.scipy.linalg.solve_triangular(L, Y.conj().T, lower=True)
                return jnp.linalg.eigvalsh((Y+Y.conj().T)/2)[-1]
            return jax.vmap(one)(arcm)
        zs, zw = jnp.exp(2j*jnp.pi*ts), jnp.exp(2j*jnp.pi*tw)
        T1 = test(MM, A, zs, arcS, True); T2 = test(NN, B, zw, arcW, False)
        # Poisson A2 on a grid adapted to the atoms
        dIJ = dist(t[J], t[I]); mid = t[I] + dIJ/2; h0 = jnp.abs(dIJ)*2*jnp.pi
        q1, q3 = t[I] + dIJ/4, t[I] + 3*dIJ/4
        cen = jnp.concatenate([mid]*4 + [t[I]]*4 + [t[J]]*4 + [q1, q1, q3, q3])
        h = jnp.concatenate([h0*c for c in (.25, .5, .75, 1.2)] + [h0*c for c in (.3, .6, 1., 1.6)]*2 + [h0/4, h0/2]*2)
        h = jnp.minimum(h, 1.0)
        def pois(tt, C):
            d = dist(tt[None, :], cen[:, None])
            q = (2*h-h*h)[:, None]/(h[:, None]**2 + 4*(1-h[:, None])*jnp.sin(jnp.pi*d)**2)
            return jnp.einsum('gk,kij,klj->gil', q, C, C.conj())
        Ps, Pw = pois(ts, A), pois(tw, B)
        if r == 1: A2 = (Ps[:, 0, 0]*Pw[:, 0, 0]).real
        elif r == 2:                                                     # largest eigenvalue of Ps Pw in closed form
            tr = jnp.einsum('gij,gji->g', Ps, Pw).real
            de = (Ps[:, 0, 0]*Ps[:, 1, 1]-Ps[:, 0, 1]*Ps[:, 1, 0]).real*(Pw[:, 0, 0]*Pw[:, 1, 1]-Pw[:, 0, 1]*Pw[:, 1, 0]).real
            A2 = (tr + jnp.sqrt(jnp.maximum(tr*tr-4*de, 0)+1e-24*tr*tr))/2
        else:
            Lc = jnp.linalg.cholesky(Ps + 1e-14*jnp.trace(Ps, axis1=1, axis2=2).real[:, None, None]*jnp.eye(r))
            A2 = jnp.linalg.eigvalsh(jnp.swapaxes(Lc.conj(), 1, 2) @ Pw @ Lc)[:, -1]
        return N2, A2, T1, T2
    def loss(x, p, iS, iW):
        N2, A2, T1, T2 = pieces(x, iS, iW)
        v = jnp.log(jnp.concatenate([A2, T1, T2]) + 1e-300)
        sm = jax.scipy.special.logsumexp(p*v)/p
        reg = 1e-7*jnp.sum(x**2)
        return -(0.5*jnp.log(N2) - 0.5*sm) + reg
    vg = jax.jit(jax.value_and_grad(loss)); pc = jax.jit(pieces)
    return size, vg, pc, unpack

def ratios(pc, x):
    N2, A2, T1, T2 = [np.asarray(v) for v in pc(x)]
    N, a, s, u = np.sqrt([N2, A2.max(), T1.max(), T2.max()])
    return N/max(a, s, u), N/(a+s+u), N, a, s, u

def run(r, n, patterns, starts, seed, tmax, iters=400):
    rng = np.random.default_rng(seed); best = None; t0 = time.time(); k = 0; allR = []
    for q in range(patterns):
        types = [0, 1]*n
        if q > 0: rng.shuffle(types)
        size, vg, pc, unpack, iS, iW = build(types, r); N = 2*n
        for s in range(starts):
            if time.time()-t0 > tmax: break
            x = rng.normal(size=size)*rng.choice([0.4, 0.8])
            x[:N] *= rng.choice([1, 3, 6]); x[N] = rng.choice([-3., -8., -25.])
            y = x[N+1:].reshape(2*n, -1); y[:, 0] *= rng.choice([0.5, 1, 3])
            for p in (12., 40., 150., 600.):
                def f(z):
                    v, g = vg(z, p); return float(v), np.nan_to_num(np.asarray(g, dtype=float))
                res = minimize(f, x, jac=True, method='L-BFGS-B', options=dict(maxiter=iters, maxcor=20))
                if np.isfinite(res.fun): x = res.x
            R = ratios(pc, x); k += 1
            if np.isfinite(R[0]):
                allR.append(R[0])
                if best is None or R[0] > best[0][0]: best = (R, list(types), x)
    return best, k, time.time()-t0, np.array(allR)

if __name__ == "__main__":
    r = int(sys.argv[1]); ns = [int(v) for v in sys.argv[2].split(',')]; patterns = int(sys.argv[3]); starts = int(sys.argv[4])
    tmax = float(sys.argv[5]); seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    for n in ns:
        best, k, dt, allR = run(r, n, patterns, starts, seed+n, tmax)
        R = best[0]
        print(f"r={r} n={n} runs={k} time={dt:.0f}s  max N/max={R[0]:.4f} (median {np.median(allR):.3f})  N/sum={R[1]:.4f}  N={R[2]:.3g} A={R[3]:.3g} T={R[4]:.3g} T*={R[5]:.3g}", flush=True)
        np.savez(f"/tmp/n013/best_r{r}_n{n}_s{seed}.npz", types=np.array(best[1]), x=best[2], R=np.array(R))
