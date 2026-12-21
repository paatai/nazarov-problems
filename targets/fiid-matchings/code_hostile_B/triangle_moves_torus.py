"""Hostile audit B: independent implementation of Lemmas 6.3 and 6.1 of constructor_B.md on finite tori (evidence only).

Torus: sites (x, y) in (Z/n)^2 = Z[zeta]/n Z[zeta] (tau = 1), directions u_j = (1+zeta)^j, j in Z/6.  The input {1,3}-factors
E_0 are NOT taken from the kagome lattice: they are produced by a random walk of triangle toggles started from a dimer
covering, kept inside the set of {1,3}-factors (Remark (2) of Section 6 says Lemma 6.3 does not care where E_0 comes from).
Labels: i.i.d. corner labels (lambda = max over the 3 corners of a site), or adversarial deterministic site labels.

Runs the rounds of Lemma 6.3(c) and records, against the bounds used in Lemma 6.3(d):
  - every site is the centre of at most one move;
  - every site lies in B_r for at most 19 rounds r;
  - every Lambda-edge changes at most 7 times;
  - degrees stay in {1,3} and never increase; at the end every degree-3 site is Y-shaped.
Then converts the result into a perfect matching of Cay(Gamma_n, {a^+-1, t^+-1}) (Lemma 6.1), Gamma_n = (Z[zeta]/n) x| C_3,
checks every matched pair by the group law, and checks equivariance under random rotations (nu, l), l != 0.
"""

import random

U = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
CLASS = [0, 2, 1, 0, 2, 1]


def build(n):
    def add(p, q):
        return ((p[0] + q[0]) % n, (p[1] + q[1]) % n)

    sites = [(x, y) for x in range(n) for y in range(n)]
    nb = {s: [add(s, d) for d in U] for s in sites}
    for s in sites:
        assert len(set(nb[s])) == 6
    dist = {}
    for s in sites:
        d = {s: 0}
        fr = [s]
        while fr:
            new = []
            for v in fr:
                for w in nb[v]:
                    if w not in d:
                        d[w] = d[v] + 1
                        new.append(w)
            fr = new
        dist[s] = d
    for s in sites:
        assert sum(1 for v in sites if dist[s][v] <= 2) == 19
        assert sum(1 for v in sites if dist[s][v] <= 1) == 7
    return add, sites, nb, dist


def ekey(s, w):
    return frozenset((s, w))


def degree(E, nb, s):
    return sum(1 for w in nb[s] if ekey(s, w) in E)


def shape(E, nb, s):
    return [j for j in range(6) if ekey(s, nb[s][j]) in E]


def is_Y(sh):
    return sh in ([0, 2, 4], [1, 3, 5])


def random_13_factor(n, nb, sites, rng, steps, bias):
    E = set()
    for y in range(n):
        for x in range(0, n, 2):
            E.add(ekey((x, y), ((x + 1) % n, y)))
    deg = {s: 1 for s in sites}
    tris = [(s, j) for s in sites for j in range(6)]
    for _ in range(steps):
        s, j = rng.choice(tris)
        v, w = nb[s][j], nb[s][(j + 1) % 6]
        tri = [ekey(s, v), ekey(s, w), ekey(v, w)]
        newdeg = {}
        for x in (s, v, w):
            newdeg[x] = deg[x] + sum((-1 if e in E else 1) for e in tri if x in e)
        if any(d not in (1, 3) for d in newdeg.values()):
            continue
        gain = sum(newdeg[x] - deg[x] for x in newdeg)
        if gain < 0 and rng.random() < bias:
            continue
        for e in tri:
            E ^= {e}
        deg.update(newdeg)
    for s in sites:
        assert degree(E, nb, s) in (1, 3)
    return E


def run_moves(E0, lam, sites, nb, dist):
    E = set(E0)
    in_B = {s: 0 for s in sites}
    centre = {s: 0 for s in sites}
    changes = {}
    rounds = 0
    while True:
        B = [s for s in sites if degree(E, nb, s) == 3 and not is_Y(shape(E, nb, s))]
        if not B:
            break
        rounds += 1
        for s in B:
            in_B[s] += 1
        I = []
        for s in sorted(B, key=lambda s: -lam[s]):
            if all(dist[s][m] >= 3 for m in I):
                I.append(s)
        for s in B:  # maximality: every bad site has a centre within distance 2
            assert any(dist[s][m] <= 2 for m in I)
        before = {s: degree(E, nb, s) for s in sites}
        toggles = []
        for m in I:
            sh = shape(E, nb, m)
            adm = [j for j in sh if (j + 1) % 6 in sh]
            assert 1 <= len(adm) <= 2
            j = max(adm, key=lambda j: (max(lam[nb[m][j]], lam[nb[m][(j + 1) % 6]]),
                                        min(lam[nb[m][j]], lam[nb[m][(j + 1) % 6]])))
            v, w = nb[m][j], nb[m][(j + 1) % 6]
            toggles.append((m, [ekey(m, v), ekey(m, w), ekey(v, w)]))
        touched = [e for _, tri in toggles for e in tri]
        assert len(touched) == len(set(touched))  # vertex-disjoint triangles
        for m, tri in toggles:
            centre[m] += 1
            for e in tri:
                E ^= {e}
                changes[e] = changes.get(e, 0) + 1
        for s in sites:
            d = degree(E, nb, s)
            assert d in (1, 3) and d <= before[s]
        for m, _ in toggles:
            assert degree(E, nb, m) == 1
    for s in sites:
        assert degree(E, nb, s) == 1 or is_Y(shape(E, nb, s))
    stats = dict(rounds=rounds, maxB=max(in_B.values()), maxcentre=max(centre.values()),
                 maxchange=max(changes.values()) if changes else 0, moves=sum(centre.values()))
    assert stats["maxcentre"] <= 1 and stats["maxB"] <= 19 and stats["maxchange"] <= 7
    return E, stats


def zeta_times(p, n):
    x, y = p
    return ((-y) % n, (x - y) % n)


def act_site(gam, s, n):
    (nu, l) = gam
    p = s
    for _ in range(l):
        p = zeta_times(p, n)
    return ((p[0] + nu[0]) % n, (p[1] + nu[1]) % n)


def convert(E, sites, nb, n):
    """Lemma 6.1: perfect matching of the corner graph; corner (s, k); t-edge of class k joins (s,k), (s+zeta^k,k)."""
    M = set()
    used = set()
    for e in E:
        s, w = tuple(e)
        j = nb[s].index(w)
        k = CLASS[j]
        for c in ((s, k), (w, k)):
            assert c not in used
            used.add(c)
        M.add(frozenset({(s, k), (w, k)}))
    for s in sites:
        free = [(s, k) for k in range(3) if (s, k) not in used]
        assert len(free) in (0, 2)
        if free:
            M.add(frozenset(free))
            used.update(free)
    assert len(used) == 3 * len(sites)
    # group law check: (mu,k)^{-1}(nu,l) must be a^{+-1} = (0, +-1) or t^{+-1} = (+-1, 0)
    def ginv(g):
        mu, k = g
        p = mu
        for _ in range((-k) % 3):
            p = zeta_times(p, n)
        return (((-p[0]) % n, (-p[1]) % n), (-k) % 3)

    def gmul(g, h):
        (mu, k), (nu, l) = g, h
        p = nu
        for _ in range(k):
            p = zeta_times(p, n)
        return (((mu[0] + p[0]) % n, (mu[1] + p[1]) % n), (k + l) % 3)

    allowed = {((0, 0), 1), ((0, 0), 2), ((1, 0), 0), ((n - 1, 0), 0)}
    for pair in M:
        g, h = tuple(pair)
        assert gmul(ginv(g), h) in allowed
    return M


def main():
    rng = random.Random(20261220)
    worst = dict(maxB=0, maxchange=0, rounds=0)
    for n in (8, 10, 12, 16, 20):
        add, sites, nb, dist = build(n)
        for trial in range(6):
            bias = [0.0, 0.7, 0.95][trial % 3]
            E0 = random_13_factor(n, nb, sites, rng, steps=40 * n * n, bias=bias)
            for mode in ("iid", "adversarial-lex", "adversarial-radial"):
                if mode == "iid":
                    corner = {(s, k): rng.random() for s in sites for k in range(3)}
                    lam = {s: max(corner[(s, k)] for k in range(3)) for s in sites}
                elif mode == "adversarial-lex":
                    lam = {s: s[0] * n + s[1] + 0.5 * rng.random() for s in sites}
                else:
                    c = (n // 2, n // 2)
                    lam = {s: -dist[c][s] + 0.01 * rng.random() for s in sites}
                E, st = run_moves(E0, lam, sites, nb, dist)
                convert(E, sites, nb, n)
                for key in worst:
                    worst[key] = max(worst[key], st[key])
            # equivariance under a random rotation (nu, l), l != 0, with transported labels and input
            corner = {(s, k): rng.random() for s in sites for k in range(3)}
            lam = {s: max(corner[(s, k)] for k in range(3)) for s in sites}
            E, _ = run_moves(E0, lam, sites, nb, dist)
            gam = ((rng.randrange(n), rng.randrange(n)), rng.choice([1, 2]))
            E0g = {frozenset(act_site(gam, s, n) for s in e) for e in E0}
            lamg = {act_site(gam, s, n): lam[s] for s in sites}
            Eg, _ = run_moves(E0g, lamg, sites, nb, dist)
            assert Eg == {frozenset(act_site(gam, s, n) for s in e) for e in E}
        print(f"n={n}: {len(sites)} sites, 6 inputs x 3 label modes + rotation-equivariance: all bounds hold; "
              f"worst so far: {worst}")
    print("ALL TORUS CHECKS PASSED (bounds: centre <= 1, rounds in B <= 19, edge changes <= 7)")


if __name__ == "__main__":
    main()
