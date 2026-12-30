# Curated by Paata Ivanisvili
# N121, audit 1: polish the best shapes of opt_cma.py by SLSQP with n = 20..60 free vertices (convexity, disc, contact constraints), judged by true_value().
import os; os.environ.setdefault('XLA_FLAGS', '--xla_cpu_multi_thread_eigen=false'); os.environ.setdefault('OMP_NUM_THREADS', '1')
import jax, jax.numpy as jnp, numpy as np, sys, time
from scipy.optimize import minimize
from scipy.spatial import ConvexHull
from opt_polygons import geo, steiner, true_value, CLAIM
from circ_lib import circ
case = int(sys.argv[1]); targets = [int(a) for a in sys.argv[2].split(',')]; seed = int(sys.argv[3])
V = np.load(f'/tmp/cma_{case}_{seed}.npy').reshape(-1, 2); H = V[ConvexHull(V).vertices]
E, l, L, b = geo(jnp.array(H)); c = np.array(steiner(jnp.array(H), E, l)) if case == 6 else circ(H)[0]; R = 1. if case == 6 else circ(H)[1]
d = np.array(b)-c; a = np.arctan2(d[0], d[1]); Q = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); H = (H-c) @ Q.T/R
if case == 6: H = H*2*np.pi/float(geo(jnp.array(H))[2])
out = []
for n in targets:
    while len(H) < n:                                      # split the longest edges
        W = np.roll(H, -1, 0); i = int(np.argmax(np.hypot(*(W-H).T)+0*H[:, 0])); mid = (H[i]+W[i])/2; H = np.insert(H, i+1, mid, 0)
    r = np.hypot(*H.T); con = [int(np.argmin(np.hypot(*(H-p).T))) for p in ((1, 0), (-1, 0))]+[int(np.argmax(H[:, 1]))] if case != 6 else []
    idx = np.array(sorted(con), int); m = len(H); iu = np.triu_indices(m, 1)
    def obj(x):
        V = x[:2*m].reshape(m, 2); E, l, L, b = geo(V)
        if case == 6: return -(b[1]-steiner(V, E, l)[1])*jnp.pi/L
        return -b[1]/{4: 1., 3: L/jnp.pi, 2: x[-1]}[case]
    def ineq(x):
        V = x[:2*m].reshape(m, 2); E = jnp.roll(V, -1, 0)-V; F = jnp.roll(E, -1, 0); c = [E[:, 0]*F[:, 1]-E[:, 1]*F[:, 0]]
        if case != 6: P = V[idx]; Qq = jnp.roll(P, -1, 0); c += [1-(V**2).sum(1), P[:, 0]*Qq[:, 1]-P[:, 1]*Qq[:, 0]]
        if case == 2: c.append(x[-1]**2-((V[iu[0]]-V[iu[1]])**2).sum(1))
        return jnp.concatenate(c)
    eq = (lambda x: (x[:2*m].reshape(m, 2)[idx]**2).sum(1)-1) if case != 6 else (lambda x: jnp.array([geo(x.reshape(m, 2))[2]-2*jnp.pi, x[0]-H[0, 0], x[1]-H[0, 1]]))
    o, go, g, dg, e, de = [jax.jit(f) for f in (obj, jax.grad(obj), ineq, jax.jacfwd(ineq), eq, jax.jacfwd(eq))]
    x0 = H.ravel() if case != 2 else np.r_[H.ravel(), 2.0]
    r = minimize(lambda x: float(o(x)), x0, jac=lambda x: np.array(go(x)), method='SLSQP', options={'maxiter': 300, 'ftol': 1e-13},
        constraints=[{'type': 'ineq', 'fun': lambda x: np.array(g(x)), 'jac': lambda x: np.array(dg(x))}, {'type': 'eq', 'fun': lambda x: np.array(e(x)), 'jac': lambda x: np.array(de(x))}])
    H2 = r.x[:2*m].reshape(m, 2); w = true_value(case, H2); w0 = true_value(case, H)
    if np.isfinite(w) and w > w0: H = H2
    hull = H[ConvexHull(H).vertices]; out.append(f'n={m}: {max(w, w0):.7f} (sup-value {CLAIM[case]-max(w, w0):.1e}, {len(hull)} true vertices)')
    if len(hull) >= 12: H = hull
print(f'case ({case}) seed {seed}: '+' | '.join(out)+f' | claimed {CLAIM[case]:.7f}', flush=True); np.save(f'/tmp/polish_{case}_{seed}.npy', H)
