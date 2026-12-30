# Curated by Paata Ivanisvili
# N121, audit 1: second own optimiser.  Convex polygons with m fixed outer normals (uniform grid, contains +-e), variables = edge lengths l_j >= 0 and
# the first vertex; convexity is automatic.  Cases as in opt_polygons.py; every result is judged by true_value() on the convex hull.
import os; os.environ.setdefault('XLA_FLAGS', '--xla_cpu_multi_thread_eigen=false'); os.environ.setdefault('OMP_NUM_THREADS', '1')
import jax, jax.numpy as jnp, numpy as np, sys, time, itertools
from scipy.optimize import minimize
from opt_polygons import true_value, CLAIM
jax.config.update('jax_enable_x64', True)
def setup(case, m):
    th = 2*np.pi*np.arange(m)/m                       # normal angle from e, clockwise: u=(sin,cos); tangent (cos,-sin)
    T = np.stack([np.cos(th), -np.sin(th)], 1); T[np.abs(T) < 1e-15] = 0; gap = np.full(m, 2*np.pi/m)
    def verts(x): return jnp.concatenate([x[m:m+2][None], x[m:m+2]+jnp.cumsum(x[:m, None]*T, 0)[:-1]])      # vertex i lies between normal i-1 and i
    def b_L(x):
        V = verts(x); l = x[:m]; L = l.sum(); return ((l[:, None]*(V+jnp.roll(V, -1, 0))).sum(0)/2)/L, L, V
    if case == 6:
        def obj(x):
            b, L, V = b_L(x); s = (gap[:, None]*V).sum(0)/(2*jnp.pi)      # Steiner point = mean of the support points (gap at vertex i: 2 pi/m)
            return -(b[1]-s[1])*jnp.pi/L
        ineq = None
    else:
        def obj(x):
            b, L, V = b_L(x); return -b[1]/{4: 1., 3: L/jnp.pi, 2: x[-1]}[case]
        iu = np.triu_indices(m, 1)
        def ineq(x, idx):
            V = verts(x); P = V[idx]; Q = jnp.roll(P, 1, 0)                  # clockwise order of the vertices
            c = [1-(V**2).sum(1), P[:, 0]*Q[:, 1]-P[:, 1]*Q[:, 0]]
            if case == 2: c.append(x[-1]**2-((V[iu[0]]-V[iu[1]])**2).sum(1))
            return jnp.concatenate(c)
    eqc = lambda x, idx: jnp.concatenate([(x[:m, None]*T).sum(0), (verts(x)[idx]**2).sum(1)-1]) if case != 6 else jnp.concatenate([(x[:m, None]*T).sum(0), jnp.array([x[:m].sum()-2*jnp.pi, x[m], x[m+1]])])
    J = jax.jit
    return dict(o=J(obj), go=J(jax.grad(obj)), g=J(ineq) if ineq else None, dg=J(jax.jacfwd(ineq)) if ineq else None, e=J(eqc), de=J(jax.jacfwd(eqc)), V=J(verts), T=T)
def solve(F, case, m, idx, rng, it=250):
    l = rng.dirichlet(np.full(m, rng.choice([.15, .5, 2.])))*rng.uniform(3, 6); x0 = np.r_[l, rng.normal(size=2)*.3]; x0 = np.r_[x0, 1.9] if case == 2 else x0
    idx = np.array(idx)
    cons = [{'type': 'eq', 'fun': lambda x: np.array(F['e'](x, idx)), 'jac': lambda x: np.array(F['de'](x, idx))}]
    if case != 6: cons.append({'type': 'ineq', 'fun': lambda x: np.array(F['g'](x, idx)), 'jac': lambda x: np.array(F['dg'](x, idx))})
    r = minimize(lambda x: float(F['o'](x)), x0, jac=lambda x: np.array(F['go'](x)), method='SLSQP', bounds=[(0, None)]*m+[(None, None)]*(len(x0)-m), constraints=cons, options={'maxiter': it, 'ftol': 1e-12})
    V = np.array(F['V'](r.x))
    if not np.all(np.isfinite(V)) or np.ptp(V, 0).min() < 1e-6: return -1, r.x, idx
    return true_value(case, V), r.x, idx
if __name__ == '__main__':
    case, m, seed, T = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); rng = np.random.default_rng(seed); F = setup(case, m)
    best = (-1, None, None); vals = []; t0 = time.time()
    while time.time()-t0 < T:
        idx = np.sort(rng.choice(m, 3, replace=False))
        if len(vals) > 30 and rng.random() < .5 and case != 6: idx = np.sort((best[2]+rng.integers(-1, 2, 3)) % m)
        if len(set(idx)) < 3: continue
        try: v = solve(F, case, m, idx, rng)
        except Exception as ex: continue
        vals.append(v[0])
        if v[0] > best[0]: best = v
    print(f'case ({case}) m={m} seed={seed}: {len(vals)} runs, best {best[0]:.8f}, claimed supremum {CLAIM[case]:.8f}, difference {CLAIM[case]-best[0]:.2e}; contact vertices {best[2]}; top values '+' '.join(f'{q:.5f}' for q in np.sort(vals)[::-1][:6]), flush=True)
    np.save(f'/tmp/edges_{case}_{m}_{seed}.npy', best[1])
