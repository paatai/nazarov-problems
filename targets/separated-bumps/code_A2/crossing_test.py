# Curated by Paata Ivanisvili
# Evidence only.  Synthetic test of Proposition 1 of constructor_A2.md in which crossing cubes do occur.
# The label sets W(i,r) are prescribed (random or deterministic), kappa_Q := 2^r(Q) with r(Q) = least r for which at least 7/8 of the
# mass of Q has labels in W(i(Q),r); so (A) holds by construction.  Trees: chains of S-cubes with side branches; the
# mass is carried by finitely many labels; v is the worst admissible weight (greedy linear programme).
# Checked: Lemma 3 (Carleson constant of the crossing cubes <= 2 + 2 log(N+1)), its core inequality (8)-(9), and the final ratio T/P.
import sys
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
p = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
q = 2.0 ** (-(p - 1))


def label_table(nl, imax, R, kind):
    """rr[lab, i] = least r with lab in W(i, r).  Expected number of i with rr = r is about 2^((p-1) r)/(R+1)."""
    w = (1 / q) ** np.arange(R + 1)
    n = np.maximum(1, np.floor(w / (R + 1))).astype(int)
    rr = np.full((nl, imax), R + 6)
    for a in range(nl):
        pos = rng.permutation(imax) if kind == 'random' else np.arange(imax)
        k = 0
        for r in range(R + 1):
            m = min(n[r], imax - k)
            rr[a, pos[k:k + m]] = r
            k += m
    return rr


def build(rr, depth, eps):
    """nodes: (parent, measure, label masses). S-cubes only; children of a node cover at most half of it."""
    nl, imax = rr.shape
    par, meas, mass = [-1], [1.0], [rng.dirichlet(np.full(nl, 0.6))]
    st = [(0, 0)]
    while st:
        x, d = st.pop()
        if d == depth or len(par) > 4000:
            continue
        m, f = meas[x], mass[x]
        left = f.copy()
        # side branch: a small cube that takes few labels (crossing) ; main branch: the rest of the mass in half of the cube
        for _ in range(rng.integers(0, 3)):
            a = rng.integers(nl)
            t = np.zeros(nl)
            t[a] = left[a] * rng.uniform(0.2, 1.0)
            if rng.random() < 0.3:
                t += (left - t) * rng.uniform(0, 0.05)
            tot = t.sum()
            if tot < 1e-13 * f.sum():
                continue
            k = max(2, int(np.round(np.log2(max(1.0, f.sum() / tot)))) + rng.integers(0, 3))
            par.append(x); meas.append(m * 2.0 ** (-k)); mass.append(t); left = left - t
            st.append((len(par) - 1, d + 1))
        if left.sum() > 1e-13 * f.sum():
            keep = left * rng.uniform(1 - eps, 1)
            k = 2 if rng.random() < 0.8 else rng.integers(2, 5)
            par.append(x); meas.append(m * 2.0 ** (-k)); mass.append(keep)
            st.append((len(par) - 1, d + 1))
    return np.array(par), np.array(meas), np.array(mass)


def run(nl, imax, R, kind, depth, eps, stat):
    rr = label_table(nl, imax, R, kind)
    par, meas, M = build(rr, depth, eps)
    n = len(par)
    uQ = M.sum(1)
    uav = uQ / meas
    I = np.floor(np.log2(uav)).astype(int)
    I0 = I.min()
    J = np.clip(I - I0, 0, imax - 1)
    if (I - I0).max() >= imax:
        return
    # exact P for the finite table
    P = max(1.0, max(sum(q ** r for r in rr[a] if r <= R + 6) for a in range(nl)) / (1 - q))
    cnt = lambda i, r: int((rr[:, i] <= r).sum())
    F = M / uQ[:, None]
    r = np.zeros(n, int)
    for x in range(n):
        o = np.sort(np.unique(rr[:, J[x]]))
        for t in o:
            if F[x][rr[:, J[x]] <= t].sum() >= 7 / 8:
                r[x] = t; break
    kap = 2.0 ** r
    cap = meas / (kap * uav) ** (p - 1)
    # greedy v (v-mass z_x placed in Q_x outside the S-subcubes); H = sum of averages over ancestors
    H = uav.copy()
    for x in range(1, n):
        H[x] += H[par[x]]
    rem = cap.copy(); z = np.zeros(n)
    for x in np.argsort(-H, kind='stable'):
        path = []; k = x
        while k >= 0:
            path.append(k); k = par[k]
        t = min(rem[k] for k in path)
        z[x] = t
        for k in path:
            rem[k] -= t
    vQ = z.copy()
    for x in range(n - 1, 0, -1):
        vQ[par[x]] += vQ[x]
    ok = vQ > 0
    T = np.dot(H ** p, z) / uQ[0]
    a = np.maximum(uav * (np.maximum(vQ, 1e-300) / meas) ** (1 / (p - 1)), 1e-200)
    l = np.maximum(0, np.floor(-np.log2(a) + 1e-9)).astype(int)
    r2 = np.minimum(r, l)
    pi = np.zeros(n, int)
    for x in range(1, n):
        pi[x] = x if uav[x] > 2 * uav[pi[par[x]]] else pi[par[x]]
    j = I[pi] - I
    rs = {}
    for f in np.unique(pi):
        for jj in np.unique(j[pi == f]):
            i = np.clip(J[f] - jj, 0, imax - 1)
            c = [t for t in range(R + 7) if F[f][rr[:, i] <= t].sum() >= 1 / 32]
            rs[f, jj] = c[0] if c else 10 ** 6
    cr = np.array([ok[x] and l[x] < rs[pi[x], j[x]] for x in range(n)])
    stat['cross'] += int(cr.sum()); stat['nodes'] += n
    for (jj, ll) in set(zip(j[cr], l[cr])):
        C = set(np.where(cr & (j == jj) & (l == ll))[0])
        G = []
        for x in C:
            k = par[x]
            while k >= 0 and not (k in C and pi[k] == pi[x]):
                k = par[k]
            if k < 0:
                G.append(x)
        g = set(G); car = dict.fromkeys(G, 0.0)
        for x in G:
            k = x
            while k >= 0:
                if k in g:
                    car[k] += uQ[x]
                k = par[k]
        for x in G:
            N = cnt(J[x], r2[x])
            c = car[x] / uQ[x]
            stat['car'] = max(stat['car'], c)
            stat['L3'] = max(stat['L3'], c / (2 + 2 * np.log(max(N, 1) + 1)))
    stat['T/P'] = max(stat['T/P'], T / P); stat['T'] = max(stat['T'], T); stat['P'] = max(stat['P'], P)


for kind in ('random', 'ordered'):
    for nl, imax, R, depth in ((4, 60, 6, 20), (12, 120, 8, 25)):
        st = dict.fromkeys(('cross', 'nodes', 'car', 'L3', 'T/P', 'T', 'P'), 0.0)
        for _ in range(12):
            run(nl, imax, R, kind, depth, rng.choice([0.0, 0.02, 0.2]), st)
        assert st['L3'] <= 1
        print(f"p={p} {kind:8s} labels {nl:3d} R {R:2d}: crossing {int(st['cross'])} of {int(st['nodes'])} cubes, Carleson {st['car']:.2f}, "
              f"Lemma 3 ratio {st['L3']:.3f} <= 1, T {st['T']:.2f}, P {st['P']:.1f}, T/P {st['T/P']:.3f}", flush=True)
