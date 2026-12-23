# Curated by Paata Ivanisvili
"""Section 6.3, proof of Proposition 6.1, third fact.  Curves meet edges only in sites, so N consists of open unit squares and closed sites.
Example in a rectangle: f = bottom side and the lower parts of the two vertical sides, f' = the rest of the boundary (without the two ports x = (0,8), y = (W,8)).
Omega and f' have open collars, and one open path P joins the two collars; all other inner sites are closed.  Facts 1 and 2 hold, and N u f does not separate
Omega from f' (P avoids N u f), but the closure of N does.  So the sentence after the three facts does not follow from them as printed."""
from collections import deque
W, H, h0 = 26, 40, 8
def on_f(x, y):  return (y == 0) or (x in (0, W) and y < h0)
def on_f2(x, y): return (y == H and 0 <= x <= W) or (x in (0, W) and y > h0)
inner = lambda x, y: 0 < x < W and 0 < y < H
ax, bx, ay, by = 11, 15, 14, 18                                             # Omega: boundary of the square [ax,bx] x [ay,by]
Om = {(x, y) for x in range(ax, bx+1) for y in range(ay, by+1) if x in (ax, bx) or y in (ay, by)}
dist = lambda p, S: min(max(abs(p[0]-a), abs(p[1]-b)) for a, b in S)
F2 = {(x, y) for x in range(W+1) for y in range(H+1) if on_f2(x, y)}
port = {(0, h0), (W, h0)}
opened = {(x, y) for x in range(1, W) for y in range(1, H) if (ax <= x <= bx and ay <= y <= by) or dist((x, y), Om) <= 2 or dist((x, y), F2 | port) <= 2}
P = {(13, y) for y in range(by+3, H-2)}; P -= opened; opened |= P
sq = {(i, j) for i in range(W) for j in range(H)}
cor = lambda s: [(s[0], s[1]), (s[0]+1, s[1]), (s[0], s[1]+1), (s[0]+1, s[1]+1)]
N = {s for s in sq if any(on_f(*c) for c in cor(s))}; q = deque(N)
while q:
    s = q.popleft()
    for c in cor(s):
        if inner(*c) and c not in opened:
            for t in ((c[0]-1, c[1]-1), (c[0], c[1]-1), (c[0]-1, c[1]), (c[0], c[1])):
                if t in sq and t not in N: N.add(t); q.append(t)
fact1 = not any(on_f2(*c) for s in N for c in cor(s)); fact2 = not any(c in Om for s in N for c in cor(s))
# literal third fact: a path from Omega to f' in the complement of N u f, along edges and through open sites
seen = set(Om); q = deque(Om); lit = False
while q:
    x, y = q.popleft()
    for z in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
        if on_f2(*z): lit = True
        if inner(*z) and z in opened and z not in seen: seen.add(z); q.append(z)
# component V of the complement of closure(N) that contains Omega: squares outside N, joined through common edges
V = {(i, j) for i in range(ax, bx) for j in range(ay, by)}; q = deque(V)
while q:
    i, j = q.popleft()
    for t in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
        if t in sq and t not in N and t not in V: V.add(t); q.append(t)
reach = any(on_f2(*c) for s in V for c in cor(s))
cut = sum(1 for (x, y) in P if (x-1, y) in N and (x, y) in N)
print("fact 1 (no chord without open sites from f to f') holds:", fact1)
print("fact 2 (no arc without open sites from f to Omega) holds:", fact2)
print("literal third fact (N u f does not separate Omega from f') holds:", lit)
print("the component V of the complement of the closure of N that contains Omega reaches f':", reach)
print("sites of P with N on both sides, so that a chord from f to f crosses P in ONE open site:", cut)
