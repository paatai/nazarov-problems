# Curated by Paata Ivanisvili
# Joint maximisation of K_{Lambda,E}(0,0) = sup |p(0)|^2 / int_E |p|^2 over n real frequencies and E = union of m intervals in [0,1], |E| = delta,
# compared with the value (X): S_n(2/delta - 1)/delta, S_n(R) = sum_{k<n} (2k+1) P_k(R)^2 (coinciding frequencies, E = [1-delta,1]).
# Output: local maxima of (1/(2(n-1))) log(K / K_ref)  (> 0 would contradict (X)).
import sys, numpy as np, time
from flint import acb_mat, acb, arb, ctx
from scipy.optimize import minimize
n, m, delta, seed, starts = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
ctx.prec = 330; rng = np.random.default_rng(seed)
def Kref(n, d):
    R = 2 / d - 1; P0, P1 = 1.0, R; s = P0 ** 2 + (3 * P1 ** 2 if n > 1 else 0)
    for k in range(1, n - 1):
        P0, P1 = P1, ((2 * k + 1) * R * P1 - k * P0) / (k + 1); s += (2 * k + 3) * P1 ** 2
    return s / d
ref = np.log(Kref(n, delta))
def sm(x): x = x - x.max(); e = np.exp(x); return e / e.sum()
def geom(v):
    # returns a_i, b_i and jacobians with respect to v = (len logits m, gap logits m)   (the last interval ends at 1)
    wl, wg = sm(v[:m]), sm(v[m:]); l = delta * wl; g = (1 - delta) * wg
    a = np.empty(m); b = np.empty(m); c = 0.0
    Ja = np.zeros((m, 2 * m)); Jb = np.zeros((m, 2 * m)); J = np.zeros(2 * m)
    Jl = np.zeros((m, 2 * m)); Jl[:, :m] = delta * (np.diag(wl) - np.outer(wl, wl)); Jg = np.zeros((m, 2 * m)); Jg[:, m:] = (1 - delta) * (np.diag(wg) - np.outer(wg, wg))
    for i in range(m):
        c += g[i]; J = J + Jg[i]; a[i] = c; Ja[i] = J; c += l[i]; J = J + Jl[i]; b[i] = c; Jb[i] = J
    return a, b, Ja, Jb
I = acb(0, 1)
def fg(z):
    lam = z[:n]; a, b, Ja, Jb = geom(z[n:]); L = [arb(float(x)) for x in lam]; A = [arb(float(x)) for x in a]; B = [arb(float(x)) for x in b]
    EA = [[(I * L[j] * A[i]).exp() for j in range(n)] for i in range(m)]; EB = [[(I * L[j] * B[i]).exp() for j in range(n)] for i in range(m)]
    W = acb_mat(n, n); T = acb_mat(n, n)         # W_{jk} = int_E e^{i(l_k-l_j)t}, T_{jk} = int_E t e^{i(l_k-l_j)t}
    for j in range(n):
        for k in range(n):
            mu = L[k] - L[j]
            if j == k or abs(float(lam[k] - lam[j])) < 1e-12:
                W[j, k] = sum((B[i] - A[i] for i in range(m)), arb(0)); T[j, k] = sum(((B[i] * B[i] - A[i] * A[i]) / 2 for i in range(m)), arb(0)); continue
            s = acb(0); t = acb(0); im = I * mu
            for i in range(m):
                eb = EB[i][k] * EB[i][j].conjugate(); ea = EA[i][k] * EA[i][j].conjugate()
                s += (eb - ea) / im; t += (B[i] * eb - A[i] * ea) / im - (eb - ea) / (im * im)
            W[j, k] = s; T[j, k] = t
    one = acb_mat(n, 1, [1] * n); x = W.solve(one); K = sum((x[j, 0] for j in range(n)), acb(0)).real
    c = [x[j, 0] / K for j in range(n)]                       # p = sum c_j e^{i l_j t}, p(0)=1
    kap = 1 / K; val = float(K.log())
    gl = np.empty(n)
    for j in range(n):                                        # d kappa / d l_j = 2 Re( conj(c_j) * (-i) * sum_k T_{jk} c_k )
        s = acb(0)
        for k in range(n): s += T[j, k] * c[k]
        gl[j] = float((c[j].conjugate() * (-I) * s).real * 2 / kap)
    pa = np.array([float(abs(sum((c[j] * EA[i][j] for j in range(n)), acb(0))) ** 2 / kap) for i in range(m)])
    pb = np.array([float(abs(sum((c[j] * EB[i][j] for j in range(n)), acb(0))) ** 2 / kap) for i in range(m)])
    gg = pb @ Jb - pa @ Ja
    return -(val - ref) / (2 * (n - 1)), np.concatenate([gl, gg]) / (2 * (n - 1)), c, a, b
def f(z):
    try:
        r = fg(z); 
        if not np.isfinite(r[0]) or not np.all(np.isfinite(r[1])): return 1e3, np.zeros_like(z)
        return r[0], r[1]
    except (ZeroDivisionError, ValueError, OverflowError): return 1e3, np.zeros_like(z)
if __name__ == '__main__':
    N = n - 1; z0 = np.concatenate([np.sort(rng.normal(size=n)) * 3, rng.normal(size=2 * m) * 0.3]); v, g = f(z0)[:2]
    e = np.zeros_like(z0); num = []
    for i in range(len(z0)): e[:] = 0; e[i] = 1e-5; num.append((f(z0 + e)[0] - f(z0 - e)[0]) / 2e-5)
    print('gradient check', np.abs(np.array(num) - g).max(), flush=True)
    out = []; t0 = time.time()
    for s in range(starts):
        r = rng.random(); K = rng.uniform(1, 9) * N
        if r < 0.25: lam = rng.uniform(0, K, size=n)
        elif r < 0.5: lam = np.arange(n) * K / N + rng.normal(size=n) * 0.2
        elif r < 0.75:
            q = int(rng.integers(2, n)); lam = np.concatenate([K / 2 + rng.normal(size=q) * 0.5, rng.uniform(0, K, size=n - q)])
        else: q = int(rng.integers(1, n)); lam = np.concatenate([rng.normal(size=q) * 0.5, K / 2 + rng.normal(size=n - q) * 0.5])
        z = np.concatenate([lam, rng.normal(size=2 * m) * 0.7])
        o = minimize(f, z, jac=True, method='L-BFGS-B', options=dict(maxiter=250, maxfun=400))
        a, b = geom(o.x[n:])[:2]; out.append((-o.fun, np.sort(o.x[:n]) - o.x[:n].min(), a, b))
        if time.time() - t0 > 900: break
    out.sort(key=lambda q: -q[0]); print('n', n, 'm', m, 'delta', delta, 'starts', len(out), 'best values of (1/2N) log(K/K_ref):', [round(o[0], 4) for o in out[:12]])
    seen = []
    for o in out:
        if all(abs(o[0] - q) > 3e-3 for q in seen):
            seen.append(o[0]); print('   %.4f' % o[0], 'lam', np.round(o[1], 2), 'E', [(round(x, 3), round(y, 3)) for x, y in zip(o[2], o[3])])
        if len(seen) >= 6: break
    sys.stdout.flush()
