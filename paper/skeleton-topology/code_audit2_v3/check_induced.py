"""Numerical test of the construction in the optional Section 11.6 (induced subgraphs); evidence only, floating point.

Gamma: two vertices joined by one edge.  O = Phi(D), Phi(zeta) = zeta/(1 - q zeta^2) (Neumann's oval, analytic boundary, two bulges and
a neck).  Torsion function T of O: explicit.  Exterior torsion function T_1 of D(0,R0) minus O: least squares with logarithmic poles.
Zeros: equidistributed on the boundary curves with respect to (|dT/dn| + |dT_1/dn|)/(2 pi).
Tested for the polynomial g_N: (1) R^-2 U_g(R.) is close to T, resp. T_1, up to one constant, off the boundary; (2) in a neighbourhood
of the closure of O there are exactly two maxima, one saddle joining them, and one saddle between any two neighbouring zeros on the
curve; (3) each of the latter has one ascending separatrix that ends at one of the two maxima and one that leaves the neighbourhood
and never ends at one of them.  So the induced subgraph of the skeleton on the two maxima is the single edge."""
import numpy as np
q, R0 = .55, 4.5
Phi = lambda s: s / (1 - q * s * s); dPhi = lambda s: (1 + q * s * s) / (1 - q * s * s) ** 2
H = lambda s: (1 + q * s * s) / (1 - q * s * s) / (1 - q * q); dH = lambda s: 4 * q * s / (1 - q * s * s) ** 2 / (1 - q * q)
T = lambda s: .5 * (H(s).real - abs(Phi(s)) ** 2)                              # T o Phi
gradT = lambda s: np.conj(.5 * dH(s) / dPhi(s)) - Phi(s)                         # grad T at Phi(s)
M = 6000; th = 2 * np.pi * np.arange(M) / M; s = np.exp(1j * th); z = Phi(s)
nrm = s * dPhi(s) / abs(dPhi(s)); dn_in = (gradT(s) * nrm.conj()).real           # < 0
assert abs(T(s)).max() < 1e-10 and dn_in.max() < 0
# exterior: T_1 = (R0^2 - |z|^2)/2 + h, h harmonic, h = 0 on |z| = R0, h = (|z|^2 - R0^2)/2 on the curve
K = 240; src = np.concatenate([Phi(.86 * np.exp(2j * np.pi * np.arange(K) / K)), 1.25 * R0 * np.exp(2j * np.pi * np.arange(80) / 80)])
mc = np.arange(0, M, 6); zc = np.concatenate([z[mc], R0 * np.exp(2j * np.pi * np.arange(400) / 400)])
A = np.concatenate([np.log(abs(zc[:, None] - src[None, :])), np.ones((len(zc), 1))], 1)
b = np.concatenate([.5 * (abs(z[mc]) ** 2 - R0 ** 2), np.zeros(400)]); cf = np.linalg.lstsq(A, b, rcond=1e-13)[0]
print('exterior problem: residual %.1e' % abs(A @ cf - b).max())
T1 = lambda p: .5 * (R0 ** 2 - abs(p) ** 2) + (np.log(abs(p[..., None] - src)) @ cf[:-1]) + cf[-1]
gradT1 = lambda p: np.conj((1 / (p[..., None] - src)) @ cf[:-1]) - p
dn_out = (gradT1(z) * nrm.conj()).real; assert dn_out.min() > 0
dens = (dn_out - dn_in) / (2 * np.pi) * abs(dPhi(s)) * 2 * np.pi / M; mg = dens.sum()
zo = R0 * np.exp(1j * th); do = -(gradT1(zo) * np.exp(-1j * th)).real; assert do.min() > 0
douter = do / (2 * np.pi) * R0 * 2 * np.pi / M; print('mass: curve %.5f + circle %.5f = %.5f, R0^2 = %.5f' % (mg, douter.sum(), mg + douter.sum(), R0 ** 2))
a = -dn_in / (dn_out - dn_in); print('alpha = inner slope/(inner + outer slope) between %.3f and %.3f' % (a.min(), a.max()))


def place(dn, n, f):
    c = np.concatenate([[0], np.cumsum(dn)]); c = c / c[-1] * n
    return f(np.interp(np.arange(n) + .5, c, 2 * np.pi * (np.arange(M + 1) - .5) / M))


for N in (600, 1200):
    n = round(N * mg / R0 ** 2); w = np.concatenate([place(dens, n, lambda t: Phi(np.exp(1j * t))), place(douter, N - n, lambda t: R0 * np.exp(1j * t))]); mu = R0 ** 2 / N
    V = lambda p: mu * np.log(abs(p[..., None] - w)).sum(-1) - .5 * abs(p) ** 2
    G = lambda p: mu * np.conj((1 / (p[..., None] - w)).sum(-1)) - p             # ascending field
    W2 = lambda p: -mu * ((1 / (p[..., None] - w)) ** 2).sum(-1)
    si = .8 * np.exp(1j * np.linspace(0, 6.2, 40)); pe = np.array([1.8j, -2.2j, 1 + 2.5j, 3 + 1.5j, -3.2 - 1.2j])
    c1 = V(Phi(si)) - T(si); c2 = V(pe) - T1(pe); print('N = %d (%d on the curve): V - W is constant up to %.1e' % (N, n, np.ptp(np.concatenate([c1, c2]))))

    def newton(p, it=80, cap=.02):
        for _ in range(it):
            g = np.conj(G(p)); k = W2(p); d = (np.conj(g) + np.conj(k) * g) / (1 - abs(k) ** 2)     # conj(G)=L-conj z: k d - conj d = -g
            d = d * np.minimum(1, cap / np.maximum(abs(d), 1e-300)); p = p + d
        return p
    # row saddles: start half-way between neighbouring zeros
    c = np.concatenate([[0], np.cumsum(dens)]); c = c / c[-1] * n; tt = np.interp((np.arange(n) + 1.0) % n, c, 2 * np.pi * (np.arange(M + 1) - .5) / M)
    ss = np.exp(1j * tt); al = np.interp(tt, th, a); y = np.log((1 - al) / al); delta = np.interp(tt, th, mg / n / (dens * M / (2 * np.pi))); row = newton(Phi(ss * np.exp(-y * delta / (2 * np.pi))), cap=.1 * delta * abs(dPhi(ss)))
    assert abs(G(row)).max() < 1e-9 and (abs(W2(row)) > 1).all()
    assert min(abs(row[i] - row[j]) for i in range(n) for j in range(max(0, i - 3), i)) > 1e-3
    # all critical points in the neighbourhood |zeta| < 1.15 from many starting points
    rng = np.random.default_rng(1); st = Phi(np.concatenate([np.sqrt(rng.random(2000)), .93 + .17 * rng.random(5000)]) * np.exp(2j * np.pi * rng.random(7000))); cr = newton(st)
    cr = cr[(abs(G(cr)) < 1e-9)]; sinv = lambda p: np.where(abs(p) < 1e-9, p, (-1 + np.sqrt(1 + 4 * q * p * p)) / (2 * q * p)); cr = cr[abs(sinv(cr)) < 1.15]
    uniq = []
    for p in cr:
        if all(abs(p - u) > 1e-6 for u in uniq): uniq.append(p)
    uniq = np.array(uniq); inner = np.array([u for u in uniq if abs(row - u).min() > 1e-6]); mx = inner[abs(W2(inner)) < 1]; sd = inner[abs(W2(inner)) > 1]
    print('   critical points with |zeta| < 1.15: %d row saddles found by random search (of %d), maxima %s, other saddles %s' % (len(uniq) - len(inner), n, np.round(mx, 4), np.round(sd, 4)))

    def ascend(p):
        end = np.full(p.shape, -1); left = np.zeros(p.shape, bool)
        for _ in range(6000):
            act = end < 0
            if not act.any(): break
            x = p[act]; g = G(x); h = .15 * np.minimum(1 / abs(W2(x)), .3); k2 = G(x + h / 2 * g); st = h * k2
            lim = .25 * abs(x[..., None] - w).min(-1) + 1e-3; st = np.where(abs(st) > lim, st / abs(st) * lim, st); x = x + st; p[act] = x
            left[act] |= abs(sinv(x)) > 1.15
            e = end[act]
            for i, m in enumerate(mx): e[abs(x - m) < .02] = i
            e[(abs(G(x)) < 1e-4) & (e < 0)] = 9
            e[abs(x) > 1.5 * R0] = 8; end[act] = e
        return end, left
    def branches(p):
        e = np.exp(-.5j * np.angle(W2(p))); r = .02 * abs(p[..., None] - w).min(-1); return ascend(p + r * e), ascend(p - r * e)
    (e1, l1), (e2, l2) = branches(row)
    both = ((e1 < 2) & (e1 >= 0) & (e2 < 2) & (e2 >= 0)).sum(); one = (((e1 < 2) & (e1 >= 0)) ^ ((e2 < 2) & (e2 >= 0))).sum()
    print('   row saddles: one branch to a maximum in O and the other one out of the neighbourhood: %d of %d; both branches to such maxima: %d; not decided: %d' % (one, n, both, ((e1 < 0) | (e2 < 0)).sum()))
    assert both == 0 and one == n and not (l1 & (e1 < 2)).any() and not (l2 & (e2 < 2)).any()          # nothing that has left comes back
    (e1, _), (e2, _) = branches(sd); print('   saddle at the neck: ends at the maxima %s and %s' % (e1, e2))
