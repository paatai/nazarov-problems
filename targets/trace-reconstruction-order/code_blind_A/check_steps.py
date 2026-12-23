# Curated by Paata Ivanisvili
"""Checks of single steps of Section 3 of blind_reconstruction_A.md (no part of the proof).

A  parity expansion (3.2) against the concatenated words, and Lemma 3.1, for b = 2: all T with |T| <= 2, and all
   triples for the word of length 40 (40000 random triples for the two longer words)
B  the Claim of 3.4 on randomly sampled lines, in exact integers, with all conditions on K satisfied
C  Lemma 3.2: norms of i-th differences of nu_m and of the tail factor, in floating point
The final inequality of Theorem 1 is not tested.
"""
import itertools
import math
import random
from collections import Counter
from fractions import Fraction

import numpy as np

random.seed(20261222)


def sizes(b, K, L):
    S, P = [1], [None]
    for _ in range(b):
        P.append(K * S[-1])
        S.append((2 * P[-1] + L) * S[-1])
    return S, P


def word(j, t, K, sigma, S):
    if j == 0:
        return [(1 - t) // 2]
    plus = word(j - 1, 1, K, sigma, S)
    minus = word(j - 1, -1, K, sigma, S)
    pad = plus * (K * S[j - 1])
    mid = []
    for c in sigma:
        mid += minus if c * t == -1 else plus
    return pad + mid + pad


def sig(offset, j, P, sigma):
    c = offset - P[j]
    return sigma[c] if 0 <= c < len(sigma) else 0


def tree(a, b, S):
    """children[(j, start)] = list of active child blocks (j-1, start), in order."""
    children = {}
    for j in range(b, 0, -1):
        for x in a:
            parent = (j, x // S[j] * S[j])
            child = (j - 1, x // S[j - 1] * S[j - 1])
            lst = children.setdefault(parent, [])
            if child not in lst:
                lst.append(child)
    return children


def labelings(children, block, odd):
    """All labelings (dict block -> label) below `block` with the parity rule."""
    if block[0] == 0:
        yield {}
        return
    kids = children[block]
    for labels in itertools.product("EZS", repeat=len(kids)):
        if labels.count("S") % 2 != (1 if odd else 0):
            continue
        parts = [list(labelings(children, k, l != "E")) for k, l in zip(kids, labels)]
        for combo in itertools.product(*parts):
            out = dict(zip(kids, labels))
            for d in combo:
                out.update(d)
            yield out


def val(lab, S, P, sigma):
    v = Fraction(1)
    for (i, start), l in lab.items():
        j = i + 1
        s = sig((start % S[j]) // S[i], j, P, sigma)
        leaf = i == 0
        if l == "E":
            v *= Fraction(1, 2) if leaf else 1
        elif l == "Z":
            v *= (1 - s * s) * (Fraction(-1, 2) if leaf else 1)
        else:
            v *= s * (Fraction(-1, 2) if leaf else 1)
    return v


def good_blocks(children, lab):
    out = []
    for v, kids in children.items():
        ls = [lab[k] for k in kids]
        if ls.count("S") == 1 and ls.count("Z") == 0:
            out.append(v)
    return out


def literal_hint_vertex(children, lab, root):
    """a block with odd parity and exactly one child containing an element of T"""
    return any((v == root or lab[v] != "E") and len(kids) == 1 for v, kids in children.items())


def part_A():
    for sigma, K in (((1, -1), 1), ((1, -1), 2), ((1, 0, -1), 1)):
        b, L = 2, len(sigma)
        S, P = sizes(b, K, L)
        x, y = word(b, 1, K, sigma, S), word(b, -1, K, sigma, S)
        assert len(x) == len(y) == S[b] and x != y
        root = (b, 0)
        n_conf = n_lab = no_literal = 0
        for r in (1, 2, 3):
            confs = list(itertools.combinations(range(S[b]), r))
            if len(confs) > 40000:
                confs = random.sample(confs, 40000)
            for a in confs:
                ch = tree(a, b, S)
                total = Fraction(0)
                for lab in labelings(ch, root, True):
                    n_lab += 1
                    assert good_blocks(ch, lab), "Lemma 3.1 fails"
                    w = val(lab, S, P, sigma)
                    total += w
                    if w != 0 and not literal_hint_vertex(ch, lab, root):
                        no_literal += 1
                px = math.prod(x[i] for i in a)
                py = math.prod(y[i] for i in a)
                assert px - py == 2 * total, (a, px - py, total)
                n_conf += 1
        bad4 = 0
        for _ in range(3000):
            a = tuple(sorted(random.sample(range(S[b]), 4)))
            ch = tree(a, b, S)
            bad4 += any(not good_blocks(ch, lab) for lab in labelings(ch, root, True))
        print(f"A sigma={sigma} K={K} |W|={S[b]}: {n_conf} configurations, {n_lab} admissible labelings,"
              f" (3.2) and Lemma 3.1 hold; nonzero terms without the literal vertex of hint 3: {no_literal};"
              f" |T|=4: configurations with a labeling without good block: {bad4} of 3000")


def clusters(s, m0):
    out, cur = [], [0]
    for i in range(1, len(s)):
        if s[i] - s[i - 1] < m0:
            cur.append(i)
        else:
            out.append(cur)
            cur = [i]
    return out + [cur]


def sample_configuration(b, S, P, L, k, span):
    """Positions a_1 < ... < a_k in [0, S_b), biased to middle offsets and to near neighbours at all scales."""
    def point():
        x = 0
        for j in range(b, 0, -1):
            e = P[j] + random.randrange(L) if random.random() < 0.8 else random.randrange(2 * P[j] + L)
            x += e * S[j - 1]
        return x
    pts = {point()}
    while len(pts) < k:
        if random.random() < 0.75:
            base = random.choice(sorted(pts))
            scale = random.choice(span)
            q = base + random.randint(-scale, scale)
        else:
            q = point()
        if 0 <= q < S[b]:
            pts.add(q)
    return sorted(pts)


def part_B():
    for b, k, sigma, p in ((1, 1, (1, -1, -1, 1), Fraction(1, 2)), (2, 2, (1, -1, -1, 1), Fraction(1, 2)),
                           (2, 3, (1, -1, -1, 1), Fraction(1, 2)), (2, 3, (1, -1, 0, -1, 1), Fraction(1, 3)),
                           (3, 4, (1, -1), Fraction(1, 2)), (3, 5, (1, -1), Fraction(1, 2))):
        L = len(sigma)
        K = max(20, 2 * L, math.ceil(16 * k * L / p), math.ceil(8 * k / p))
        S, P = sizes(b, K, L)
        root = (b, 0)
        span = [3, S[1]] + [L * S[i] for i in range(b)] + [K * S[i] ** 2 // 3 for i in range(b)]
        checked = shared = scales = 0
        by_scale = Counter()
        for _ in range(6000 if b < 3 else 2500):
            a = sample_configuration(b, S, P, L, k, span)
            gaps = [a[0] + 1] + [a[i] - a[i - 1] for i in range(1, k)]
            s = [0]
            for g in gaps:
                s.append(s[-1] + random.choice([1, max(1, g // 2), g, random.randint(1, g)]))
            T = sorted(random.sample(range(1, k + 1), random.randint(1, k)))
            pos = [None] + a
            ch = tree([pos[i] for i in T], b, S)
            labs = list(itertools.islice(labelings(ch, root, True), 200))
            for lab in random.sample(labs, min(len(labs), 12)):
                goods = good_blocks(ch, lab)
                v = min(goods, key=lambda B: (-B[0], B[1]))
                u = next(c for c in ch[v] if lab[c] == "S")
                j = v[0]
                Sj = S[j - 1]
                cu = (u[1] - v[1]) // Sj - P[j]
                if not 0 <= cu < L:
                    assert val(lab, S, P, sigma) == 0
                    continue
                m0 = p * K * Sj ** 2 / (8 * k)
                inside = [i for i in T if u[1] <= pos[i] < u[1] + Sj]
                C = next(c for c in clusters(s, m0) if inside[0] in c)
                assert all(i in C for i in inside)
                position = lambda i: -1 if i == 0 else pos[i]
                if position(C[-1]) - position(C[0]) > Fraction(K * Sj ** 2, 2):
                    continue
                assert 0 not in C
                phi = None
                for c in range(L):
                    new = pos[:]
                    for i in C:
                        new[i] += (c - cu) * Sj
                    assert all(new[i] < new[i + 1] for i in range(1, k)) and all(v[1] <= new[i] < v[1] + S[j] for i in C)
                    move = {}
                    for (i0, st) in lab:
                        members = [i for i in T if st <= pos[i] < st + S[i0]]
                        move[(i0, st)] = (i0, new[members[0]] // S[i0] * S[i0])
                        assert members == [i for i in T if move[(i0, st)][1] <= new[i] < move[(i0, st)][1] + S[i0]]
                    nlab = {move[B]: l for B, l in lab.items()}
                    assert len(nlab) == len(lab)
                    w = val(nlab, S, P, sigma)
                    if sigma[c] != 0:
                        phi = w / sigma[c] if phi is None else phi
                        assert w == sigma[c] * phi, "Claim fails"
                    else:
                        assert w == 0
                checked += 1
                by_scale[j] += 1
                others = [B for B in ch[v] if B != u and any(B[1] <= pos[i] < B[1] + Sj for i in C if i in T)]
                shared += bool(others)
        print(f"B b={b} k={k} p={p} sigma={sigma} K={K}: Claim checked on {checked} lines"
              f" (scale of v: {dict(sorted(by_scale.items()))}); {shared} of them with other active children of v in the cluster")


def part_C():
    worst = Counter()
    for p in (0.2, 0.5, 0.8):
        q = 1 - p
        Cp = math.sqrt(math.pi * (p * p + 4 * q) / (8 * q))
        for m in (4, 16, 64, 256):
            D = int(m / p + 40 * math.sqrt(m * q) / p + 60)
            d = np.arange(m, D)
            lg = np.array([math.lgamma(x) - math.lgamma(m) - math.lgamma(x - m + 1) for x in d])
            nu = np.zeros(D)
            nu[m:] = np.exp(lg + m * math.log(p) + (d - m) * math.log(q))
            for step in (1, 3, 10):
                for i in (1, 2, 3, 4):
                    pad = np.concatenate([np.zeros(i * step + 5), nu, np.zeros(i * step + 5)])
                    diff, tail = pad.copy(), np.cumsum(pad[::-1])[::-1]
                    for _ in range(i):
                        diff = np.concatenate([diff, np.zeros(step)]) - np.concatenate([np.zeros(step), diff])
                        tail = tail[step:] - tail[:-step]
                    bound = (2 * Cp * step * math.sqrt(2 * i / m)) ** i
                    worst["l1"] = max(worst["l1"], np.abs(diff).sum() / bound)
                    worst["sup"] = max(worst["sup"], np.abs(tail).max() / bound)
    print(f"C largest quotient (norm)/(bound of Lemma 3.2): l1 {worst['l1']:.3f}, tail factor {worst['sup']:.3f}")
    assert worst["l1"] <= 1 and worst["sup"] <= 1


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    print("all assertions passed")
