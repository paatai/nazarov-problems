# Curated by Paata Ivanisvili
# phi_n = e^{i lam_n t} - sum_{j<n} a_j e^{i lam_j t} orthogonal in L2(E) to the lower exponentials.
# Question: does phi_n have zeros in the open lower half-plane?  (AP case: no, by Szego.)
# Winding of psi(t) = phi_n(t) e^{-i lam_n t} along the real line: psi -> 1 as Im z -> -infinity.
import sys, numpy as np, mpmath as mp
mp.mp.dps = 40

def coeffs(lam, ivs):
    n = len(lam)
    G = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            d = mp.mpf(lam[j]) - mp.mpf(lam[i])
            s = mp.mpc(0)
            for a, b in ivs:
                a = mp.mpf(a); b = mp.mpf(b)
                s += (b - a) if i == j else (mp.expj(d * b) - mp.expj(d * a)) / (1j * d)
            G[i, j] = s          # <e_j, e_i>
    # want c with c_n = 1 and <phi, e_i> = 0 for i<n : sum_j c_j G[i,j] = 0, i<n
    A = G[:n - 1, :n - 1]
    rhs = -G[:n - 1, n - 1]
    c = mp.lu_solve(A, rhs)
    c = [c[k] for k in range(n - 1)] + [mp.mpf(1)]
    nrm = sum((mp.conj(c[i]) * G[i, j] * c[j] for i in range(n) for j in range(n)), mp.mpc(0)).real
    return c, nrm

def winding(lam, c, L, M):
    t = np.linspace(-L, L, M)
    cc = np.array([complex(v) for v in c])
    f = (cc[None, :] * np.exp(1j * np.outer(t, np.array(lam) - lam[-1]))).sum(1)
    ang = np.unwrap(np.angle(f))
    return (ang[-1] - ang[0]) / (2 * np.pi), np.max(np.abs(np.diff(ang))), np.max(np.abs(ang - ang[0])) / (2 * np.pi)

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
bad = 0
for trial in range(60):
    n = int(rng.integers(3, 7))
    lam = np.sort(rng.uniform(0, rng.choice([3, 10, 30]), size=n))
    m = int(rng.integers(1, 4))
    pts = np.sort(rng.uniform(0, 1, size=2 * m))
    ivs = [(pts[2 * i], pts[2 * i + 1]) for i in range(m)]
    c, nrm = coeffs(lam, ivs)
    w, mx, sp = winding(lam, c, 400.0, 800001)
    flag = '' if abs(w) < 1.5 else '  <-- zeros in lower half-plane'
    if flag: bad += 1
    print('n', n, 'm', m, 'lam', np.round(lam, 2), 'E', [tuple(np.round(v, 2)) for v in ivs], 'winding %.2f' % w, 'maxstep %.2f' % mx, 'osc %.2f' % sp, flag)
    sys.stdout.flush()
print('bad', bad)
