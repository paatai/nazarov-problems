"""Audit (evidence only): (2.1) and the inequalities of Corollary 2 (b); Lemma 3.1; Lemma 3.2 with the explicit Lambda;
Theorem 4 (b) on flat tori; numbers in the remarks (hexagonal pattern, square grid, quotient in Theorem 4 (a))."""
import numpy as np
from scipy.special import jn_zeros, j0, gammaln, jv
rng = np.random.default_rng(2)
j1 = jn_zeros(0, 1)[0]


def theta(n):
    """smallest zero of P_n(cos t) by Newton in t"""
    t = j1 / np.sqrt(n * n + n + 1 / 3)
    for _ in range(30):
        x = np.cos(t); p0, p1 = 1.0, x
        for k in range(2, n + 1):
            p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
        if n == 0: break
        dp = n * (p0 - x * p1) / (1 - x * x)
        dt = p1 / (dp * np.sin(t)); t += dt
        if abs(dt) < 1e-15: break
    return t


ns = list(range(2, 400)) + [1000, 3000]
th = np.array([theta(n) for n in ns]); N = np.array(ns, float)
print('(2.1): min theta_n sqrt(n^2+n+2/5)/j1 =', f'{np.min(th * np.sqrt(N ** 2 + N + 0.4)) / j1:.9f}', ' (>= 1)')
print('       min of theta_n (n+1/2)/j1 =', f'{np.min(th * (N + 0.5)) / j1:.6f}', '(Szego: < 1)   n theta_n -> j1:', f'{N[-1] * th[-1] / j1:.6f}')
M = np.where(N % 2 == 0, N * (N + 2) / 2, (N + 1) ** 2 / 2); s = np.sin(th)
even = N % 2 == 0
print('Cor 2 (b): min over even n of M_n - 1 - n/sin =', f'{np.min((M - 1 - N / s)[even]):.4f}', '; stated lower bound at the same n:', f'{(0.0142 * N ** 2 + 0.742 * N - 1)[even][np.argmin((M - 1 - N / s)[even])]:.4f}')
print('           stated bounds below the true values:', bool(np.all((M - 1 - N / s - (0.0142 * N ** 2 + 0.742 * N - 1))[even] >= 0)), bool(np.all((M - 2 - (N - 1) / s - (0.0142 * N ** 2 + 1.228 * N - 1.243))[~even] >= 0)))
H = np.where(even, N ** 2 - 3 * N + 4, N ** 2 - 3 * N + 3); B = np.where(even, N / s, 1 + (N - 1) / s)
print('Harnack (components on the sphere) against Theorem 1, n = 2..8:', [(int(n), int(h), round(float(b), 2)) for n, h, b in zip(N[:7], H[:7], B[:7])], ' Theorem 1 smaller for all n >= 4:', bool(np.all((B < H)[N >= 4])))

# Lemma 3.1, 3.2
s_ = np.linspace(0, 2 * np.pi, 200001)[:-1]
worst = 0
for d in (1, 3, 8, 20):
    for trial in range(40):
        kind = trial % 4
        if kind == 0: r = [(rng.normal(), rng.normal()) for _ in range(d + 1)]; T = sum(a * np.cos(k * s_) + b * np.sin(k * s_) for k, (a, b) in enumerate(r)); D = sum(k * (-a * np.sin(k * s_) + b * np.cos(k * s_)) for k, (a, b) in enumerate(r))
        else:
            z = rng.uniform(0, 2 * np.pi, 2 * d) if kind == 1 else rng.uniform(0, 0.3, 2 * d) if kind == 2 else np.repeat(rng.uniform(0, 2 * np.pi), 2 * d)
            T = np.prod([np.sin((s_ - w) / 2) for w in z], axis=0); D = T * sum(0.5 / np.tan((s_ - w) / 2 + 1e-14) for w in z)
        q = np.abs(D) / np.maximum(np.abs(T), 1e-300)
        for lam in (0.3 * d, d, 3 * d, 20 * d):
            worst = max(worst, np.mean(q > lam) * 2 * np.pi * lam / (8 * d))
print('Lemma 3.1: max |{|T\'/T| > lam}| lam/(8 d) =', f'{worst:.3f}', '(<= 1)')
R, n = 2.0, 40
rho = R / n
zeta = rho * np.exp(2j * np.pi * np.arange(48) / 48)
bad = 0; vals = []
for trial in range(60):
    kind = trial % 3
    if kind == 0: z = rng.uniform(0, 2 * np.pi, 2 * n)
    elif kind == 1: h = rng.uniform(0, 2 * np.pi, n) + 1j * rng.exponential(0.05, n); z = np.concatenate([h, np.conj(h)])
    else: z = rng.normal(1.0, 0.05, 2 * n)
    s = rng.uniform(0, 2 * np.pi, 400)
    l0 = np.sum(np.log(np.abs(np.sin((s[:, None] - z) / 2))), axis=1)
    lm = np.max(np.sum(np.log(np.abs(np.sin((s[:, None, None] + zeta[None, :, None] - z) / 2))), axis=2), axis=1)
    nz = np.abs(((s[:, None] - z.real + np.pi) % (2 * np.pi)) - np.pi + 0j - 1j * z.imag)
    Sig = np.sum(np.minimum(1, rho ** 2 / nz ** 2), axis=1); lr = np.abs(np.sum(0.5 / np.tan((s[:, None] - z) / 2), axis=1).real) / n
    kap = np.min(nz, axis=1) / rho; K1 = np.maximum(Sig, 1); K2 = np.maximum(lr, 1); kap = np.minimum(kap, 0.999)
    Lam = 4 * K1 * np.log(3 * np.pi / kap) + np.pi ** 2 / 2 * K1 + K2 * R + 8 * K1 / kap
    bad += np.sum(lm - l0 > Lam); vals.append(np.max((lm - l0) / Lam))
print('Lemma 3.2: violations of log|T(s+zeta)/T(s)| <= Lambda(K1,K2,kappa,R):', int(bad), ' largest quotient', f'{max(vals):.3f}')

# Theorem 4 (b): flat torus R^2/(2 pi Z)^2, frequencies on circles |k|^2 = m
print('Theorem 4 (b), T = R^2/(2 pi Z)^2:  length/(lambda |T|/2), N, bound')
G = 1024; x = np.arange(G) * 2 * np.pi / G; X, Y = np.meshgrid(x, x, indexing='ij')
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def tor(f):
    f = np.where(f == 0, 1e-300, f); s = f > 0; I = np.arange(G * G).reshape(G, G); r = lambda A, a, b: np.roll(A, (-a, -b), (0, 1))
    # edges: 0 horizontal, 1 vertical, 2 diagonal; triangles (00,10,11), (00,01,11)
    e0, e1, e2 = I, I + G * G, I + 2 * G * G; h = 2 * np.pi / G
    cr = [s != r(s, 1, 0), s != r(s, 0, 1), s != r(s, 1, 1)]
    lam = [f / (f - r(f, 1, 0) + 1e-300), f / (f - r(f, 0, 1) + 1e-300), f / (f - r(f, 1, 1) + 1e-300)]
    A, Bb, Ln = [], [], []
    P = {}
    P['00-10'] = (lam[0], 0 * f); P['00-01'] = (0 * f, lam[1]); P['00-11'] = (lam[2], lam[2]); P['10-11'] = (1 + 0 * f, r(lam[1], 1, 0)); P['01-11'] = (r(lam[0], 0, 1), 1 + 0 * f)
    C = {'00-10': (cr[0], e0), '00-01': (cr[1], e1), '00-11': (cr[2], e2), '10-11': (r(cr[1], 1, 0), r(e1, 1, 0)), '01-11': (r(cr[0], 0, 1), r(e0, 0, 1))}
    for tri in (('00-10', '10-11', '00-11'), ('00-01', '01-11', '00-11')):
        for a in range(3):
            for b in range(a + 1, 3):
                m = C[tri[a]][0] & C[tri[b]][0]
                A.append(C[tri[a]][1][m]); Bb.append(C[tri[b]][1][m]); Ln.append(h * np.hypot(P[tri[a]][0][m] - P[tri[b]][0][m], P[tri[a]][1][m] - P[tri[b]][1][m]))
    A, Bb, Ln = map(np.concatenate, (A, Bb, Ln)); ids = np.unique(np.concatenate([A, Bb])); a = np.searchsorted(ids, A); b = np.searchsorted(ids, Bb)
    nc, lab = connected_components(coo_matrix((np.ones(len(a)), (a, b)), shape=(len(ids),) * 2), directed=False)
    return nc, np.bincount(lab[a], weights=Ln, minlength=nc)
for m in (25, 65, 325):
    lam_ = np.sqrt(m); K = [(a, b) for a in range(-20, 21) for b in range(-20, 21) if a * a + b * b == m and (a > 0 or (a == 0 and b > 0))]
    best = (0, 0, 9)
    for tr in range(12):
        w = rng.normal(size=len(K)) * (rng.random(len(K)) < rng.choice([1, 0.5])); w[0] += 0.1
        f = sum(w[i] * np.cos(k[0] * X + k[1] * Y + rng.uniform(0, 2 * np.pi)) for i, k in enumerate(K))
        Nn, L = tor(f); best = (max(best[0], L.sum() / (lam_ * 4 * np.pi ** 2 / 2)), max(best[1], Nn), min(best[2], L.min() / (2 * np.pi * j1 / lam_)))
    print(f'   lambda^2 = {m}: {best[0]:.4f}  {best[1]}  {lam_ ** 2 * 4 * np.pi ** 2 / (4 * np.pi * j1) + lam_ * 2 * np.pi:.1f}   shortest component / (2 pi j1/lambda) = {best[2]:.4f}')

# hexagonal pattern u = cos x + cos(x/2 + sqrt3/2 y) + cos(x/2 - sqrt3/2 y)
u = lambda r, p: np.cos(r * np.cos(p)) + 2 * np.cos(r * np.cos(p) / 2) * np.cos(np.sqrt(3) / 2 * r * np.sin(p))
from scipy.optimize import brentq
ph = np.arange(3600) * 2 * np.pi / 3600; rr = np.array([brentq(lambda r: u(r, p), 1.5, 3.2) for p in ph])
xy = np.c_[rr * np.cos(ph), rr * np.sin(ph)]; Lh = np.sum(np.linalg.norm(xy - np.roll(xy, -1, 0), axis=1))
print('hexagonal pattern: length/(2 pi j1) =', f'{Lh / (2 * np.pi * j1):.5f}', '; number per n^2 on the sphere =', f'{4 * np.pi / (8 * np.pi ** 2 / np.sqrt(3)):.4f}', '; square grid 1/pi =', f'{1 / np.pi:.4f}')
print('quotient in Theorem 4 (a):', [round(float(j * np.exp(gammaln((d + 1) / 2) - gammaln(d / 2 + 1)) / (2 * np.sqrt(np.pi))), 4) for d, j in ((2, j1), (3, np.pi), (4, jn_zeros(1, 1)[0]), (12, jn_zeros(5, 1)[0]))])
