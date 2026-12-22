# Curated by Paata Ivanisvili
"""Lemma 6.1 for a balanced pair with FOUR arcs (two on one circle, neighbours on both sides, normal component of both signs). Evidence only.
Unknowns: masses at the Gauss-Chebyshev nodes (first kind) of every arc; equations: Im A = 0 at the nodes of the second kind, and the given masses.
Kernel x/(x-y): formula (3.2) on a common circle, direct otherwise."""
import numpy as np
def nodes(n): return np.cos((np.arange(n) + .5) * np.pi / n)
def coll(n): return np.cos(np.arange(1, n) * np.pi / n)
def kern(rx, tx, ry, ty):
    if rx == ry: return .5 - .5j / np.tan((tx[:, None] - ty[None, :]) / 2)
    x = rx * np.exp(1j * tx)[:, None]; return x / (x - ry * np.exp(1j * ty)[None, :])
def solve(arcs, mass, ns):
    off = np.concatenate([[0], np.cumsum(ns)]); N = off[-1]; A = np.zeros((N, N)); b = np.zeros(N)
    for i, (r, c, l) in enumerate(arcs):
        o, n = off[i], ns[i]; tx = c + l * coll(n)
        for j, (R, C, L) in enumerate(arcs): A[o:o + n - 1, off[j]:off[j + 1]] = l * kern(r, tx, R, C + L * nodes(ns[j])).imag
        A[o + n - 1, o:o + n] = 1; b[o + n - 1] = mass[i]
    u = np.linalg.solve(A, b); return u, off
def field(arcs, u, off, ns, r, tx): return sum(kern(r, tx, R, C + L * nodes(ns[j])) @ u[off[j]:off[j + 1]] for j, (R, C, L) in enumerate(arcs))
def dens(u, off, ns, i, l, s):                      # g = q/w, w = (l^2-(t-c)^2)^(1/2), q interpolated at the points s in (-1,1)
    f = np.polynomial.chebyshev.chebfit(nodes(ns[i]), u[off[i]:off[i + 1]] * ns[i] / np.pi, min(ns[i] - 1, 200)); return np.polynomial.chebyshev.chebval(s, f) / (l * np.sqrt(1 - s * s))
K = [(1., -.04, .06), (1., .09, .03), (1.15, -.01, .02), (.87, .03, .02)]; MK = [1., .5, .52, .52]   # the hypothesis |n| <= (pi/2) g holds (printed ratio < 1)
nk = [260, 160, 200, 160]
u, off = solve(K, MK, nk); G, Nn = [], []
for i, (r, c, l) in enumerate(K):
    s = coll(nk[i]); G.append(dens(u, off, nk, i, l, s)); Nn.append(field(K, u, off, nk, r, c + l * s).real)
print('start: min g on the arcs', [round(g.min(), 2) for g in G], ' range of n', [(round(n.min(), 2), round(n.max(), 2)) for n in Nn], ' max |n|/((pi/2)g) =', round(max((abs(n) / g).max() for n, g in zip(Nn, G)) * 2 / np.pi, 3))
smooth = lambda x: np.where(x <= 0, 0, np.where(x >= 1, 1, np.exp(-1 / np.clip(x, 1e-9, None)) / (np.exp(-1 / np.clip(x, 1e-9, None)) + np.exp(-1 / np.clip(1 - x, 1e-9, None)))))
def chi(i, t): r, c, l = K[i]; d = l - abs(t - c); return smooth((d - .002) / (.8 * l))
eps1 = .02
for delta, h, q in ((.004, .002, 1e7), (.002, .001, 1e7), (.001, .0005, 1e7)):   # half length of the new arcs: h/q, tiny compared with all masses
    arcs, mass, ns = list(K), [], list(nk); par = []
    if delta < .0018: ns = [int(1.6 * n) for n in nk]
    uK, oK = solve(K, MK, ns[:4])
    for i, (r, c, l) in enumerate(K):
        J = int(round(2 * l / h)); mid = c - l + (np.arange(J) + .5) * 2 * l / J; cell = 2 * l / J
        n = field(K, uK, oK, ns[:4], r, mid).real; x = chi(i, mid); root = np.sqrt((n / np.pi) ** 2 + eps1 ** 2)
        a, b = x / 2 * (root + n / np.pi), x / 2 * (root - n / np.pi); tot = 0
        for sgn, v in ((1, a), (-1, b)):
            for t, m in zip(mid, v * cell):
                if m > 1e-4 * cell: arcs.append((r * (1 + sgn * delta), t, h / q)); par.append(m); tot += m
        mass.append(MK[i] - tot)
    mass += par; ns = ns + [3] * len(par); v, o = solve(arcs, mass, ns); out = []
    e2 = e3 = 0; pos = True; I = 0
    for i, (r, c, l) in enumerate(K):
        s = coll(ns[i]); t = c + l * s; g1 = dens(v, o, ns, i, l, s); n1 = field(arcs, v, o, ns, r, t).real
        g0 = dens(uK, oK, ns[:4], i, l, s); n0 = field(K, uK, oK, ns[:4], r, t).real; x = chi(i, t)
        e2 = max(e2, (abs(g1 - (g0 - x * abs(n0) / np.pi)) / g0).max()); e3 = max(e3, (abs(n1) - (1 - x) * abs(n0)).max()); pos &= g1.min() > 0; I += np.sum(abs(n1) * np.sqrt(1 - s * s)) * l * np.pi / ns[i]
    rel = 0; qmin = 9e9; F = 0
    for j in range(4, len(arcs)):
        r, c, l = arcs[j]; s = coll(3); w = v[o[j]:o[j + 1]] * 3 / np.pi; qmin = min(qmin, w.min() / (mass[j] / np.pi)); nn = abs(field(arcs, v, o, ns, r, c + l * s).real).max(); F = max(F, nn); rel = max(rel, nn * l / w.min())
    print(f"delta={delta}, cells {h}, {len(par)} new arcs: (ii) max|g'-(g-chi|n|/pi)|/g = {e2:.4f}; (iii) max(|n'|-(1-chi)|n|) on K = {e3:.4f}; int_K|n'| = {I:.4f} (before {sum(np.sum(abs(n)*np.sqrt(1-coll(m)**2))*a[2]*np.pi/m for n,m,a in zip(Nn,nk,K)):.4f}); g'>0 on K: {pos}; on L: min w g'/(m/pi) = {qmin:.3f}, max|n'| = {F:.1f}, max|n'|/g' = {rel:.4f}")
