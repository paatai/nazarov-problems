# Curated by Paata Ivanisvili
# B15, Section 2 in miniature: K_0 = closed disc u THICK labyrinth T (spine sector of half angle rho1, arcs of thickness exp(+-rho1)), one closed Jordan curve.
# Prescribed landscape B on the boundary (wells at the sites on BOTH sides of every arc), charge nu = N*mu0+nuB, zeros of w at the quantiles of nu
# along the whole closed curve (as the tips Im zz = 2 pi l in the text).  Output for lab_thick_run.cpp.
# usage: lab_thick_setup.py X alpha M p N D C2 s rho1 outfile
import numpy as np, sys, subprocess
import scipy.linalg as sl
X, al, M, p, N, D, C2, s, rho1 = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7]), float(sys.argv[8]), float(sys.argv[9])
out = sys.argv[10]; Rs, rd = 1.3, 0.5
lX = np.log(X); r = X ** (np.arange(M) - M * 1.0); b = np.cos(al / 2); t = 2 * np.arccos(b * np.cos(np.pi * (np.arange(p) + .5) / p))
sites = [rl * np.exp(1j * t) for rl in r]; q0 = p * lX

def seglog(z, a, bb):                                   # mean of log|z-w| over the segment [a,bb]
    u = (z[:, None] - a[None, :]); v = (z[:, None] - bb[None, :]); h = (bb - a)[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        f = np.where(u == 0, 0, u * np.log(np.abs(u) + 1e-300)) - np.where(v == 0, 0, v * np.log(np.abs(v) + 1e-300))
        g = u * np.angle(u / h) - v * np.angle(v / h)
        return ((f + 1j * g) / h).real - 1

mu_ = lambda z: np.log(np.maximum(np.abs(z), r[0]) / r[0]) / lX
Psi = lambda z: C2 + q0 / 2 * (mu_(z) ** 2 + mu_(z)) - D * mu_(z)
lP = lambda z, l: np.log(np.abs(1 - z / sites[l])).sum()
beta = np.array([[-D * l + sum(lP(c, i) for i in range(l)) for c in sites[l]] for l in range(M)])
Dc = np.array([Psi(sites[l]) - beta[l] for l in range(M)])
print("well depths %.2f to %.2f; log(1/(2 rho1)) = %.2f (closing of the other side)" % (Dc.min(), Dc.max(), np.log(1 / (2 * rho1))))

def B(z, lab):
    v = Psi(z).copy(); th = np.angle(z) % (2 * np.pi)
    for l in range(M):
        k = lab == l; v[k] -= (Dc[l][None, :] * np.exp(-((th[k][:, None] - t[None, :]) / s) ** 2)).sum(1)
    return v

tip = lambda v: np.sin(np.pi * v / 2) ** 2
rho = np.exp(rho1)
half = []                                                # upper side from the disc to 0: (label, function, panels)
f0 = rd; phi = Rs * np.tan(rho1) / rd
for _ in range(50): phi = np.arcsin((Rs + rd - rd * np.cos(phi)) * np.tan(rho1) / rd)
Rj = abs(-(Rs + rd) + rd * np.exp(1j * phi))
hi = Rj
for l in range(M - 1, -1, -1):
    ro, ri = r[l] * rho, r[l] / rho
    half.append((100, (lambda v, a=hi, c=ro: -(a + (c - a) * tip(v)) * np.exp(-1j * rho1)), 260))
    half.append((l, (lambda v, a=ro: a * np.exp(1j * (np.pi - rho1 + (al - np.pi + rho1) * tip(v)))), 620))
    half.append((l + 50, (lambda v, a=ro, c=ri: (a + (c - a) * tip(v)) * np.exp(1j * al)), 40))
    half.append((l, (lambda v, a=ri: a * np.exp(1j * (al + (np.pi - rho1 - al) * tip(v)))), 620))
    hi = ri
half.append((100, (lambda v, a=hi: -(a * (1 - tip(v))) * np.exp(-1j * rho1)), 260))
edges = list(half) + [(lb, (lambda v, g=g: np.conj(g(1 - v))), na) for lb, g, na in half[::-1]]
edges.append((200, (lambda v: -(Rs + rd) + rd * np.exp(-1j * (phi + (2 * np.pi - 2 * phi) * tip(v)))), 1000))   # disc, from the lower to the upper junction
lab, eid, V0, V1 = [], [], [], []
for k, (lb, f, na) in enumerate(edges):
    v = np.linspace(0, 1, na + 1); lab += [lb] * na; eid += [k] * na; V0.append(v[:-1]); V1.append(v[1:])
lab, eid, V0, V1 = np.array(lab), np.array(eid), np.concatenate(V0), np.concatenate(V1); n = len(lab)
gap = max(abs(edges[k][1](np.array([1.0]))[0] - edges[(k + 1) % len(edges)][1](np.array([0.0]))[0]) for k in range(len(edges)))
print("edges %d, panels %d, largest gap between consecutive edges %.1e" % (len(edges), n, gap))

def ev(fr):
    z = np.zeros(n, complex)
    for k in range(len(edges)): q = eid == k; z[q] = edges[k][1](V0[q] + (V1[q] - V0[q]) * fr)
    return z
K = 4; sub = [ev(q / K) for q in range(K + 1)]; m = ev(.5)
S = np.ones((n + 1, n + 1)); S[:n, :n] = 0
for q in range(K):
    for c0 in range(0, n, 1000): S[c0:min(c0 + 1000, n), :n] += seglog(m[c0:c0 + 1000], sub[q], sub[q + 1]) / K
S[n, n] = 0
lu = sl.lu_factor(S, overwrite_a=True)
mu0 = sl.lu_solve(lu, np.append(np.zeros(n), 1.0))[:n]; nuB = sl.lu_solve(lu, np.append(-B(m, lab), 0.0))[:n]
nu = N * mu0 + nuB; neg = -nu[nu < 0].sum()
print("N=%d log N=%.2f; negative part of the charge %.3f; smallest charge per panel on arcs %.3f; charge per edge:" % (N, np.log(N), neg, nu[lab < 50].min()), np.array([nu[eid == k].sum() for k in range(len(edges))]).round(0).astype(int))
cm = np.concatenate([[0], np.cumsum(np.maximum(nu, 1e-9))]); cm *= N / cm[-1]
q = np.arange(4 * N) / 4; j = np.minimum(np.searchsorted(cm, q, side='right') - 1, n - 1); fr = (q - cm[j]) / (cm[j + 1] - cm[j]); vv = V0[j] + (V1[j] - V0[j]) * fr
g = np.zeros(4 * N, complex)
for k in range(len(edges)): w = eid[j] == k; g[w] = edges[k][1](vv[w])
lam = lab[j]; isz = np.arange(4 * N) % 4 == 2; mid = np.arange(4 * N) % 4 == 0; zer = g[isz]
np.concatenate([[mid.sum() * 1.0, N * 1.0], g[mid].real, g[mid].imag, zer.real, zer.imag]).tofile('/tmp/ds_in.bin'); subprocess.check_call(['/tmp/dsum']); val = np.fromfile('/tmp/ds_out.bin')
dif = val + np.log(2) - B(g[mid], lam[mid]); med = np.median(dif); dif -= med
print("residual -log|w|+log 2-B-const at the midpoints: quantiles 1,5,95,99%%:" % (), np.quantile(dif, [.01, .05, .95, .99]).round(2), " extreme %.2f %.2f" % (dif.min(), dif.max()))
idx = np.log(np.maximum(np.abs(g), r[0]) / r[0]) / lX
with open(out, 'w') as f:
    f.write("%d %d %d %.17g\n" % (len(g), M * p, p, med))
    for z, i, x in zip(g, isz, idx): f.write("%.17g %.17g %d %.6f\n" % (z.real, z.imag, i, x))
    for l in range(M):
        for c in sites[l]: f.write("%.17g %.17g\n" % (c.real, c.imag))
sp = [np.abs(np.diff(g[(lam == l)][::4])).max() for l in range(M)]
print("largest distance of consecutive zeros on the arcs:", np.round(sp, 5), " thickness 2*rho1*r:", (2 * rho1 * r).round(5))
