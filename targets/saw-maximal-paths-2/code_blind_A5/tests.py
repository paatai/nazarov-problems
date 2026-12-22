"""Tests for blind_reconstruction_A5.md (evidence only, not used in the proofs).
  python3 tests.py overlap   Lemma 1 (a): intersections of the sets N_j; (3.1): the passages of the 2x3 block
  python3 tests.py good      simulation of P({u,v} is not good | u,v open)
  python3 tests.py surgery S exact surgery (Lemma 4) and recovery, exhaustive in small boxes of Z^3 and Z^2 (seed S)
"""
import sys, itertools, random, math, time


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def unit(d, i, s=1):
    return tuple(s if k == i else 0 for k in range(d))


def neighbours(x):
    d = len(x)
    for i in range(d):
        for s in (1, -1):
            yield x[:i] + (x[i] + s,) + x[i + 1:]


def block(u, v, e, f):
    mf = tuple(-a for a in f)
    return {add(add(a, e), b) for a in (u, v) for b in ((0,) * len(u), f, mf)}


def nbh(U, u, v):
    N = set(U)
    for x in U:
        N.update(neighbours(x))
    return N - {u, v}


def passages(u, v, U):
    """all paths from u to v with at least one other site and all other sites in U"""
    out = []

    def go(p, used):
        for y in neighbours(p[-1]):
            if y == v and len(p) > 1:
                out.append(tuple(p + [v]))
            elif y in U and y not in used:
                go(p + [y], used | {y})
    go([u], {u})
    return out


def test_overlap():
    for d in (7, 9):
        u = (0,) * d
        for gs in (1, -1):
            v = unit(d, 0, gs)
            J = (d - 1) // 2
            for signs in itertools.product((1, -1), repeat=2):
                es = [unit(d, 1 + 2 * j, signs[0]) for j in range(J)]
                fs = [unit(d, 2 + 2 * j, signs[1]) for j in range(J)]
                Ns = [nbh(block(u, v, e, f), u, v) for e, f in zip(es, fs)]
                for i in range(J):
                    assert len(Ns[i]) <= 6 * (2 * d + 1)
                    assert all(sum(abs(a) for a in x) <= 4 for x in Ns[i])
                    for j in range(i):
                        s = add(es[i], es[j])
                        assert Ns[i] & Ns[j] == {add(u, s), add(v, s)}
    for d in (3, 4, 5):
        u = (0,) * d
        v = unit(d, 0)
        for i, j in itertools.permutations(range(1, d), 2):
            U = block(u, v, unit(d, i), unit(d, j, -1))
            P = passages(u, v, U)
            ln = sorted(len(p) - 2 for p in P)
            assert ln == [2, 4, 4], ln
            assert sum(y in U for y in neighbours(u)) == 1 == sum(y in U for y in neighbours(v))
    print("overlap: N_i and N_j have exactly the two common sites u+e_i+e_j, v+e_i+e_j; passages of sizes 2, 4, 4")


def test_good(reps=400):
    rng = random.Random(5)
    for d in (10, 20, 40, 80, 120):
        for name, p in (("1/(2d)", 1 / (2 * d)), ("0.1 log d/d", 0.1 * math.log(d) / d), ("0.2 log d/d", 0.2 * math.log(d) / d)):
            r = reps if d <= 80 else 100
            bad = 0
            for _ in range(r):
                conf = {}
                u = (0,) * 5     # sites are stored sparsely: frozenset of (axis, value)

                def is_open(x):
                    if x not in conf:
                        conf[x] = rng.random() < p
                    return conf[x]

                def site(*vs):
                    c = {}
                    for i, s in vs:
                        c[i] = c.get(i, 0) + s
                    return frozenset((i, s) for i, s in c.items() if s)
                uu, vv = site(), site((0, 1))
                conf[uu] = conf[vv] = True
                good = False
                units = [(i, s) for i in range(d) for s in (1, -1)]
                clear = {}

                def clean(base):
                    """site closed and all neighbours closed, except u and v"""
                    x = site(*base)
                    if x not in clear:
                        ok = not is_open(x)
                        if ok:
                            for h in units:
                                y = site(*base, h)
                                if y != uu and y != vv and is_open(y):
                                    ok = False
                                    break
                        clear[x] = ok
                    return clear[x]
                g = (0, 1)
                for e in units:
                    if e[0] == 0 or good:
                        continue
                    if not (clean((e,)) and clean((g, e))):
                        continue
                    for i in range(1, d):
                        if i == e[0]:
                            continue
                        if all(clean(b) for b in ((e, (i, 1)), (e, (i, -1)), (g, e, (i, 1)), (g, e, (i, -1)))):
                            good = True
                            break
                bad += not good
            print(f"good: d={d}, p={name}={p:.4f}: not good in {bad} of {r} samples", flush=True)


class TooMany(Exception):
    pass


def all_fillings(Q, opn, pairs, limit=40000):
    """all open fillings of the list of pairs, as sets of paths; TooMany if the search is too long"""
    ends = {x for pr in pairs for x in pr}
    res = []
    count = [0]

    def go(k, used, acc):
        if k == len(pairs):
            res.append(frozenset(acc))
            return
        x, y = pairs[k]
        if x == y:
            go(k + 1, used | {x}, acc + [(x,)])
            return

        def walk(p, us):
            count[0] += 1
            if count[0] > limit:
                raise TooMany
            for z in neighbours(p[-1]):
                if z == y:
                    go(k + 1, us | {y}, acc + [tuple(p + [y])])
                elif z in opn and z not in us and z not in ends:
                    walk(p + [z], us | {z})
        walk([x], used | {x})
    go(0, frozenset(), [])
    return res


def longest(fs):
    m = max(sum(len(p) for p in f) for f in fs)
    return [f for f in fs if sum(len(p) for p in f) == m], m


def test_surgery(seed):
    rng = random.Random(seed)
    done = multi = skipped = 0
    tries = 0
    shapes = [(4, 4, 3), (5, 4, 3), (7, 7), (8, 6)]
    big = [(6, 5, 4), (7, 6, 3), (12, 9)]
    t0 = time.time()
    while done < 1500 and time.time() - t0 < 75:
        tries += 1
        shape = rng.choice(shapes)
        Q = set(itertools.product(*[range(a) for a in shape]))
        p = rng.uniform(0.2, 0.42)
        planted = rng.random() < 0.5
        if planted:              # long disjoint paths are planted, few other open sites: several places
            shape = rng.choice(big)
            Q = set(itertools.product(*[range(a) for a in shape]))
            opn = set()
            for _ in range(rng.choice((1, 2, 3))):
                x = rng.choice(sorted(Q))
                for _ in range(rng.randrange(5, 25)):
                    opn.add(x)
                    nx = [y for y in neighbours(x) if y in Q and y not in opn]
                    if not nx:
                        break
                    x = rng.choice(nx)
            opn |= {x for x in Q if rng.random() < 0.04}
        else:
            opn = {x for x in Q if rng.random() < p}
        # random disjoint open paths give the link set
        used = set()
        pairs = []
        for _ in range(rng.choice((1, 2, 3))):
            fr = sorted(opn - used)
            if not fr:
                break
            x = rng.choice(fr)
            path = [x]
            used.add(x)
            for _ in range(rng.randrange(2, 14)):
                nx = [y for y in neighbours(path[-1]) if y in opn and y not in used]
                if not nx:
                    break
                path.append(rng.choice(nx))
                used.add(path[-1])
            pairs.append((path[0], path[-1]))
        try:
            fs = all_fillings(Q, opn, pairs)
        except TooMany:
            skipped += 1
            continue
        best, size = longest(fs)
        if len(best) != 1:
            continue
        r = best[0]
        places = []
        taken = set()
        steps = [(a, b) for q in r for a, b in zip(q, q[1:])]
        rng.shuffle(steps)
        for u, v in steps:
            F = {x for x in Q - opn if all(y not in opn or y in (u, v) for y in neighbours(x))}
            F = {x for x in F if x not in taken and all(y not in taken for y in neighbours(x))}
            bl = []
            d = len(shape)
            for i, j in itertools.permutations(range(d), 2):
                for a, b in ((1, 1), (-1, 1)):
                    if u[i] == v[i] and u[j] == v[j]:
                        B = block(u, v, unit(d, i, a), unit(d, j, b))
                        if B <= F:
                            bl.append(B)
            if bl:
                B = rng.choice(bl)
                extra = [x for x in sorted(F - B) if any(y in B for y in neighbours(x))]
                F = B | set(rng.sample(extra, min(len(extra), rng.randrange(3))))
            elif len(F) > 9:
                near = [x for x in F if min(sum(abs(a - b) for a, b in zip(x, w)) for w in (u, v)) <= 2]
                F = set(rng.sample(sorted(near), min(9, len(near))))
            elif rng.random() < 0.3 and len(F) > 3:
                F = set(rng.sample(sorted(F), len(F) - 1))
            P = passages(u, v, F)
            if not P:
                continue
            m = max(map(len, P))
            P = [q for q in P if len(q) == m]
            if len(P) >= 2:
                places.append((u, v, F, P))
                taken |= F
                if len(places) == 3:
                    break
        if not places:
            continue
        new = set(opn)
        for _, _, F, _ in places:
            new |= F
        try:
            got, size2 = longest(all_fillings(Q, new, pairs))
        except TooMany:
            skipped += 1
            continue
        want = set()
        for ch in itertools.product(*[pl[3] for pl in places]):
            ins = {}
            for (u, v, _, _), q in zip(places, ch):
                ins[u, v] = q[1:-1]
                ins[v, u] = q[1:-1][::-1]
            f = set()
            for q in r:
                w = [q[0]]
                for a, b in zip(q, q[1:]):
                    w += list(ins.get((a, b), ())) + [b]
                f.add(tuple(w))
            want.add(frozenset(f))
        assert set(got) == want
        assert size2 == size + sum(len(pl[3][0]) - 2 for pl in places)
        # recovery: steps in some but not all longest fillings
        ed = [{frozenset(s) for q in f for s in zip(q, q[1:])} for f in got]
        diff = set.union(*ed) - set.intersection(*ed)
        for u, v, F, _ in places:
            assert any(s <= F | {u, v} for s in diff)
        assert all(any(s <= F | {u, v} for u, v, F, _ in places) for s in diff)
        done += 1
        multi += len(places) > 1
    print(f"surgery (seed {seed}): {done} configurations with places (of {tries} tried, {skipped} skipped because of the search time), {multi} with 2 or 3 places: "
          "longest fillings after the surgery exactly as in Lemma 4, places recovered", flush=True)


if __name__ == "__main__":
    a = sys.argv[1]
    if a == "overlap":
        test_overlap()
    elif a == "good":
        test_good()
    else:
        test_surgery(int(sys.argv[2]))
