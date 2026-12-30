# Curated by Paata Ivanisvili
# Proposition 6 (second text): every inequality of the proof is evaluated on explicit families of orthonormal functions.
import itertools, random
import numpy as np
from collections import defaultdict

random.seed(5); rng = np.random.default_rng(5)


def is_B3(S):
    seen = set()
    for t in itertools.combinations_with_replacement(sorted(S), 3):
        s = sum(t)
        if s in seen:
            return False
        seen.add(s)
    return True


def Rmax(S):
    c = defaultdict(int)
    for a in S:
        for b in S:
            if a != b:
                c[a - b] += 1
    return max(c.values()) if c else 1


def randB3(n, M):
    S = []
    while len(S) < n:
        x = random.randrange(-M, M)
        if x not in S and is_B3(S + [x]):
            S.append(x)
    return S


def orthonormal(G):
    Q, _ = np.linalg.qr(G.T.conj())
    return Q.T.conj()                          # rows orthonormal


def test(A, B, G, taus, stat):
    A, B = list(A), list(B); L = A + B; idx = {x: i for i, x in enumerate(L)}
    N = G.shape[0]; R = max(1, Rmax(B)); As, Bs = set(A), set(B)
    rho = G.T @ G.conj() / N                   # rho(l,l') = 1/N sum_l gamma^(l) conj gamma^(l')
    d = np.real(np.diag(rho))
    nA = len(A)
    w = defaultdict(complex); s = defaultdict(float)
    for a in A:
        for b in B:
            w[a - b] += rho[idx[a], idx[b]]; s[a - b] += d[idx[a]]
    Bp = [b for b in B if d[idx[b]] > 1e-14]
    gam = {(a, b): rho[idx[a], idx[b]] / np.sqrt(d[idx[b]]) for a in A for b in Bp}
    for tau in taus:
        S = {k for k, v in s.items() if v >= tau}
        I = int(np.ceil(2 / tau))
        if N >= R * I * I:
            assert len(S) < I; stat["a"] += 1
        eps = sum(abs(v) ** 2 for k, v in w.items() if k not in S)
        bound = (R * (tau + 2 * N ** -0.5)) ** (1 / 3) + 1 / N
        stat["ratio_b"] = max(stat["ratio_b"], eps / bound)
        if eps <= 1 / N:
            continue
        n = len(Bp); h = np.zeros((n, n), complex); K = {}
        for i, b in enumerate(Bp):
            for j, c in enumerate(Bp):
                for a in A:
                    k = a - b
                    if k not in S and c + k in As:
                        h[i, j] += gam[(a, b)] * np.conj(gam[(c + k, c)]); K[(i, j)] = k
        beta = np.sqrt([d[idx[b]] for b in Bp])
        assert abs(beta @ h @ beta - eps) < 1e-10
        assert np.linalg.eigvalsh(h)[0] > -1e-10 and np.max(np.real(np.diag(h))) <= 1 / N + 1e-10
        h0 = h - np.diag(np.diag(h)); ev = np.linalg.eigvalsh(h0)
        assert ev[0] >= -1 / N - 1e-10 and ev[-1] >= eps - 1 / N - 1e-10
        assert np.sum(np.abs(h0) ** 2) <= R + 1e-10
        tr = np.sum(ev ** 3); assert tr >= (eps - 1 / N) ** 3 - R / N - 1e-10
        c1 = c2 = 0.0
        nz = [(i, j) for (i, j) in K if i != j and abs(h0[i, j]) > 1e-15]
        nb = defaultdict(list)
        for i, j in nz:
            nb[i].append(j)
        for i, j in nz:
            for l in nb[j]:
                if l != i and (l, i) in K and abs(h0[l, i]) > 1e-15:
                    v = abs(h0[i, j] * h0[j, l] * h0[l, i])
                    b1, b2, b3 = Bp[i], Bp[j], Bp[l]; k12, k23, k31 = K[(i, j)], K[(j, l)], K[(l, i)]
                    a12, a21, a23, a32, a31, a13 = b1 + k12, b2 + k12, b2 + k23, b3 + k23, b3 + k31, b1 + k31
                    if a12 == a13 and a23 == a21 and a31 == a32:
                        assert k12 == k23 == k31; c1 += v
                    elif a12 == a32 and a23 == a13 and a31 == a21:
                        assert b1 + a31 == b2 + a12 == b3 + a23 and len({a12, a23, a31}) == 3; c2 += v
                    else:
                        raise AssertionError("third type of 3-cycle")
        stat["case1"] = max(stat["case1"], c1 / (R * tau)); stat["case2"] = max(stat["case2"], c2 / (R * N ** -0.5))
        stat["n1"] += c1 > 0; stat["n2"] += c2 > 0
        assert tr <= c1 + c2 + 1e-10


stat = dict(a=0, ratio_b=0, case1=0, case2=0, n1=0, n2=0); runs = 0
for trial in range(400):
    A = randB3(random.randint(4, 13), 4000)
    kind = trial % 5; B = set()
    if kind in (0, 4):
        r = random.randint(1, 60); B |= {a + r for a in A}
    if kind in (1, 4):
        q = random.randint(-60, 60); B |= {q - a for a in A}
    if kind == 2:
        for a in A:
            B.add(a + random.choice([7, -13, 29]))
    if kind == 3:
        B |= set(random.sample(range(-4000, 4000), 10))
    B = sorted(B - set(A))
    n = len(A) + len(B); L = A + B
    N = random.randint(1, max(1, n // 2))
    if kind in (0, 2) and random.random() < 0.7:           # gamma = (e_a - e_b)/sqrt2 for matched pairs, then mixed by a unitary
        rows = []; used = set()
        for i, a in enumerate(A):
            for b in B:
                if b not in used and abs(a - b) <= 60 and len(rows) < N:
                    v = np.zeros(n, complex); v[i] = 1; v[L.index(b)] = -np.exp(2j * np.pi * rng.random() * (random.random() < 0.3)); rows.append(v / np.sqrt(2)); used.add(b); break
        G = np.array(rows) if rows else orthonormal(rng.normal(size=(N, n)) + 0j)
    else:
        G = orthonormal(rng.normal(size=(N, n)) + 1j * rng.normal(size=(N, n)))
    test(A, B, G, [0.9, 0.5, 0.2, 0.1, 0.03, 0.01, 1 / np.sqrt(G.shape[0]), 0.3 / np.sqrt(G.shape[0])], stat); runs += 1
print("families:", runs, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in stat.items()})
print("all assertions of the proof hold; ratios (left side)/(bound) must be <= 1")
