"""Hostile audit D, items 3-4: column systems (H1)-(H2) of Theorems A, B and B'' (constructor_D.md §5, §6.1, §6.2),
checked by exact group multiplication.

For a pair with base points x, x' (x' = x b, or x' = x e1 in Theorem A) and column generator a:
  D   = max_j |y(j)^-1 y'(j)|_S over j in a range (BFS word length),
  switch edges = (s, s') with y(s)^-1 y'(s') in S, |s - s'| <= 40, typed by chi(y(s)) (must equal chi(y'(s'))),
  ell = least window length such that every window of that length contains a switch edge of each type.
The script reports D, ell and compares with the sheet (Theorem A: D = 3, ell = 6; Theorem B'': ell <= 6 + 2|m'|).
Run: python3 check_switches.py
"""
import random

from gamma_group import Group, mvec

random.seed(11)


def system(G, S, a, x, xp, J=36):
    dist = G.words(S, 16)
    chi = lambda g: g[2] % 2
    Dm = 0
    bad = 0
    ys = {j: G.mul(x, G.pow(a, j)) for j in range(-J - 45, J + 46)}
    yps = {j: G.mul(xp, G.pow(a, j)) for j in range(-J - 45, J + 46)}
    for j in range(-J, J + 1):
        d = dist.get(G.mul(G.inv(ys[j]), yps[j]))
        if d is None:
            bad += 1
        else:
            Dm = max(Dm, d)
    Sset = set(S)
    sw = {0: [], 1: []}
    for s in range(-J - 40, J + 41):
        for sp in range(s - 40, s + 41):
            if sp not in yps:
                continue
            if G.mul(G.inv(ys[s]), yps[sp]) in Sset:
                if chi(ys[s]) != chi(yps[sp]):
                    bad += 1
                sw[chi(ys[s])].append((min(s, sp), max(s, sp)))
    ell = None
    for L in range(1, 80):
        ok = all(any(k <= lo and hi <= k + L - 1 for lo, hi in sw[pi]) for pi in (0, 1) for k in range(-12, 0))
        if ok:
            ell = L
            break
    return Dm, ell, bad


total = 0
for name in ('tri', 'hex'):
    G = Group(name)
    o = G.o
    # Theorem A
    t, e1 = (0, 0, 1), (1, 0, 0)
    S = [t, G.inv(t), e1, G.inv(e1)]
    for v in [(0, 0), (2, 5), (-4, 1)]:
        Dm, ell, b = system(G, S, t, (v[0], v[1], 0), (v[0] + 1, v[1], 0))
        total += b + (Dm > 3) + (ell is None or ell > 6)
        print(f'{name} Theorem A  v={v}: D={Dm} ell={ell} bad={b}')
    # Theorem B: a = (w, m) odd, b = (u, 0)
    for _ in range(12):
        m = random.choice([1, -1, 3, -3, 5, -5, 7])
        w = (random.randint(-2, 2), random.randint(-2, 2))
        u = (random.randint(-2, 2), random.randint(-2, 2))
        if u == (0, 0):
            continue
        a, b = (w[0], w[1], m), (u[0], u[1], 0)
        S = [a, G.inv(a), b, G.inv(b)]
        n = random.randrange(abs(m))
        x = (random.randint(-5, 5), random.randint(-5, 5), n)
        Dm, ell, bb = system(G, S, a, x, G.mul(x, b))
        total += bb + (ell is None or ell > 6)
        print(f'{name} Theorem B  a={a} b={b}: D={Dm} ell={ell} bad={bb}')
    # Theorem B'': a = (w, +-1), b = (u, m') even, b not in <a>
    for _ in range(12):
        e = random.choice([1, -1])
        w = (random.randint(-2, 2), random.randint(-2, 2))
        mp = 2 * random.randint(-3, 3)
        u = (random.randint(-2, 2), random.randint(-2, 2))
        a, b = (w[0], w[1], e), (u[0], u[1], mp)
        if b == G.pow(a, mp * e):
            continue
        S = [a, G.inv(a), b, G.inv(b)]
        aa = a if e == 1 else G.inv(a)
        x = (random.randint(-5, 5), random.randint(-5, 5), 0)
        Dm, ell, bb = system(G, S, aa, x, G.mul(x, b))
        bound = 6 + 2 * abs(mp)
        total += bb + (ell is None or ell > bound)
        print(f"{name} Theorem B'' a={a} b={b}: D={Dm} ell={ell} (sheet bound {bound}) bad={bb}")
print('TOTAL bad =', total)
