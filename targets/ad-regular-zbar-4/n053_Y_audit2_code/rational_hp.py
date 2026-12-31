# Curated by Paata Ivanisvili
# Test of Sections 4-6 of the text for rational C (finitely many atoms): the highest pass, the integers (5.1),
# the leading term of (A), and the sign of (6.2).
import numpy as np, mpmath as mp
mp.mp.dps = 160
rng = np.random.default_rng(5)
def run(seed):
    rng = np.random.default_rng(seed)
    N = int(rng.integers(4, 9))
    a = rng.normal(size=N) + 1j * rng.normal(size=N); m = rng.uniform(.2, 1.2, N)
    C = lambda z: (m / (np.asarray(z)[..., None] - a)).sum(-1)
    C1 = lambda z: -(m / (np.asarray(z)[..., None] - a)**2).sum(-1)
    C2 = lambda z: 2 * (m / (np.asarray(z)[..., None] - a)**3).sum(-1)
    P = np.poly1d([0.])
    for k in range(N):
        q = np.poly1d([m[k]])
        for j in range(N):
            if j != k: q = q * np.poly1d([1, -a[j]])**2
        P = P + q
    crit = P.roots
    for _ in range(20): crit = crit - C1(crit) / C2(crit)
    phi = rng.uniform(0, 2 * np.pi); L = 12.0
    s = np.linspace(-L, L, 4001); bd = np.concatenate([s + 1j * L, s - 1j * L, L + 1j * s, -L + 1j * s])
    Mt = (np.exp(1j * phi) * C(bd)).real.max()
    n = np.exp(1j * rng.uniform(0, 2 * np.pi)); h = np.sort((a * np.conj(n)).real); k = int(rng.integers(1, N)); a0 = (h[k - 1] + h[k]) / 2
    om = ((a * np.conj(n)).real > a0).astype(int)
    def end(z, direction):
        # follow the ascending line by steps in C with Newton correction
        x = 1e-6; z = z + direction * np.sqrt(x); w0 = C(z) ; w = w0; dx = 1e-6
        while True:
            d = np.abs(z - a).min()
            if d < 1e-4 * 1 and abs(w) > 1e3: return int(np.argmin(np.abs(z - a)))
            dx = min(0.02 * abs(C1(z)) * d, 0.02 * abs(C1(z) / C2(z) * C1(z)) + 1e-9)
            w = w + np.exp(-1j * phi) * dx; z = z + np.exp(-1j * phi) * dx / C1(z)
            for _ in range(3): z = z - (C(z) - w) / C1(z)
    Z = []
    for zc in crit:
        pc = (np.exp(1j * phi) * C(zc)).real
        if pc <= Mt: continue
        d = np.sqrt(2 * np.exp(-1j * phi) / C2(zc)); e1, e2 = end(zc, d), end(zc, -d)
        if om[e1] != om[e2]: Z.append((pc, zc, d, e1, e2))
    if not Z: return None
    Z.sort(key=lambda q: -q[0]); M0, zc, d, e1, e2 = Z[0]
    n1 = om[e2] - om[e1]
    lim = n1 * (a[e1] - a[e2]); sign = (np.conj(n) * lim).real   # <n, lim R_+^z> with n^2 = -n^1
    aa = [mp.mpc(v) for v in a]; mm = [mp.mpf(v) for v in m]
    def Cmp(z): return mp.fsum(q / (z - p) for p, q in zip(aa, mm))
    gap = M0 - (Z[1][0] if len(Z) > 1 else Mt); out = []
    for r in [6 / gap, 12 / gap, 24 / gap]:
        t = mp.mpf(r) * mp.exp(1j * mp.mpf(phi)); D = mp.mpc(0)
        # exact D_b = sum over the atoms in P of the integrals over small circles
        for k in range(N):
            if not om[k]: continue
            rad = mp.mpf(min(abs(a[k] - a[j]) for j in range(N) if j != k)) * mp.mpf('0.6'); K = 2400
            D += mp.fsum(mp.exp(t * Cmp(aa[k] + rad * mp.expjpi(mp.mpf(2 * q) / K))) * rad * mp.expjpi(mp.mpf(2 * q) / K) for q in range(K)) * 2j * mp.pi / K
        pred = mp.exp(t * Cmp(mp.mpc(zc))) * n1 * 2j * mp.mpc(d) * mp.gamma(1.5) / mp.sqrt(r)
        out.append(complex(D / pred))
    return N, M0, Mt, len(Z), n1, sign, out
for seed in (5, 7, 12):
    q = run(seed)
    if q: print('N=%d  M0=%.3f  Mt=%.3f  #Z=%d  n=%+d  <n,lim R+>=%.3f  D/pred at three r: ' % q[:6], ['%.3f%+.3fi' % (v.real, v.imag) for v in q[6]])
    else: print('no pass above Mt separates')
