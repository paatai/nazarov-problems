# Curated by Paata Ivanisvili
# Pair convexity.  p_ij(t) = det(e^{i lam t}; t, z_i, z_j, t''), i,j in {1,2} (z_i,z_i = double zero), t'' = N-2 further real zeros, all in I=[0,1].
# V(t) = log|p_11(t) p_22(t) / p_12(t)^2|.  Claim tested for kappa = S/N <= kappa_1:  V(x) >= V(t) for all t in I, x = maximum point of |p_12| on I.
# (It would give: the maximum of the log-mean functional over the zeros is attained when all zeros coincide.)
import sys, numpy as np, mpmath as mp
N = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); trials = int(sys.argv[3]); kmin, kmax = float(sys.argv[4]), float(sys.argv[5])
mp.mp.dps = 40
def null(rows):
    # unit vector orthogonal (bilinear) to N rows of length N+1, high precision
    A = mp.matrix(rows); m = A.rows
    B = A[:, 0:m]; b = -A[:, m]
    x = mp.lu_solve(B, b); return np.array([complex(v) for v in x] + [1.0 + 0j]), x
t = np.linspace(0, 1, 101); res = []
for tr in range(trials):
    kap = rng.uniform(kmin, kmax); S = kap * N; r = rng.random()
    if r < 0.35: u = (rng.random(N + 1) < rng.uniform(0.15, 0.85)).astype(float) + 0.03 * rng.normal(size=N + 1)
    elif r < 0.55: u = np.arange(N + 1) / N + 0.1 * rng.normal(size=N + 1) / N
    else: u = rng.random(N + 1)
    u = np.sort(u); lam = (u - u[0]) / (u[-1] - u[0] + 1e-12) * S - S / 2
    z = rng.uniform(0, 1, size=2)
    if abs(z[0] - z[1]) < 0.05: continue
    tt = rng.uniform(0, 1, size=N - 2) if rng.random() < 0.5 else rng.choice(z, size=N - 2) + 0.03 * rng.normal(size=N - 2)
    L = [mp.mpf(float(v)) for v in lam]
    row = lambda s: [mp.expj(l * s) for l in L]
    drow = lambda s: [1j * l * mp.expj(l * s) for l in L]
    # t'' may contain (nearly) repeated points: use them as they are (40 digits)
    base = [row(mp.mpf(float(s))) for s in tt]
    a, b = mp.mpf(float(z[0])), mp.mpf(float(z[1]))
    out = []
    try:
        for rows in ([row(a), drow(a)], [row(b), drow(b)], [row(a), row(b)]):
            A = mp.matrix(base + rows); m = N
            x = mp.lu_solve(A[:, 0:m], -A[:, m]); out.append([x[i] for i in range(m)] + [mp.mpf(1)])
    except ZeroDivisionError: continue
    vals = []
    for c in out: vals.append(np.array([float(mp.log(abs(mp.fsum(c[j] * mp.expj(L[j] * s) for j in range(N + 1))) + mp.mpf(10) ** -35)) for s in map(float, t)]))
    ok = np.min(np.abs(t[:, None] - np.concatenate([z, tt])[None, :]), axis=1) > 4e-3
    V = vals[0] + vals[1] - 2 * vals[2]; ix = int(np.argmax(vals[2]))
    if not ok[ix]: continue
    ex = (V[ok] - V[ix]).max(); j = np.where(ok)[0][np.argmax(V[ok])]
    res.append((ex, kap, lam / S + 0.5, z, tt, t[ix], t[j], (V[ok]).max() - V[ok].min()))
bad = sorted([r for r in res if r[0] > 1e-4], key=lambda r: r[1])
print('N', N, 'cases', len(res), 'violations of V(x) = max V:', len(bad), 'smallest kappa of a violation:', [round(b[1], 2) for b in bad[:6]])
for b in bad[:4]: print('   excess %.5f kappa %.3f' % b[:2], 'lam/S', np.round(b[2], 2), 'z', np.round(b[3], 3), "t''", np.round(b[4], 2), 'x %.2f argmax V %.2f osc V %.4f' % b[5:])
sys.stdout.flush()
