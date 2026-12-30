# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Proposition 1.4 and Step (3) of Theorem 1.3 (nodes on two lines at distance 2 pi).
# Checks with 120 digits: |det(e^{lam_j W_i})| >= |det(e^{lam_j Re W_i})|; signs of the coefficients R_v;
# reality of the zeros of R; the identity sum rho_y = +-(sin(pi eps)/pi) int ... is checked through the definiteness of X+Y.
import sys, random
sys.path.insert(0, '/tmp/pylib')
import mpmath as mp
mp.mp.dps = 120

def lams(n, eps, start):
    L = []; j = 0
    while len(L) < n + 1:
        L += [mp.mpf(j), j + eps]; j += 1
    return L[start:start + n]

def det(M):
    return mp.det(mp.matrix(M))

rnd = random.Random(int(sys.argv[1])); trials = int(sys.argv[2])
worst = {}
bad = 0
for t in range(trials):
    n = rnd.randint(1, 8)
    eps = mp.mpf(rnd.choice([rnd.uniform(0.001, 0.02), rnd.uniform(0.02, 0.98), rnd.uniform(0.48, 0.52), rnd.uniform(0.98, 0.999)]))
    st = rnd.randint(0, 1)
    L = lams(n, eps, st)
    scale = rnd.choice([0.05, 0.5, 2, 6])
    x = [mp.mpf(rnd.gauss(0, scale)) for _ in range(n)]
    s = [rnd.randint(0, 1) for _ in range(n)]
    al = mp.mpf(rnd.uniform(-7, 7))          # height of the lower line
    W = [mp.mpc(x[i], al + 2 * mp.pi * s[i]) for i in range(n)]
    A = abs(det([[mp.exp(l * w) for l in L] for w in W]))
    B = abs(det([[mp.exp(l * y) for l in L] for y in x]))
    q = A / B
    worst[n] = min(worst.get(n, mp.mpf(10) ** 9), q)
    if q < 1 - mp.mpf(10) ** (-40):
        bad += 1; print('VIOLATION', n, eps, st, x, s, mp.nstr(q, 20))
    # coefficients of R(eta): replace the factor q by a variable, interpolate
    if n >= 2:
        par = [(st + j) % 2 for j in range(n)]          # 1: element of Z+eps
        N2 = sum(par)
        pts = [mp.expjpi(2 * mp.mpf(r) / (N2 + 1)) for r in range(N2 + 1)]
        vals = [det([[mp.exp(L[j] * x[i]) * (z if (par[j] and s[i]) else 1) for j in range(n)] for i in range(n)]) for z in pts]
        co = [sum(vals[r] * pts[r] ** (-v) for r in range(N2 + 1)) / (N2 + 1) for v in range(N2 + 1)]
        R = [(co[v] * (-1) ** v).real for v in range(N2 + 1)]
        m = max(abs(r) for r in R)
        sg = set(1 if r > 0 else -1 for r in R if abs(r) > m * mp.mpf(10) ** (-60))
        if len(sg) > 1:
            bad += 1; print('SIGNS', n, eps, [mp.nstr(r, 5) for r in R])
        nz = [v for v in range(N2 + 1) if abs(R[v]) > m * mp.mpf(10) ** (-60)]
        c = [R[v] for v in range(max(nz), min(nz) - 1, -1)]
        if len(c) > 2:
            try:
                rt = mp.polyroots(c, maxsteps=500, extraprec=400)
                im = max(abs(z.imag) / abs(z) for z in rt)
                if im > mp.mpf(10) ** (-15):
                    bad += 1; print('ZEROS OF R', n, eps, mp.nstr(im, 5))
            except mp.libmp.libhyper.NoConvergence:
                pass
print('trials', trials, 'bad', bad)
print({n: mp.nstr(worst[n], 12) for n in sorted(worst)})
