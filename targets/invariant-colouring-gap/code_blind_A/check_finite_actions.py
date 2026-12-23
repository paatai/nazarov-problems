# Curated by Paata Ivanisvili
"""Evidence only (not proof).  Consistency test of chi_inv(F_2, S_0) >= 4 (claim C1).

If F_2 acts on a finite set Y (on the right) so that no s in S_0 has a fixed point, then a proper 3-colouring kappa of
the Schreier graph y ~ y.s would give the invariant random proper 3-colouring f(g) = kappa(y.g), y uniform.
So no such Schreier graph may be 3-colourable.  Tested on random pairs of permutations by backtracking;
the same graphs without the b^j a^2 edges with |j| >= 2 are used as a control (these are often 3-colourable).
"""
import random

random.seed(7)


def compose(p, q):            # first p, then q (right action)
    return [q[x] for x in p]


def power(p, e):
    n = len(p)
    if e < 0:
        inv = [0] * n
        for i, x in enumerate(p):
            inv[x] = i
        p, e = inv, -e
    r = list(range(n))
    for _ in range(e):
        r = compose(r, p)
    return r


def three_colourable(n, adj):
    col = [None] * n

    def choose():
        best, bs = None, None
        for v in range(n):
            if col[v] is None:
                free = {0, 1, 2} - {col[w] for w in adj[v]}
                if best is None or (len(free), -len(adj[v])) < bs:
                    best, bs = (v, free), (len(free), -len(adj[v]))
        return best

    def rec():
        c = choose()
        if c is None:
            return True
        v, free = c
        for x in free:
            col[v] = x
            if rec():
                return True
        col[v] = None
        return False
    return rec()


def graph(n, perms):
    adj = [set() for _ in range(n)]
    for p in perms:
        for i, x in enumerate(p):
            if i == x:
                return None
            adj[i].add(x)
            adj[x].add(i)
    return adj


def main():
    tested = colourable = 0
    ctested = ccol = 0
    tries = 0
    while tested < 400 and tries < 4000000:
        tries += 1
        n = random.choice((8, 10, 12, 14, 16, 18, 20, 24))
        a = list(range(n))
        random.shuffle(a)
        a2 = power(a, 2)
        a3 = compose(a2, a)
        if any(a[i] == i or a3[i] == i for i in range(n)):
            continue
        b = list(range(n))
        random.shuffle(b)
        ws = {j: compose(power(b, j), a2) for j in (-3, -2, -1, 1, 2, 3)}
        g = graph(n, [a, a3] + list(ws.values()))
        if g is None:
            continue
        tested += 1
        colourable += three_colourable(n, g)
        gc = graph(n, [a, a3, ws[1], ws[-1]])
        ctested += 1
        ccol += three_colourable(n, gc)
    print(f"C1: finite actions without fixed points tested: {tested}; 3-colourable: {colourable} (expected 0)")
    print(f"control (only j = +-1): tested {ctested}; 3-colourable: {ccol}")


if __name__ == "__main__":
    main()
