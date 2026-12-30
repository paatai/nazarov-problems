# Curated by Paata Ivanisvili
# N121, audit 1: own optimiser.  Maximises over convex polygons with n vertices (all vertices free, analytic gradients, SLSQP, random starts)
#   case 2: |c(bd K)-o|/D,  3: |c(bd K)-o|/w,  4: |c(bd K)-o|/R,  6: |s(K)-c(bd K)|/w.
# Cases 2-4: o=0, R=1, three contact points with 0 in their hull (two antipodal points = limit case).
import os; os.environ.setdefault('XLA_FLAGS', '--xla_cpu_multi_thread_eigen=false'); os.environ.setdefault('OMP_NUM_THREADS', '1')
import jax, jax.numpy as jnp, numpy as np, sys, time
from scipy.optimize import minimize
jax.config.update('jax_enable_x64', True)
CLAIM = {2: 0.19450233847023754, 3: 0.23788257399577664, 4: 0.38900467694047509, 6: 0.057902338894965235}
def geo(V):
    W = jnp.roll(V, -1, 0); E = W-V; l = jnp.sqrt((E**2).sum(1)+1e-24); L = l.sum()
    return E, l, L, (l[:, None]*(V+W)/2).sum(0)/L
def steiner(V, E, l):
    Ep = jnp.roll(E, 1, 0); cr = Ep[:, 0]*E[:, 1]-Ep[:, 1]*E[:, 0]; dt = (Ep*E).sum(1)
    a = jnp.arctan2(cr, dt); return (a[:, None]*V).sum(0)/(2*jnp.pi)
def make(case, n):
    idx = np.array([0, n//3, (2*n)//3])
    @jax.jit
    def obj(x):
        V = x[:2*n].reshape(n, 2); E, l, L, b = geo(V)
        if case == 6: s = steiner(V, E, l); return -(b[1]-s[1])*jnp.pi/L
        if case == 4: return -b[1]
        if case == 3: return -b[1]*jnp.pi/L
        return -b[1]/x[2*n]
    @jax.jit
    def ineq(x):
        V = x[:2*n].reshape(n, 2); E, l, L, b = geo(V); F = jnp.roll(E, -1, 0)
        c = [E[:, 0]*F[:, 1]-E[:, 1]*F[:, 0]]
        if case != 6:
            c.append(1-(V**2).sum(1)); P = V[idx]; Q = jnp.roll(P, -1, 0); c.append(P[:, 0]*Q[:, 1]-P[:, 1]*Q[:, 0])
        if case == 2: c.append((x[2*n]**2-((V[:, None]-V[None])**2).sum(2))[iu])
        return jnp.concatenate(c)
    iu = np.triu_indices(n, 1)
    @jax.jit
    def eq(x):
        V = x[:2*n].reshape(n, 2)
        if case == 6: E, l, L, b = geo(V); return jnp.array([L-2*jnp.pi, V[0, 0], V[0, 1]])
        return (V[idx]**2).sum(1)-1
    return obj, jax.jit(jax.grad(obj)), ineq, jax.jit(jax.jacfwd(ineq)), eq, jax.jit(jax.jacfwd(eq))
def run(case, n, seed, it=400):
    rng = np.random.default_rng(seed); o, go, g, dg, e, de = make(case, n) if (case, n) not in C else C[case, n]; C[case, n] = (o, go, g, dg, e, de)
    if case == 6:
        ang = np.sort(rng.random(n)*2*np.pi); a, b_ = rng.uniform(.3, 1.5, 2); V = np.stack([a*np.cos(ang), b_*np.sin(ang)], 1)+rng.normal(size=(n, 2))*.02
        V = V*(2*np.pi/float(geo(jnp.array(V))[2])); V = V-V[0]
    else:
        d = rng.dirichlet([2, 2, 2])*2*np.pi; d = np.minimum(d, np.pi*.98); d = d/d.sum()*2*np.pi; st = rng.random()*2*np.pi; c = st+np.r_[0, np.cumsum(d)]
        ang = np.concatenate([np.linspace(c[i], c[i+1], (idxs := [0, n//3, (2*n)//3, n])[i+1]-idxs[i], endpoint=False) for i in range(3)]); r = np.ones(n)
        r[[i for i in range(n) if i not in (0, n//3, (2*n)//3)]] = rng.uniform(.75, 1, n-3); V = np.stack([r*np.cos(ang), r*np.sin(ang)], 1)
    x0 = V.ravel(); x0 = np.r_[x0, 2.0] if case == 2 else x0
    r = minimize(lambda x: float(o(x)), x0, jac=lambda x: np.array(go(x)), method='SLSQP', options={'maxiter': it, 'ftol': 1e-13},
                 constraints=[{'type': 'ineq', 'fun': lambda x: np.array(g(x)), 'jac': lambda x: np.array(dg(x))}, {'type': 'eq', 'fun': lambda x: np.array(e(x)), 'jac': lambda x: np.array(de(x))}])
    viol = max(-float(np.min(np.array(g(r.x)))), float(np.max(np.abs(np.array(e(r.x))))))
    return -r.fun, viol, r.x
def true_value(case, V):
    """independent evaluation on the convex hull of the vertices (exact circumcircle, diameter, perimeter, Steiner point)"""
    from scipy.spatial import ConvexHull
    H = V[ConvexHull(V).vertices]; W = np.roll(H, -1, 0); l = np.hypot(*(W-H).T); L = l.sum(); b = (l[:, None]*(H+W)/2).sum(0)/L
    if case == 6:
        a = np.arctan2(*(W-H).T[::-1]); d = (a-np.roll(a, 1)+np.pi) % (2*np.pi)-np.pi; s = (d[:, None]*H).sum(0)/(2*np.pi); return np.hypot(*(b-s))*np.pi/L
    D = np.max(np.hypot(*(H[:, None]-H[None]).transpose(2, 0, 1)))
    best = None; m = len(H)                      # smallest enclosing circle: all pairs and triples of hull vertices
    I, J = np.triu_indices(m, 1); c = (H[I]+H[J])/2; r = np.hypot(*(H[I]-H[J]).T)/2; cand = [(c, r)]
    T = np.array([(i, j, k) for i in range(m) for j in range(i+1, m) for k in range(j+1, m)])
    if len(T):
        A, B, Cc = H[T[:, 0]], H[T[:, 1]], H[T[:, 2]]; d = 2*((B-A)[:, 0]*(Cc-A)[:, 1]-(B-A)[:, 1]*(Cc-A)[:, 0]); ok = np.abs(d) > 1e-12; A, B, Cc, d = A[ok], B[ok], Cc[ok], d[ok]
        b2, c2 = ((B-A)**2).sum(1), ((Cc-A)**2).sum(1)
        o = A+np.stack([(Cc-A)[:, 1]*b2-(B-A)[:, 1]*c2, (B-A)[:, 0]*c2-(Cc-A)[:, 0]*b2], 1)/d[:, None]; cand.append((o, np.hypot(*(o-A).T)))
    R = 1e9
    for c, r in cand:
        o_ = np.argsort(r)
        for i in o_:
            if r[i] >= R: break
            if np.max(np.hypot(*(H-c[i]).T)) <= r[i]*(1+1e-10)+1e-12: R = r[i]; O = c[i]; break
    e = np.hypot(*(b-O)); return e/{2: D, 3: L/np.pi, 4: R}[case]
C = {}
if __name__ == '__main__':
    case, n, s0, s1, T = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    best = (-1, 0, None); vals = []; t0 = time.time()
    for s in range(s0, s1):
        v, viol, x = run(case, n, s)
        V = x[:2*n].reshape(n, 2); w = true_value(case, V)          # judged by the independent evaluation on the hull
        if np.isfinite(w): vals.append(w)
        if np.isfinite(w) and w > best[0]: best = (w, viol, x)
        if time.time()-t0 > T: break
    print(f'case ({case}) n={n}: {len(vals)} runs, best {best[0]:.9f}, claimed supremum {CLAIM[case]:.9f}, difference {CLAIM[case]-best[0]:.2e}, violation {best[1]:.1e}; quantiles of the values '+' '.join(f'{q:.5f}' for q in np.quantile(vals, [0, .25, .5, .75, 1])), flush=True)
    np.save(f'/tmp/best_{case}_{n}_{s0}.npy', best[2])
