# Curated by Paata Ivanisvili
"""Audit A of N026: Theorem 1 carried out explicitly in rational arithmetic (written from the proof, independent of code_A).

Input: random step weight w, step function phi, multipliers |eps_J| <= 1, start y0, on a dyadic tree of depth 1-3.
Output: an explicit finite dyadic tree with a new weight, a new function and signs +-1 only.  Everything is then recomputed from the
terminal intervals of the new tree by a separate routine (check), which knows nothing about the construction:
  * every step is exactly +-1:  |psi_+ - psi_-| = |phi_+ - phi_-| (equality of rational numbers);
  * the means of phi, psi over I are the old ones; the law of the weight is the old one;
  * for every dyadic interval the pair (mean, min) of the new weight is such a pair of the old weight; so [w]_{A_1} is the same;
  * cost_new - cost_old and w{psi >= 1} - w_new{psi_new >= 1} are at most C 2^{-k}, k = number of waiting steps.
usage: python3 explicit_replacement.py [runs] [k] [seed]
"""
import random, sys
from flint import fmpq

Z, ONE, H = fmpq(0), fmpq(1), fmpq(1, 2)
sys.setrecursionlimit(10000)


class J:
    """node of the old tree: w mean, m minimum, P = (p, q) position of the old strategy"""

    def __init__(self, W, phi, eps, y, idx=1):
        n = len(W)
        self.x = sum(phi) / n
        self.w, self.m = sum(W) / n, min(W)
        self.P = ((1 - y - self.x) / 2, (1 - y + self.x) / 2)
        self.kids = None
        if n > 1:
            h = n // 2
            d = eps[idx] * (sum(phi[:h]) - sum(phi[h:])) / n
            self.kids = (J(W[:h], phi[:h], eps, y + d, 2 * idx), J(W[h:], phi[h:], eps, y - d, 2 * idx + 1))


# new trees: terminal ('t', w, phi, psi) or ('n', left, right)
def term(node, P):
    return ('t', node.w, P[1] - P[0], 1 - P[0] - P[1])


def flat(node, P):
    """copy of the weight tree of node, phi and psi constant"""
    if node.kids is None:
        return term(node, P)
    return ('n', flat(node.kids[0], P), flat(node.kids[1], P))


def cheap(node, P, k):
    """plan of (P2): all of phi goes to a small interval where w = m_J.  x >= 0: only q moves; x < 0: only p moves"""
    p, q = P
    x = q - p
    if x == 0:
        return flat(node, P)
    zero = (p, p) if x > 0 else (q, q)
    dbl = (p, p + 2 * x) if x > 0 else (q - 2 * x, q)
    if k > 0:
        return ('n', cheap(node, dbl, k - 1), flat(node, zero))
    if node.kids is None:
        return term(node, P)
    a, b = node.kids
    if a.m == node.m:
        return ('n', cheap(a, dbl, 0), flat(b, zero))
    return ('n', flat(a, zero), cheap(b, dbl, 0))


def walk(node, b, q, a, c, fa, fc, k, K):
    """waiting on the line of constant q from abscissa b between a < c; fa, fc: plans at the end points"""
    if b == a:
        return fa()
    if b == c:
        return fc()
    if k == 0:
        return cheap(node, (b, q), K)
    if b - a <= c - b:
        return ('n', fa(), walk(node, 2 * b - a, q, a, c, fa, fc, k - 1, K))
    return ('n', walk(node, 2 * b - c, q, a, c, fa, fc, k - 1, K), fc())


def swap(tree):
    """exchange of p and q: phi -> -phi"""
    if tree[0] == 't':
        return ('t', tree[1], -tree[2], tree[3])
    return ('n', swap(tree[1]), swap(tree[2]))


class Mirror:
    """the old tree with p and q exchanged"""

    def __init__(self, node):
        self.w, self.m, self.P = node.w, node.m, (node.P[1], node.P[0])
        self.kids = None if node.kids is None else (Mirror(node.kids[0]), Mirror(node.kids[1]))


STAT = {}


def plan(node, t, K):
    """+-1 plan at node from the position t*P_node"""
    P = (t * node.P[0], t * node.P[1])
    if node.kids is None:
        return term(node, P)
    if P[0] <= 0 or P[1] <= 0:
        STAT['R'] = STAT.get('R', 0) + 1
        return cheap(node, P, K)
    p, q = P
    A, B = node.kids
    Pp, Pm = [(t * z.P[0], t * z.P[1]) for z in (A, B)]
    assert (Pp[0] - Pm[0]) * (Pp[1] - Pm[1]) <= 0
    order = not (Pp[0] > Pm[0] or Pp[1] < Pm[1])        # True: '+' (p small, q large) is the first half
    if not order:
        A, B, Pp, Pm = B, A, Pm, Pp

    def split(ta, tb):
        """first half gets A at scale ta*t, second B at scale tb*t (in the original order of the halves)"""
        u, v = plan(A, ta * t, K), plan(B, tb * t, K)
        return ('n', u, v) if order else ('n', v, u)

    inR = lambda X: X[0] <= 0 or X[1] <= 0
    if inR(Pp) and inR(Pm):                             # case 1: P5
        STAT['1'] = STAT.get('1', 0) + 1

        def dbl(b, k):
            if k == 0:
                return cheap(node, (b, q), K)
            return ('n', cheap(node, (Z, q), K), dbl(2 * b, k - 1))
        return dbl(p, K)
    if inR(Pm):                                         # mirror image of case 2
        STAT['2m'] = STAT.get('2m', 0) + 1
        return swap(plan(Mirror(node), t, K))
    if inR(Pp):                                         # case 2: q_+ >= q_- > 0 >= p_+
        STAT['2'] = STAT.get('2', 0) + 1
        X1 = q * (Pp[0] / Pp[1] + Pm[0] / Pm[1]) / 2    # abscissa of q*A
        X2 = q * Pp[0] / Pp[1]
        if X1 == X2:
            return split(q / Pp[1], q / Pm[1])
        return walk(node, p, q, X2, X1, lambda: cheap(node, (X2, q), K), lambda: split(q / Pp[1], q / Pm[1]), K, K)
    STAT['3'] = STAT.get('3', 0) + 1
    X1 = q * (Pp[0] / Pp[1] + Pm[0] / Pm[1]) / 2
    Bq = (Pp[1] / Pp[0] + Pm[1] / Pm[0]) / 2
    X2 = q / Bq
    f1 = lambda: split(q / Pp[1], q / Pm[1])
    f2 = lambda: split(X2 / Pp[0], X2 / Pm[0])
    if p == X1:
        return f1()
    if p == X2:
        return f2()
    if X1 < X2:
        return walk(node, p, q, X1, X2, f1, f2, K, K)
    return walk(node, p, q, X2, X1, f2, f1, K, K)


def check(tree, pairs, law, mass=ONE):
    """recomputed from the terminal intervals: mean phi, mean psi, mean w, min w, cost, good mass; number of nodes"""
    if tree[0] == 't':
        _, w, x, y = tree
        law[w] = law.get(w, Z) + mass
        assert (w, w) in pairs
        return x, y, w, w, abs(x) * w, (w if y >= 1 else Z), 1
    a, b = check(tree[1], pairs, law, mass / 2), check(tree[2], pairs, law, mass / 2)
    assert abs(a[0] - b[0]) == abs(a[1] - b[1]), 'not a +-1 step'
    w, m = (a[2] + b[2]) / 2, min(a[3], b[3])
    assert (w, m) in pairs, 'new pair (mean, min)'
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, w, m, (a[4] + b[4]) / 2, (a[5] + b[5]) / 2, a[6] + b[6] + 1


def pairset(node, S):
    S.add((node.w, node.m))
    if node.kids is None:
        S.add((node.w, node.w))
    else:
        pairset(node.kids[0], S)
        pairset(node.kids[1], S)
    return S


def old(node, S):
    if node.kids is None:
        x, y = node.P[1] - node.P[0], 1 - node.P[0] - node.P[1]
        S[node.w] = S.get(node.w, Z) + 1
        return abs(x) * node.w, (node.w if y >= 1 else Z), 1
    a, b = old(node.kids[0], S), old(node.kids[1], S)
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a[2] + b[2]


def main(runs, K, seed):
    rnd = random.Random(seed)
    wc = wl = None
    nodes = nonempty = 0
    for _ in range(runs):
        depth = rnd.choice((1, 2, 2, 3))
        N = 1 << depth
        W = [fmpq(rnd.randint(1, 20), rnd.choice((1, 2, 3))) for _ in range(N)]
        phi = [fmpq(rnd.randint(-20, 20), 8) for _ in range(N)]
        eps = [None] + [fmpq(rnd.randint(-6, 6), 6) for _ in range(N)]
        y0 = rnd.choice((Z, Z, fmpq(-1), H, fmpq(-1, 3)))
        root = J(W, phi, eps, y0)
        new = plan(root, ONE, K)
        law, S = {}, {}
        x, y, w, m, cost, good, n = check(new, pairset(root, set()), law)
        c0, g0, L = old(root, S)
        assert x == root.x and y == y0 and w == root.w and m == root.m
        assert all(law.get(v, Z) == S[v] / L for v in S) and set(law) == set(S)
        nodes += n
        nonempty += (g0 > 0)
        a, b = (cost - c0) / (1 + c0), (g0 - good) / max(W)
        wc = a if wc is None or a > wc else wc
        wl = b if wl is None or b > wl else wl
    print('runs %d (depth 1-3, nonempty level set in %d), k = %d waiting steps, %d nodes checked: all steps exactly +-1,' % (runs, nonempty, K, nodes))
    print('   means, law of w and all pairs (mean, min) as before; cases used:', dict(sorted(STAT.items())))
    print('   max of (new cost - old cost)/(1+old cost) = %.3e, max of (lost w-measure)/max w = %.3e;  2^-k = %.3e' % (float(wc), float(wl), 2.0 ** -K))
    return wc, wl


if __name__ == '__main__':
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    for k in (3, 5, K):
        STAT.clear()
        a, b = main(runs, k, seed)
        assert a <= fmpq(40, 2 ** k) and b <= fmpq(8, 2 ** k)
    print('ALL CHECKS PASSED')
