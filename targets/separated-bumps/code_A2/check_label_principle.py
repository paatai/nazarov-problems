# Curated by Paata Ivanisvili
# Numerical check of constructor_A2.md (Proposition 1 and Theorem 4), evidence only.
# Random 1/2-sparse trees, random u with many different heights, the WORST admissible v (greedy linear programme),
# arbitrary nondecreasing Phi (staircases: Phi(t)/t is very far from monotone).
# usage: nice -n 10 python3 check_label_principle.py [trees] [seed]
import sys
import numpy as np
from tree_lib import Tree, luxemburg, best_v, phi_loglog, phi_exp, phi_stairs


def random_tree(rng, depth, flat, spikes, jumps=0.1, maxh=12):
    parent, meas, inS, val = [-1], [1.0], [True], [None]

    def add(p, m, s, v=None):
        parent.append(p); meas.append(m); inS.append(s); val.append(v)
        return len(parent) - 1

    def spike(node, m, avg, k):
        while k > 0 and avg > 0:
            for _ in range(3):
                add(node, m / 4, False, 0.0)
            node = add(node, m / 4, False)
            m, avg, k = m / 4, 4 * avg, k - 1
        val[node] = avg

    stack = [(0, 1.0, 1.0, 0)]
    while stack:
        node, m, avg, d = stack.pop()
        if d == depth:
            spike(node, m, avg, int(rng.integers(0, 3)))
            continue
        ns = 1 if (rng.random() < 0.6 or d > 7) else 2
        mult = np.exp(rng.normal(0, flat, ns))
        if rng.random() < jumps:
            mult[0] = rng.uniform(1.5, 3.5)
        tot = mult.sum()
        if tot > 3.9:
            mult *= 3.9 / tot
            tot = 3.9
        for q in range(ns):
            c = add(node, m / 4, True)
            stack.append((c, m / 4, avg * mult[q], d + 1))
        rest = (4 - tot) * avg
        k = 4 - ns
        w = rng.dirichlet(np.full(k, 0.5))
        for q in range(k):
            c = add(node, m / 4, False)
            h = int(rng.integers(1, maxh)) if rng.random() < spikes else 0
            spike(c, m / 4, rest * w[q], h)
    t = Tree(parent, meas, inS)
    return t, np.array([val[i] for i in t.order], float)


def staircase(ratios, b):
    """Phi = T_{j+1} b_j on (T_j, T_{j+1}], T_0 = 1, T_{j+1} = T_j ratios[j]; Phi(t) = t on [0,1]; left-continuous, nondecreasing if
    b_j T_{j+1} is; Phi(t) >= t for t >= 1."""
    T = np.concatenate([[1.0], np.cumprod(ratios)])
    c = np.maximum.accumulate(np.asarray(b, float) * T[1:])

    def f(t):
        t = np.asarray(t, float)
        k = np.searchsorted(T, t, side='left') - 1          # T_k < t <= T_{k+1}
        big = k >= len(c)
        val = c[np.clip(k, 0, len(c) - 1)]
        with np.errstate(over='ignore'):
            return np.where(t <= 1, t, np.where(big, t ** 3 * 1e3, val))
    return f


def label_sets(Phi, p, rmax):
    """N_r = {n >= -r-5 : g(2^n) >= 2^(-r-7)}, g(s) = s/Phi(s)."""
    n = np.arange(-rmax - 6, 400)
    s = 2.0 ** n
    with np.errstate(divide='ignore', over='ignore', invalid='ignore'):
        F = Phi(s)
        g = np.where(F > 0, s / F, np.inf)
    out = []
    for r in range(rmax + 1):
        out.append(set(n[(n >= -r - 5) & (g >= 2.0 ** (-r - 7))].tolist()))
    return out


def check(t, u, Phi, p, st):
    n = t.n
    uQ = t.integral(u)
    lux = luxemburg(t, u, Phi)
    act = np.where(t.inS & (uQ > 0))[0]
    uav = uQ / t.meas
    kap = np.full(n, np.nan)
    kap[act] = 2 * lux[act] / uav[act]
    assert kap[act].min() >= 1 - 1e-9
    kap[act] = np.maximum(kap[act], 1)
    # worst v: u_Q^(p-1) v_Q <= kappa_Q^-(p-1) for the cubes of S
    cap = np.full(n, np.inf)
    cap[act] = t.meas[act] / (kap[act] * uav[act]) ** (p - 1)
    cap[0] = min(cap[0], cap[act].max())
    a = np.zeros(n); a[act] = uav[act]
    H = t.sum_up(a)[t.order]
    v = best_v(t, H ** p, cap)
    vQ = t.integral(v)
    S = [i for i in act if vQ[i] > 0]
    top = set(S)
    r = {i: int(np.floor(np.log2(kap[i]) + 1e-12)) for i in S}
    I = {i: int(np.floor(np.log2(uav[i]) + 1e-12)) for i in S}
    aQ = {i: uav[i] * (vQ[i] / t.meas[i]) ** (1 / (p - 1)) for i in S}
    for i in S:
        assert aQ[i] <= 1 / kap[i] * (1 + 1e-7)
    L = {i: int(np.ceil(-np.log2(aQ[i]) - 1e-9)) for i in S}
    L = {i: (L[i] if 2.0 ** (-L[i] - 1) < aQ[i] else L[i] - 1) for i in S}
    for i in S:
        k = max(0, int(np.floor(-np.log2(aQ[i]) + 1e-9)))
        L[i] = k
        r[i] = min(r[i], k)          # rounding at the endpoints
    rmax = max(r.values())
    Lmax = max(L.values())
    NN = label_sets(Phi, p, max(rmax, Lmax) + 1)
    q = 2.0 ** (-(p - 1))
    P = max(1.0, sum(q ** k * len(NN[k]) for k in range(len(NN))), max(q ** k * len(NN[k]) for k in range(len(NN))))
    h = np.where(u > 0, np.floor(np.log2(np.where(u > 0, u, 1)) + 1e-12), -10 ** 6).astype(int)
    m = u * t.mleaf

    def mass(i, W_i, W_r):                # mass of node i at labels in W(W_i, W_r)
        lo, hi = t.lo[i], t.hi[i]
        nn = h[lo:hi] - W_i - W_r - 1
        ok = np.array([x in NN[W_r] for x in nn.tolist()], bool)
        return m[lo:hi][ok].sum(), ok
    # (A)
    for i in S:
        st['A'] = max(st['A'], 1 - mass(i, I[i], r[i])[0] / uQ[i])
    # principal cubes
    pi, F = {}, []
    for i in S:                           # parents come first
        k = t.parent[i]
        while k >= 0 and k not in top:
            k = t.parent[k]
        if k < 0 or uav[i] > 2 * uav[pi[k]]:
            pi[i] = i; F.append(i)
        else:
            pi[i] = pi[k]
    for i in S:
        assert I[pi[i]] - I[i] >= -1
    J = {i: I[pi[i]] - I[i] for i in S}
    d = 1 / 32
    rs = {}
    for f in F:
        for j in set(J[i] for i in S if pi[i] == f) | {0}:
            rs[f, j] = next((k for k in range(len(NN)) if mass(f, I[f] - j, k)[0] >= d * uQ[f]), 10 ** 6)
        assert rs[f, 0] <= r[f]
    for j in set(J.values()):
        s = sum(q ** rs[f, j] * uQ[f] for f in F if (f, j) in rs and rs[f, j] < 10 ** 6)
        st['6'] = max(st['6'], s / (32 * P * uQ[0]))
    # crossing classes: Lemma 3
    cls = {}
    for i in S:
        if L[i] < rs[pi[i], J[i]]:
            cls.setdefault((J[i], L[i]), []).append(i)
    st['cross'] += sum(len(c) for c in cls.values())
    for (j, l), C in cls.items():
        CF = {}
        for i in C:
            CF.setdefault(pi[i], []).append(i)
        G = []
        for f, c in CF.items():
            s = set(c)
            for i in c:
                k = t.parent[i]
                while k >= 0 and k not in s:
                    k = t.parent[k]
                if k < 0:
                    G.append(i)
        g = set(G)
        car = {i: 0.0 for i in G}
        for i in G:
            k = i
            while k >= 0:
                if k in g:
                    car[k] += uQ[i]
                k = t.parent[k]
        for i in G:
            N = len(NN[r[i]])
            st['L3'] = max(st['L3'], car[i] / uQ[i] / (2 + 2 * np.log(2 * N)))
            st['car'] = max(st['car'], car[i] / uQ[i])
    # final inequality
    val = np.dot(H ** p * v, t.mleaf)
    st['T'] = max(st['T'], val / (P * uQ[0]))
    st['Tabs'] = max(st['Tabs'], val / uQ[0])
    st['P'] = max(st['P'], P)
    st['kap'] = max(st['kap'], max(kap[i] for i in S))


if __name__ == '__main__':
    ntr = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    for p in ((float(sys.argv[3]),) if len(sys.argv) > 3 else (1.5, 2.0, 3.0)):
        e = 1 / (p - 1)
        funcs = {
            'loglog': phi_loglog(1.0) if p == 2 else None,
            'exp': phi_exp,
            'stairs convex': phi_stairs(p),
            'steps 2^10': staircase([2.0 ** 10] * 12, [(j + 1) ** (2 * e) for j in range(12)]),
            'steps 2^4': staircase([2.0 ** 4] * 40, [(j + 1) ** (1.5 * e) for j in range(40)]),
            'steps growing': staircase([2.0 ** (2 + j) for j in range(20)], [(j + 1) ** (2 * e) for j in range(20)]),
            'one deep step': staircase([2.0 ** 30, 2.0 ** 60], [1.0, 2.0 ** 10]),
        }
        for name, Phi in funcs.items():
            if Phi is None:
                continue
            rng = np.random.default_rng(seed)
            st = dict.fromkeys(('A', '6', 'L3', 'car', 'cross', 'T', 'Tabs', 'P', 'kap'), 0.0)
            for _ in range(ntr):
                t, u = random_tree(rng, int(rng.integers(6, 14)), rng.choice([0.02, 0.2, 0.6]), rng.choice([0.2, 0.6, 0.95]))
                assert t.sparse_ok()
                check(t, u, Phi, p, st)
            assert st['A'] <= 1 / 8 + 1e-9 and st['6'] <= 1 and st['L3'] <= 1
            print(f"p={p} {name:15s} (A) {st['A']:.3f}<=0.125  (6) {st['6']:.3f}<=1  Lemma3 {st['L3']:.3f}<=1  Carleson {st['car']:.2f} "
                  f"crossing cubes {int(st['cross'])}  P {st['P']:.1f}  max kappa {st['kap']:.0f}  T/P {st['T']:.4f}  T {st['Tabs']:.2f}", flush=True)
