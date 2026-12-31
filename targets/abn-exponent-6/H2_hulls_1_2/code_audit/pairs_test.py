# Curated by Paata Ivanisvili
# Test of the theorem on examples: E(S,Sigma) = log 1/(1-lambda_1), lambda_1 the largest eigenvalue of P_S Q_Sigma P_S (Nystroem, Gauss-Legendre), |S| = 1, |Sigma| = T, |hull| <= 1.2 |set|, 2 to 4 components.
# Compared with E for two intervals with the same T. Hill climbing tries to violate E(S,Sigma) <= E(interval,interval).
import numpy as np, time
rng = np.random.default_rng(7); GX = {n: np.polynomial.legendre.leggauss(n) for n in range(4, 80)}
def blocks(l, g): 
    a = 0; B = []
    for i in range(len(l)): B.append((a, a+l[i])); a += l[i]+(g[i] if i < len(g) else 0)
    return B
def E(l, g, m, k, T):
    S = blocks(l, g); Z = blocks(m*T, k*T); X = []; W = []
    for a, b in S: n = int(min(79, 14+4.5*T*1.2*(b-a)+6*(b-a > .05))); x, w = GX[n]; X.append((a+b)/2+(b-a)/2*x); W.append((b-a)/2*w)
    X = np.concatenate(X); W = np.sqrt(np.concatenate(W)); D = X[:, None]-X[None]; K = np.zeros(D.shape, complex)
    for a, b in Z: K += np.exp(1j*np.pi*(a+b)*D)*(b-a)*np.sinc((b-a)*D)
    M = K*W[:, None]*W[None]; lam = np.linalg.eigvalsh(M)[-1]; return -np.log(max(1-lam, 1e-16))
def norm(l, g):
    l = abs(l)+1e-4; l = l/l.sum(); g = abs(g)+1e-5; s = g.sum(); return l, (g*(.2/s) if s > .2 else g)
for T in (3., 5., 7.):
    E0 = E(np.array([1.]), np.array([]), np.array([1.]), np.array([]), T); best = -9; arg = None; t0 = time.time(); cnt = 0
    while time.time()-t0 < 60:
        p, q = rng.integers(2, 5, 2); l, g = norm(rng.exponential(size=p), rng.exponential(size=p-1)*.1); m, k = norm(rng.exponential(size=q), rng.exponential(size=q-1)*.1)
        if rng.random() < .5: g = g*.2/g.sum(); k = k*.2/k.sum()          # gaps of total length .2 (otherwise the climb goes to two intervals)
        full = abs(g.sum()-.2) < 1e-9 and abs(k.sum()-.2) < 1e-9; cur = E(l, g, m, k, T); h = .3
        for it in range(60):
            l2, g2 = norm(l*np.exp(h*rng.normal(size=p)), g*np.exp(h*rng.normal(size=p-1))); m2, k2 = norm(m*np.exp(h*rng.normal(size=q)), k*np.exp(h*rng.normal(size=q-1)))
            if full: g2 = g2*.2/g2.sum(); k2 = k2*.2/k2.sum()
            v = E(l2, g2, m2, k2, T); cnt += 1
            if v > cur: cur, l, g, m, k = v, l2, g2, m2, k2
            else: h = max(h*.95, .02)
        if cur-E0 > best: best = cur-E0; arg = (l.round(4).tolist(), g.round(4).tolist(), m.round(4).tolist(), k.round(4).tolist())
    print(f'T = {T}: E(interval,interval) = {E0:.4f} (pi T = {np.pi*T:.3f}); {cnt} pairs; largest E(S,Sigma)-E(interval,interval) = {best:.4f} at {arg}', flush=True)
