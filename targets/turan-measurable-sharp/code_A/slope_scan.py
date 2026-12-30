# Curated by Paata Ivanisvili
# For all local maxima of K_{Lambda,E}(0,0) (jointly in Lambda and E, |E|=delta, E in [0,1]) found from random starts: value (1/2N) log(K/K_ref) and slope
# rho = -Re p'(0)/(p(0) N).  Inequality (S) of constructor_A3.md: rho >= 1.
import sys, numpy as np, time
args = sys.argv[1:]; sys.argv = ['x', args[0], args[1], args[2], args[3], '0']
exec(open('joint_X.py').read().split("if __name__ == '__main__':")[0])
starts = int(args[4]); N = n - 1; out = []; t0 = time.time()
for s in range(starts):
    r = rng.random(); K = rng.uniform(1, 12) * N
    if r < 0.2: lam = rng.uniform(0, K, size=n)
    elif r < 0.45: lam = np.arange(n) * K / N + rng.normal(size=n) * 0.2
    elif r < 0.6: q = int(rng.integers(2, n)); lam = np.concatenate([K / 2 + rng.normal(size=q) * 0.3, rng.uniform(0, K, size=n - q)])
    elif r < 0.85:
        g = int(rng.integers(2, 5)); lam = np.arange(g)[np.arange(n) * g // n] * rng.uniform(8, 30) + rng.normal(size=n) * 0.2
    else: q = int(rng.integers(1, n)); lam = np.concatenate([rng.normal(size=q) * 0.3, K / 2 + rng.normal(size=n - q) * 0.3])
    z = np.concatenate([lam, rng.normal(size=2 * m) * 0.7])
    o = minimize(f, z, jac=True, method='L-BFGS-B', options=dict(maxiter=500, maxfun=800, ftol=1e-14, gtol=1e-10))
    v, g_, c, a, b = fg(o.x)
    # discard points where an interval or an inner gap has collapsed: they are not smooth critical points; |grad| small is required
    if np.abs(g_).max() > 1e-5: continue
    rho = -float(sum((c[j] * I * arb(float(o.x[j])) for j in range(n)), acb(0)).real) / N
    out.append((-v, rho, np.sort(o.x[:n]) - o.x[:n].min(), a, b))
    if time.time() - t0 > 700: break
out.sort(key=lambda q: -q[0]); seen = []
print('n', n, 'm', m, 'delta', delta, 'converged', len(out), 'smallest rho over all of them: %.4f' % min(o[1] for o in out))
for o in out:
    if all(abs(o[0] - q[0]) > 2e-3 for q in seen):
        seen.append(o)
for o in seen[:9]: print('   value %.4f rho %.4f' % (o[0], o[1]), 'lam', np.round(o[2], 1), 'E', [(float(round(x, 3)), float(round(y, 3))) for x, y in zip(o[3], o[4])])
sys.stdout.flush()
