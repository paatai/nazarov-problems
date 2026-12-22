# Curated by Paata Ivanisvili
# Hostile audit A, N080.  End-to-end test of Proposition S4 of the report (local approximation with exponential loss)
# in the scalar case: g = sum c_m e(m theta), Lambda = best set of 2n+1 frequencies for F(Lambda) = sum |c_m|^2 Theta^2,
# partition of the circle into N intervals of length M tau, explicit p_i, and the pointwise bound
#     |g-p_i| <= M e^M ( |g_0| + sum_k mean_{J_i} |tau^r h_k| )      (the mean is <= the maximal function),
# together with ||tau^r h_k|| <= (6 pi)^r F(Lambda)^{1/2} and ||g_0|| <= F(Lambda)^{1/2}.
import itertools, math
import numpy as np
import mpmath as mp
mp.mp.dps = 50
rng = np.random.default_rng(5)
viol = 0; tight = 0.0; tested = 0; tightn = 0.0
for trial in range(120):
    n = int(rng.integers(1, 4)); Ks = 2*n+2+int(rng.integers(0, 3)); K = 2*n+1
    Nint = int(rng.integers(1, 9)); M = float(rng.uniform(1.05, 9)); tau = 1/(M*Nint)
    span = int(rng.choice([Ks, 3*Ks, max(Ks, int(4/tau)), max(Ks, int(12/tau))]))
    ms = np.sort(rng.choice(np.arange(span), Ks, replace=False))-span//2
    c = (rng.normal(size=Ks)+1j*rng.normal(size=Ks))*10.0**(-rng.uniform(0, 5)*rng.random(Ks))
    w = np.abs(c)**2
    th = lambda d: np.minimum(1.0, tau*np.abs(d))
    T2 = th(ms[:, None]-ms[None, :])**2
    best = None
    for Y in itertools.combinations(range(Ks), K):
        F = float((w*T2[:, list(Y)].prod(axis=1)).sum())
        if best is None or F < best[0]:
            best = (F, Y)
    F, Y = best; Lam = [int(ms[i]) for i in Y]
    eps = math.sqrt(F)
    # partition of the spectrum
    owner = np.zeros(Ks, int)
    for q in range(Ks):
        for k, l in enumerate(Lam, 1):
            if abs(ms[q]-l) < 1/tau:
                owner[q] = k; break
    n0 = math.sqrt(sum(w[q] for q in range(Ks) if owner[q] == 0))
    if n0 > eps*(1+1e-9): viol += 1
    groups = []
    for k, l in enumerate(Lam, 1):
        idx = [q for q in range(Ks) if owner[q] == k]
        if not idx: continue
        Lk = [x for x in Lam if abs(x-l) < 2/tau]; r = len(Lk)
        hc = [complex(c[q])*np.prod([2j*np.pi*(ms[q]-x) for x in Lk])*tau**r for q in idx]
        nh = math.sqrt(sum(abs(x)**2 for x in hc))
        if nh > (6*math.pi)**r*eps*(1+1e-9)+1e-300: viol += 1
        if eps > 0: tightn = max(tightn, nh/((6*math.pi)**r*eps))
        groups.append((idx, Lk, r, hc))
    for i in range(Nint):
        a = mp.mpf(i)/Nint; J = mp.mpf(1)/Nint
        xs = [a+J*(mp.mpf(s)+mp.mpf('0.5'))/40 for s in range(40)]
        err = [mp.fsum(mp.mpc(c[q])*mp.expjpi(2*int(ms[q])*x) for q in range(Ks) if owner[q] == 0) for x in xs]
        g0 = [abs(e) for e in err]
        Phi = mp.mpf(0)
        for idx, Lk, r, hc in groups:
            A = mp.matrix(r, r); b = mp.matrix(r, 1)
            for s in range(r):
                for j in range(r): A[s, j] = (mp.mpf(Lk[j])*tau)**s if s else mp.mpf(1)
                b[s] = mp.fsum(mp.mpc(c[q])*mp.expjpi(2*int(ms[q])*a)*((mp.mpf(int(ms[q]))*tau)**s if s else 1) for q in idx)
            sol = mp.lu_solve(A, b)
            for t, x in enumerate(xs):
                gk = mp.fsum(mp.mpc(c[q])*mp.expjpi(2*int(ms[q])*x) for q in idx)
                pk = mp.fsum(sol[j]*mp.expjpi(2*Lk[j]*(x-a)) for j in range(r))
                err[t] += gk-pk
            G = 200
            Phi += mp.fsum(abs(sum(hc[u]*mp.expjpi(2*int(ms[q])*(a+J*(s+mp.mpf('0.5'))/G)) for u, q in enumerate(idx))) for s in range(G))/G
        for t in range(len(xs)):
            bound = mp.mpf(M)*mp.exp(M)*(g0[t]+Phi)
            tested += 1
            if abs(err[t]) > bound*(1+mp.mpf('1e-2'))+mp.mpf(10)**-30: viol += 1
            if bound > mp.mpf(10)**-25: tight = max(tight, float(abs(err[t])/bound))
print(f'points tested {tested}, violations {viol}, largest |g-p|/(M e^M Phi) = {tight:.4f}, largest ||tau^r h_k||/((6 pi)^r F^(1/2)) = {tightn:.4f}')
