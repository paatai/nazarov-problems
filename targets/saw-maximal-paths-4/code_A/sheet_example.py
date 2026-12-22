# Exact check for NOTE_A3.md: a self-avoiding path that visits all sites with x1+x2+x3 in {0,1} of a large region (a honeycomb sheet).
# Checked in the inner part: every free site next to the sheet has 3 neighbours on the path; no site is a flat minimum in any of the 6 directions.
from itertools import product
def nb(x):
    for i in range(3):
        for s in (1, -1): yield x[:i]+(x[i]+s,)+x[i+1:]
# site (a,j) of level 0: (a,-a-j,j); of level 1: (a,-a-j+1,j).  A row alternates level 1, level 0 with fixed x3 = j; from level 0 one goes up by e3.
A, B, h = 0, 40, 40
path = []
for j in range(h):
    if j % 2 == 0:
        for a in range(A, B+1): path += [(a, -a-j+1, j), (a, -a-j, j)]
    else:
        path.append((B, -B-j+1, j))
        for a in range(B-1, A-1, -1): path += [(a, -a-j, j)] + ([(a, -a-j+1, j)] if a > A else [])
S = set(path)
assert len(S) == len(path) and all(q in set(nb(p)) for p, q in zip(path, path[1:])) and all(sum(x) in (0, 1) for x in path)
c = (20, -40, 20); inner = [x for x in S if max(abs(a-b) for a, b in zip(x, c)) <= 6]
full = all((x[0]+a, x[1]+b, x[2]-a-b+t) in S for x in inner for a, b in product(range(-1, 2), repeat=2) for t in ((0, 1) if sum(x) == 0 else (0, -1)))
free = {n for x in inner for n in nb(x)}-S
cnt = {sum(z in S for z in nb(n)) for n in free}
def flat(y):
    for i in range(3):
        for s in (1, -1):
            f = lambda x: 4*s*(x[i]-y[i])+sum(abs(x[k]-y[k]) for k in range(3) if k != i)
            if all(f((y[0]+a, y[1]+b, y[2]+c_)) >= 0 for a, b, c_ in product(range(-9, 10), repeat=3) if (y[0]+a, y[1]+b, y[2]+c_) in S): return True
    return False
print('path with %d sites; inner part: %d sites, all sheet sites near it visited: %s' % (len(path), len(inner), full))
print('numbers of path neighbours of the free sites next to the inner part:', cnt)
print('flat minima in the inner part:', sum(flat(y) for y in inner))
