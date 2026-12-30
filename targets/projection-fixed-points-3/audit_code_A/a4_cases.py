# Curated by Paata Ivanisvili
# Brute-force test of the case lists for (A4) in the proof of Proposition 3.6.
# Random lines a that meet Q and Z, random points y,z on a (multi-scale positions), random x in U.
# For every simplex that is not Q-proper the program checks that one of the listed alternatives holds with constant CC.
import numpy as np

rng = np.random.default_rng(5)
r0, CC = 0.1, 12.0


def lu(n, lo, hi):
    return 10 ** rng.uniform(np.log10(lo), np.log10(hi), n) * rng.choice([-1, 1], n)


def unit(v):
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def cap(p):          # 1,2,3 for the caps U_i(r0), 0 for O
    a = np.abs(p)
    out = np.zeros(len(p), int)
    for i in range(3):
        o = [j for j in range(3) if j != i]
        out[np.maximum(a[:, o[0]], a[:, o[1]]) <= r0 * a[:, i]] = i + 1
    return out


def xi(p, i):        # two coordinates of xi in cap i (0-based), order of the remaining indices
    o = [j for j in range(3) if j != i]
    return p[:, o] / p[:, [i]]


def sample(n, eps, case):
    if case == 'a':
        u = np.where(rng.random(n) < .5, lu(n, 1e-9, r0), rng.uniform(-r0, r0, n))
        xu, xv = lu(n, 1e-9, r0), lu(n, 1e-9, eps)
    else:
        s = r0 + np.sqrt(eps)
        u = np.exp(rng.uniform(np.log(s), -np.log(s), n)) * rng.choice([-1, 1], n)
        edge = rng.random(n) < .3
        u[edge] = np.sign(u[edge]) * np.where(rng.random(edge.sum()) < .5, s, 1 / s)
        xu, xv = lu(n, 1e-9, eps), lu(n, 1e-9, eps)
    q = unit(np.stack([np.ones(n), u, lu(n, 1e-9, eps)], 1))
    zz = unit(np.stack([lu(n, 1e-9, eps), lu(n, 1e-9, eps), np.ones(n)], 1))
    x = unit(np.stack([np.ones(n), xu, xv], 1))
    def on_line():
        t = lu(n, 1e-8, 1e8)
        return unit(q + t[:, None] * zz)
    y = on_line()
    near = rng.random(n) < .4
    z = np.where(near[:, None], unit(y + lu(n, 1e-8, 1e-1)[:, None] * q), on_line())
    return x, y, z


def run(n, eps, case):
    x, y, z = sample(n, eps, case)
    det = np.abs(np.einsum('ij,ij->i', np.cross(y, z), x))
    cy, cz = cap(y), cap(z)
    inZ = lambda p: np.maximum(np.abs(p[:, 0]), np.abs(p[:, 1])) <= eps * np.abs(p[:, 2])
    if case == 'a':
        inQ = lambda p: (np.abs(p[:, 1]) <= r0 * np.abs(p[:, 0])) & (np.abs(p[:, 2]) <= eps * np.abs(p[:, 0]))
    else:
        s = r0 + np.sqrt(eps)
        inQ = lambda p: (np.abs(p[:, 1]) >= s * np.abs(p[:, 0])) & (np.abs(p[:, 0]) >= s * np.abs(p[:, 1])) & \
                        (np.abs(p[:, 2]) <= eps * np.abs(p[:, 0]))
    proper = (inQ(y) & inZ(z)) | (inQ(z) & inZ(y))
    mu = lambda p: np.min(np.abs(p), 1)
    nx = np.linalg.norm(xi(x, 0), axis=1)
    ok = proper.copy()
    counts = {'proper': int(proper.sum())}

    def add(name, sel, good):
        nonlocal ok
        sel = sel & ~proper
        counts[name] = (int(sel.sum()), int((sel & ~good).sum()))
        ok |= sel & good

    # order the pair such that the cap index of the first one is as listed
    for P, Q_, a, b in ((y, z, cy, cz), (z, y, cz, cy)):
        nP1 = np.linalg.norm(xi(P, 0), axis=1)
        if case == 'a':
            nQ1 = np.linalg.norm(xi(Q_, 0), axis=1)
            tri = np.sort(np.stack([nx, nP1, nQ1], 1), 1)
            add('1 U1U1', (a == 1) & (b == 1), det <= CC * tri[:, 1] * tri[:, 2])
            add('2 U1O', (a == 1) & (b == 0), det <= CC * (nx + nP1))
            z3 = np.linalg.norm(xi(Q_, 2), axis=1)
            add('5 U1,U3-Z', (a == 1) & (b == 3) & ~inZ(Q_), det <= CC * (nx + nP1))
            e = xi(P, 0)
            alt = (np.abs(e[:, 0]) >= eps**2) & (mu(P) >= eps**2 / 2)
            alt |= (np.abs(e[:, 0]) < eps**2) & (det <= CC * (np.abs(xi(x, 0)[:, 0]) + np.abs(e[:, 0]) + z3))
            add('6 U1-Q,U3', (a == 1) & (b == 3) & inZ(Q_) & ~inQ(P), alt & (np.abs(e[:, 1]) > eps))
            sh = np.abs(Q_[:, 1]) / np.abs(Q_[:, 0])
            nP3 = np.linalg.norm(xi(P, 2), axis=1)
            alt = (np.abs(Q_[:, 1]) <= mu(Q_) * (1 + 1e-12)) & (det <= mu(Q_) + CC * (nx + nP3))
            alt |= (sh > r0) & (sh <= r0 + CC * eps) & (np.abs(Q_[:, 2]) <= np.abs(Q_[:, 1]))
            add('7 U3O', (a == 3) & (b == 0), alt)
        else:
            add('3 U3-Z,O', (a == 3) & (b == 0) & ~inZ(P), np.ones(n, bool))
            sh = np.abs(Q_[:, 1]) / np.abs(Q_[:, 0])
            se = np.sqrt(eps)
            alt = mu(Q_) >= eps * r0 / 4
            alt |= ((sh > r0) & (sh < r0 + se)) | ((1 / sh > r0) & (1 / sh < r0 + se))
            add('4 U3,O-Q', (a == 3) & (b == 0) & inZ(P) & ~inQ(Q_), alt)
    D = xi(z, 2) - xi(y, 2)
    mD = np.min(np.abs(D), 1)
    nD = np.linalg.norm(D, axis=1)
    slack = 1e-14
    if case == 'a':
        add('4 U3U3', (cy == 3) & (cz == 3), det <= CC * (mD + nx * nD) + slack)
    else:
        add('1 U3U3', (cy == 3) & (cz == 3), det <= CC / r0 * mD + slack)
    add('OO', (cy == 0) & (cz == 0), np.ones(n, bool))
    bad = ~ok
    print(case, 'eps', eps, counts, 'UNCOVERED', int(bad.sum()))
    if bad.any():
        for i in np.where(bad)[0][:3]:
            print('   ', cy[i], cz[i], x[i], y[i], z[i], det[i])


for case in 'ab':
    for eps in (1e-3, 1e-5):
        run(400000, eps, case)
