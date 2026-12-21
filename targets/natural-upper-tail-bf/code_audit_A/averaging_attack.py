# Curated by Paata Ivanisvili
# Attack on Lemma 6.1 (averaging lemma) of constructor_A.md: exact minimisation of avg G under (H) on ultrametric (tree) configurations.
# Evidence only.
#
# Model. Y' is the set of leaves of a tree; two leaves whose last common ancestor is the node v have distance d(v), d strictly decreasing
# along branches, d(root) <= 2r, r = 1. Open balls are the node sets, and for a node with n leaves the strongest requirement of (H) is
#   #{y in v : G(y) >= val(v)} >= n/2,   val(v) = (1/8) n^{1/m} lambda,  lambda = log(n^{1/m}/(A0 d(v)^2)) >= 1.
# A0 is a free parameter of the lemma (a_0 does not depend on it), so A0 = 1 is used.
# Exact minimum: sum G = int_0^oo |{G >= s}| ds, and for every s the smallest admissible set {G >= s} has size need_s(root),
#   need_s(v) = max( ceil(n/2) 1{val(v) >= s}, sum of need_s over the children );
# the optimal sets can be chosen nested in s (augmentation in the laminar matroid of the complements), so min sum G = int need_s(root) ds.
# Ratio reported: min avg G / ( K^{1/m} max(lambda_B, avg l_r) ), lambda_B = log(K^{1/m}/(9 A0)), l_r = log(1 + 3/d).
import math, random, sys

A0 = 1.0


class Node:
    __slots__ = ("n", "logd", "ch")

    def __init__(self, n, logd, ch):
        self.n, self.logd, self.ch = n, logd, ch  # logd = natural log of the diameter d(v); leaves: n = 1, ch = []


LEAF = Node(1, -math.inf, [])


def leaves(k):
    return [LEAF] * k


def make(logd, ch):
    return Node(sum(c.n for c in ch), logd, ch)


def nodes(root):
    st, out = [root], []
    while st:
        v = st.pop()
        if v.n > 1:
            out.append(v)
            st.extend(c for c in v.ch if c.n > 1)
    return out


def val(v, m):
    lam = math.log(v.n) / m - math.log(A0) - 2 * v.logd
    return v.n ** (1.0 / m) * lam / 8 if lam >= 1 else 0.0


def avg_l(root):
    tot = 0.0
    for v in nodes(root):
        s2 = sum(c.n ** 2 for c in v.ch)
        pairs = v.n ** 2 - s2  # ordered pairs separated at v
        x = math.log(3.0) - v.logd
        tot += pairs * (x + math.log1p(math.exp(-x)))
    K = root.n
    return tot / (K * (K - 1.0))


def min_sum_G(root, m):
    ns = nodes(root)[::-1]  # children before parents
    idx = {id(v): i for i, v in enumerate(ns)}
    vals = [val(v, m) for v in ns]
    par = [-1] * len(ns)
    for i, v in enumerate(ns):
        for c in v.ch:
            if c.n > 1:
                par[idx[id(c)]] = i
    # sweep s downwards; need(v) increases; update along the path to the root
    order = sorted(range(len(ns)), key=lambda i: -vals[i])
    need = [0] * len(ns)
    chsum = [0] * len(ns)
    act = [False] * len(ns)
    tot, prev, j = 0.0, None, 0
    root_i = len(ns) - 1
    k = 0
    while k < len(order) and vals[order[k]] > 0:
        s = vals[order[k]]
        if prev is not None:
            tot += need[root_i] * (prev - s)
        prev = s
        while k < len(order) and vals[order[k]] == s:
            i = order[k]
            act[i] = True
            while i != -1:
                new = max(chsum[i], (ns[i].n + 1) // 2 if act[i] else 0)
                if new == need[i]:
                    break
                dlt = new - need[i]
                need[i] = new
                i = par[i]
                if i != -1:
                    chsum[i] += dlt
            k += 1
    if prev is not None:
        tot += need[root_i] * prev
    return tot


def ratio(root, m):
    K = root.n
    lamB = math.log(K) / m - math.log(9 * A0)
    if lamB < 1:
        return None
    a = min_sum_G(root, m) / K
    l = avg_l(root)
    return a / (K ** (1.0 / m) * max(lamB, l)), lamB, l


# ---------- families ----------
L2 = math.log(2.0)


def chain(K, prof, T):
    """nested clusters: about prof(t)*K points within 2^{-t}"""
    cur = make(-T * L2, leaves(max(2, int(prof(T) * K))))
    for t in range(T - 1, -1, -1):
        want = max(cur.n, int(prof(t) * K)) if t else K
        cur = make(-t * L2, [cur] + leaves(want - cur.n)) if want > cur.n else Node(cur.n, cur.logd, cur.ch)
    return cur


def hier(branch, contr, K):
    """regular hierarchy: Cantor-type set, 'branch' children, contraction exp(-contr) per generation"""
    def rec(n, logd):
        if n <= 1:
            return LEAF
        if n <= branch:
            return make(logd, leaves(n))
        q, rem = divmod(n, branch)
        return make(logd, [rec(q + (1 if i < rem else 0), logd - contr) for i in range(branch)])
    return rec(K, 0.0)


def forest_chain(K, copies, prof, T):
    k = K // copies
    return make(L2 * 0.5, [chain(k, prof, T) if True else None for _ in range(copies)]) if copies > 1 else chain(K, prof, T)


def random_tree(K, rng, depth=0, logd=0.0):
    if K <= 1:
        return LEAF
    if K <= 3 or rng.random() < 0.05:
        return make(logd, leaves(K))
    ty = rng.random()
    drop = rng.expovariate(1.0 / rng.choice([0.7, 2, 10, 60, 400]))
    if ty < 0.45:  # one heavy child plus dust
        h = max(1, int(K * rng.choice([0.95, 0.8, 0.6, 0.5, 0.3, 0.15])))
        return make(logd, [random_tree(h, rng, depth + 1, logd - drop - 1e-9)] + leaves(K - h))
    b = rng.choice([2, 2, 3, 4, 8, 16])
    b = min(b, K)
    q, rem = divmod(K, b)
    return make(logd, [random_tree(q + (1 if i < rem else 0), rng, depth + 1, logd - drop - 1e-9) for i in range(b)])


def main():
    sys.setrecursionlimit(100000)
    rng = random.Random(95)
    for m in (2, 3):
        K = {2: 6000, 3: 40000}[m]
        res = []
        e = m / (m + 1.0)
        for T in (10, 100, 1000, 10000):
            res.append((f"chain critical profile (t+1)^(-m/(m+1)), T={T}", ratio(chain(K, lambda t: (t + 1) ** (-e), T), m)))
        for q in (0.3, 0.5, 0.7, 1.0, 1.5):
            res.append((f"chain profile (t+1)^(-{q}), T=2000", ratio(chain(K, lambda t: (t + 1) ** (-q), 2000), m)))
        for cp in (2, 5, 20):
            res.append((f"{cp} copies of the critical chain, T=1000", ratio(forest_chain(K, cp, lambda t: (t + 1) ** (-e), 1000), m)))
        for b in (2, 4, 10, 50):
            for c in (0.7, 3.0, 30.0, 1000.0):
                res.append((f"Cantor type: {b} children, contraction e^-{c}", ratio(hier(b, c, K), m)))
        for (nm, x) in res:
            if x:
                print(f"m={m} {nm:58s} ratio {x[0]:9.4f}  lambda_B {x[1]:6.2f}  avg l {x[2]:9.2f}")
        best = None
        cnt = 0
        for it in range(4000 if m == 2 else 1500):
            t = random_tree(K, rng)
            x = ratio(t, m)
            if x is None:
                continue
            cnt += 1
            if best is None or x[0] < best[0]:
                best = x
        print(f"m={m} random trees: {cnt} samples, smallest ratio {best[0]:.4f} (lambda_B {best[1]:.2f}, avg l {best[2]:.2f})")
        # hill climbing on the profile of a chain: minimise the ratio over nonincreasing profiles on dyadic blocks of scales
        blocks = [2 ** i for i in range(0, 13)]
        logs = [-e * math.log(b + 1) for b in blocks]
        def prof_from(lg):
            def f(t):
                i = min(len(blocks) - 1, max(0, int(math.log2(t)) if t >= 1 else 0))
                return math.exp(min(0.0, lg[i]))
            return f
        cur = logs[:]
        val0 = ratio(chain(K, prof_from(cur), 4096), m)[0]
        for it in range(600):
            i = rng.randrange(len(cur))
            new = cur[:]
            new[i] += rng.gauss(0, 0.35)
            for j in range(1, len(new)):
                new[j] = min(new[j], new[j - 1])
            v = ratio(chain(K, prof_from(new), 4096), m)
            if v and v[0] < val0:
                cur, val0 = new, v[0]
        print(f"m={m} optimised chain profile over 13 dyadic blocks of scales (T=4096): ratio {val0:.4f}")
        sys.stdout.flush()


def necessity():
    """m = 1: the lemma must fail (p = 1); chain with profile (t+1)^{-1/2}: the ratio should decay like 1/log T"""
    K = 200000
    for T in (10, 100, 1000, 10000, 40000):
        x = ratio(chain(K, lambda t: (t + 1) ** (-0.5), T), 1)
        # for m = 1, lambda_B = log(K/9) is large, so the term avg l is isolated
        a = min_sum_G(chain(K, lambda t: (t + 1) ** (-0.5), T), 1) / K / K
        tail = x[2]
        print(f"m=1 (outside the hypothesis) critical chain T={T:6d}: min avg G / K = {a:8.4f}, avg l = {tail:7.3f}, lambda_B = {x[1]:.2f}")


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili -- output of averaging_attack.py (evidence only)")
    main()
    necessity()
