# Curated by Paata Ivanisvili
# Hostile audit A: every claim of Sections 4-6 of constructor_A.md checked on random trees, with the WORST
# admissible v (greedy linear programming: v maximises v(E_lambda) or int H^p v under (4.1)).
# usage: nice -n 10 python3 check_lemmas.py [number of trees per (p, Phi)] [seed] [flat]
# 'flat': long chains with almost constant averages (many nonempty sets E_lambda: aims at Lemma 4.3 and Prop. 6.4)
import sys
import numpy as np
from tree_lib import (Tree, luxemburg, amemiya, best_v, phi_loglog, phi_log, phi_exp, phi_vanish, phi_stairs)


def random_tree(rng, depth, flat, spikes, jumps=0.1):
    """S-chains with comparable averages; the mass that leaves the chain sits in spikes of random height."""
    parent, meas, inS, val = [-1], [1.0], [True], [None]

    def add(p, m, s, v=None):
        parent.append(p); meas.append(m); inS.append(s); val.append(v)
        return len(parent) - 1

    def spike(node, m, avg, k):
        # all the mass in one 4^-k part (dyadic chain)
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
            # sometimes a non-S cube between two S-cubes
            c = add(node, m / 4, True)
            stack.append((c, m / 4, avg * mult[q], d + 1))
        rest = (4 - tot) * avg
        k = 4 - ns
        w = rng.dirichlet(np.full(k, 0.5))
        for q in range(k):
            c = add(node, m / 4, False)
            h = 0
            if rng.random() < spikes:
                h = int(rng.integers(1, 2 + max(1, 3 * (depth - d) // 2)))
            spike(c, m / 4, rest * w[q], h)
    t = Tree(parent, meas, inS)
    u = np.array([val[i] for i in t.order], float)
    return t, u


def check(t, u, Phi, p, rng, stats):
    a = (p - 1) / 2
    b = a / p
    cstar = 1 - 2 ** (-a) * (1 + a / 2)
    C3 = 3 * (4 * (p + 1)) ** p
    c0 = 1 - 2 ** (-b)
    C4 = 4 ** (p - 1) * C3 * max(2 ** p, 1 / (c0 ** p * cstar))
    n = t.n
    uQ = t.integral(u)
    uav = uQ / t.meas
    lux = luxemburg(t, u, Phi)
    A = amemiya(t, u, Phi, lux)
    tol = 1e-7
    assert np.all(A >= lux * (1 - tol)) and np.all(A <= 2 * lux * (1 + tol))
    rho = np.where(uav > 0, A / np.where(uav > 0, uav, 1), 1.0)
    assert rho.min() >= 1 - tol, rho.min()
    rho = np.maximum(rho, 1.0)
    G = 1 - rho ** (-a)
    # Lemma 4.1(a), 4.2(a)
    e = uQ * G
    for i in range(1, n):
        e[t.parent[i]] -= uQ[i] * G[i]
    e[t.is_leaf] = 0.0   # below a leaf u is constant: nothing happens
    AQ = A * t.meas
    for i in range(n):
        if t.children[i]:
            assert sum(AQ[c] for c in t.children[i]) <= AQ[i] * (1 + tol)
    assert e.min() >= -1e-9 * uQ[0]
    e = np.maximum(e, 0)
    assert e.sum() <= uQ[0] * G[0] * (1 + tol)
    cap = np.where(lux > 0, t.meas * np.where(lux > 0, lux, 1) ** (-(p - 1)), 1e200)
    SR = t.inS & (uav > 0)
    s = t.sum_up(np.where(SR, uav, 0.0))
    H = s[t.order]
    L = np.zeros(n)
    for i in range(n):
        L[i] = max(uav[i] if SR[i] else 0.0, L[t.parent[i]] if i else 0.0)
    Lx = L[t.order]
    # Lemma 6.1: Carleson constant
    carl = (uQ * rho ** (-(p - 1)))[SR].sum() / uQ[0]
    stats['Carleson'] = max(stats.get('Carleson', 0), carl)
    # Prop 6.5: testing constant with the worst v
    v = best_v(t, H ** p, cap)
    vQ = t.integral(v)
    assert np.all(vQ <= cap * (1 + 1e-9))
    test = np.dot(H ** p * v, t.mleaf) / uQ[0]
    stats['testing'] = max(stats.get('testing', 0), test)
    stats['H>>L'] = max(stats.get('H>>L', 0), np.dot(H ** p * v, t.mleaf) / max(1e-300, np.dot(Lx ** p * v, t.mleaf)))
    # potential inequality: int H^p v <= C [sum u rho^-(p-1) + sum e]
    stats['testing/(Carl+pot)'] = max(stats.get('testing/(Carl+pot)', 0), test / (carl + e.sum() / uQ[0]))
    anc = [[] for _ in range(n)]
    for i in range(n):
        anc[i] = (anc[t.parent[i]] if i else []) + [i]
    # children structure inside S_R
    lams = np.unique(np.concatenate([np.exp(rng.uniform(np.log(max(H.max() / 200, 1e-12)), np.log(H.max() / 4 + 1e-12), 6)),
                                     [H.max() * 0.2499, H.max() * 0.2]]))
    for lam in lams:
        PL = [i for i in range(n) if SR[i] and s[i] - uav[i] <= lam < s[i] and uav[i] <= lam / 2]
        for i in PL:
            assert not any(k in PL for k in anc[i][:-1])
        E = (H > 4 * lam) & (Lx <= lam / 2)
        if not E.any():
            continue
        stats['nonempty E'] = stats.get('nonempty E', 0) + 1
        vE = best_v(t, E.astype(float), cap)      # worst v for this lambda
        LHS = lam ** p * np.dot(vE * E, t.mleaf)
        vEQ = t.integral(vE)
        assert np.all(vEQ <= cap * (1 + 1e-9))
        covered = np.zeros(len(E), bool)
        treeowner = -np.ones(n, int)
        sum_blocks = np.zeros(len(E))
        for P in PL:
            covered[t.lo[P]:t.hi[P]] = True
            SP = [q for q in range(P, n) if SR[q] and P in anc[q] and s[q] <= 4 * lam]
            SPset = set(SP)
            assert P in SPset
            # principal cubes
            principal, owner = [P], {P: P}
            chC = {}
            level = [P]
            while level:
                new = []
                for Z in level:
                    cand = [q for q in SP if q != Z and Z in anc[q] and rho[q] < 0.5 * rho[Z]]
                    cs = set(cand)
                    mx = [q for q in cand if not any((k in cs) for k in anc[q][:-1] if k != Z and Z in anc[k])]
                    chC[Z] = mx
                    new += mx
                principal += new
                level = new
            assert len(set(principal)) == len(principal)
            pset = set(principal)
            stats['max principal chain'] = max(stats.get('max principal chain', 0),
                                               max(sum(k in pset for k in anc[Z]) for Z in principal))
            for Z in principal:
                chain = [k for k in anc[Z] if k in pset]
                for j, k in enumerate(reversed(chain)):
                    assert rho[k] >= 2 ** j * (1 - 1e-9)
                cz = set(chC[Z])
                SPZ = [q for q in SP if Z in anc[q] and not any(k in cz for k in anc[q])]
                assert all(rho[q] >= 0.5 * rho[Z] * (1 - 1e-12) for q in SPZ)
                T = np.zeros(len(E))
                for q in SPZ:
                    T[t.lo[q]:t.hi[q]] += uav[q]
                sum_blocks += T
                # Lemma 6.3 for this block with the worst v for the level set
                qq = max((uav[q] ** (p - 1) * vEQ[q] / t.meas[q]) for q in SPZ)
                if qq > 0:
                    for tt in np.array([0.3, 1, 2, 4]) * uav[Z]:
                        lhs = np.dot(vE * (T > tt), t.mleaf)
                        r = lhs * tt ** p / (qq * uQ[Z])
                        stats['weak 6.3 / C3'] = max(stats.get('weak 6.3 / C3', 0), r / C3)
                        assert r <= C3
                cN = [q for q in range(Z, n) if SR[q] and q != Z and Z in anc[q] and s[q] > 4 * lam
                      and not any(k in cz for k in anc[q])]
                cNs = set(cN)
                NZ = [q for q in cN if not any(k in cNs for k in anc[q][:-1])]
                stop = cz | set(NZ)
                for q in stop:
                    assert not any((k in stop) for k in anc[q][:-1])
                TZ = [q for q in range(Z, n) if Z in anc[q] and not any(k in stop for k in anc[q])]
                for q in TZ:
                    assert lam < s[q] <= 4 * lam * (1 + 1e-12)
                    assert treeowner[q] == -1
                    treeowner[q] = Z
                pot = e[TZ].sum()
                drop = sum(uQ[q] * rho[q] ** (-a) for q in chC[Z])
                assert cstar * drop <= pot + 1e-9 * uQ[0], (cstar * drop, pot)
                if pot > 0:
                    stats['drop 6.2 ratio'] = max(stats.get('drop 6.2 ratio', 0), cstar * drop / pot)
        assert covered[E].all()
        assert (sum_blocks[E] > 2.5 * lam * (1 - 1e-12)).all()
        RHS = sum(uQ[P] * rho[P] ** (-(p - 1)) for P in PL) + e[(s > lam) & (s <= 4 * lam)].sum()
        stats['good-lambda LHS/RHS'] = max(stats.get('good-lambda LHS/RHS', 0), LHS / RHS)
        assert LHS <= C4 * RHS
    return


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    flatmode = len(sys.argv) > 3 and sys.argv[3] == 'flat'
    rng = np.random.default_rng(seed)
    for p in (1.3, 2.0, 3.5):
        # t(1+log t)^beta is in (I_p) iff beta > 1/(p-1): beta = 1.05/(p-1) is just inside
        fams = {('loglog(0.1)' if p == 2 else 'log, beta=%.2f' % (1.05 / (p - 1))): phi_loglog(0.1) if p == 2 else phi_log(1.05 / (p - 1)),
                'log, beta=%.2f' % (1.05 if p == 2 else 1.0 if p > 2 else 2 / (p - 1)): phi_log(1.05 if p == 2 else 1.0 if p > 2 else 2 / (p - 1)),
                'exp (not doubling)': phi_exp, 'vanishes on [0,1/2]': phi_vanish, 'stairs': phi_stairs(p)}
        for name, Phi in fams.items():
            st = {}
            for k in range(N):
                if flatmode:
                    t, u = random_tree(rng, int(rng.integers(13, 18)), rng.choice([0.0, 0.02, 0.05]), rng.choice([0.5, 1.0]), jumps=0.0)
                else:
                    t, u = random_tree(rng, int(rng.integers(11, 15)), rng.choice([0.02, 0.1, 0.3]), rng.choice([0.3, 0.7, 1.0]))
                assert t.sparse_ok()
                check(t, u, Phi, p, rng, st)
            print('p=%.1f  %-20s' % (p, name), {k: (round(float(x), 4) if not isinstance(x, int) else x) for k, x in st.items()}, flush=True)
