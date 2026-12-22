"""Curated by Paata Ivanisvili
zygmund-exponent-3 (N133): the combinatorial steps of the growth lemma as it is printed on the sheet ("Unions of arcs without thin gaps"). Exact integers. Evidence only.
Circle of N units; G = random union of arcs without theta-thin gaps, theta = 1/p, p >= 16. All lengths are multiples of 64 p, so that every quantity below is an integer.
Checked: components of length >= t, and those of length <= t, have total length >= |G|/2; the lengthened arcs are disjoint; |G1| >= (1 + theta/2)|G|; |E'| >= |G|/4;
e_c <= delta/4, m_c >= e_c, the two arcs of a component have length <= delta, at least half in G, contain the added pieces and lie in the lengthened component.
"""
import random
rnd = random.Random(17); worst = 9.0; wE = 9.0; ones = 0; T = 20000
for _ in range(T):
    p = rnd.choice((16, 16, 20, 50, 200)); u = 64*p; k = rnd.choice((1, 1, 2, 3, 5, 12, 40)); s = rnd.randint(0, 14)
    l = [u*int(2**rnd.uniform(0, s)) for _ in range(k)]                                     # component lengths
    g = [(l[i]+l[(i+1) % k])//p+1+(0 if rnd.random() < .6 else rnd.randrange(8*max(l))) for i in range(k)]   # |g| > theta(|c|+|c'|), often barely
    G = sum(l); ones += k == 1
    t = max(x for x in l if 2*sum(y for y in l if y >= x) >= G)
    assert 2*sum(y for y in l if y >= t) >= G and 2*sum(y for y in l if y <= t) >= G
    e = [x//(2*p) if x <= t else 0 for x in l]; d = t//8
    for i in range(k): assert 2*(e[i]+e[(i+1) % k]) < g[i]
    G1 = G+2*sum(e); assert 2*p*(G1-G) >= G; worst = min(worst, (G1-G)*p/G)
    E = sum(max(0, x-4*d) for x in l); assert 4*E >= G; wE = min(wE, E/G)                 # E' = {x : x+[0,4 delta] in G}
    for x, y in zip(l, e):
        if x <= t:
            m = min(x, d-y); assert 4*y <= d and m >= y and m+y <= d and 2*m >= m+y and m <= x
print("%d sets (%d with one arc), all assertions hold; smallest (|G1|-|G|)/(theta|G|) = %.4f (claimed 1/2); smallest |E'|/|G| = %.4f (claimed 1/4)" % (T, ones, worst, wE))
