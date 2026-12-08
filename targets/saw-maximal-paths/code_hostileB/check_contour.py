"""Random tests of the geometric claims (i)-(vi) in the proof of Lemma B7 (constructor B, oriented contour).

Diamond picture: Phi(z) = (z1 - z2, z1 + z2) = (u, s); D(z) = l1-ball of radius 1 around Phi(z).  For a finite nn-connected F
the outer diamonds are exactly the sites of O(F) (infinite nn-component of the complement), so
E = {edge D(z) & D(w) : z in F, w in O(F), w - z in {+-e1, +-e2}}, oriented with D(z) on the left (counterclockwise around Phi(z)).
Checks: (i) in-degree = out-degree at every vertex; (ii) (V(E),E) connected; (iii) an Euler circuit exists and never reverses;
(iv) L >= 2(max_W s - min_W s) and L >= 2(max_W u - min_W u); (v) the root (0, s*) is a vertex of E and 1 - L/2 <= s* <= -1 (0 in F);
(vi) exactly L/2 edges are upper edges of their F-diamond and |S(E)| >= L/4, S(E) := outer forward neighbours across them.
Additionally, for F = F(A) built from oriented site percolation, the sites of S(E) are closed (closure under open forward steps).
"""
import random
from collections import deque, defaultdict

NN = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def outside(X):
    xs = [p[0] for p in X]; ys = [p[1] for p in X]
    x0, x1, y0, y1 = min(xs) - 2, max(xs) + 2, min(ys) - 2, max(ys) + 2
    seen = set(); dq = deque()
    for x in range(x0, x1 + 1):
        for y in (y0, y1):
            if (x, y) not in X and (x, y) not in seen:
                seen.add((x, y)); dq.append((x, y))
    for y in range(y0, y1 + 1):
        for x in (x0, x1):
            if (x, y) not in X and (x, y) not in seen:
                seen.add((x, y)); dq.append((x, y))
    while dq:
        x, y = dq.popleft()
        for dx, dy in NN:
            q = (x + dx, y + dy)
            if x0 <= q[0] <= x1 and y0 <= q[1] <= y1 and q not in X and q not in seen:
                seen.add(q); dq.append(q)
    box = (x0, x1, y0, y1)
    return lambda p: (not (box[0] <= p[0] <= box[1] and box[2] <= p[1] <= box[3])) or (p in seen)


def edge_of(z, d):
    """oriented edge of D(z) shared with D(z+d), counterclockwise around Phi(z)."""
    u, s = z[0] - z[1], z[0] + z[1]
    if d == (1, 0):   # upper-right
        return ((u + 1, s), (u, s + 1)), True
    if d == (0, 1):   # upper-left
        return ((u, s + 1), (u - 1, s)), True
    if d == (-1, 0):  # lower-left
        return ((u - 1, s), (u, s - 1)), False
    if d == (0, -1):  # lower-right
        return ((u, s - 1), (u + 1, s)), False
    raise ValueError


def analyse(F, closed=None):
    inO = outside(F)
    E = []; upper = 0; S = set()
    for z in F:
        for d in NN:
            w = (z[0] + d[0], z[1] + d[1])
            if w not in F and inO(w):
                e, up = edge_of(z, d)
                E.append(e)
                if up:
                    upper += 1; S.add(w)
    L = len(E)
    res = {}
    # (i) balance
    indeg = defaultdict(int); outdeg = defaultdict(int)
    for a, b in E:
        outdeg[a] += 1; indeg[b] += 1
    V = set(indeg) | set(outdeg)
    res['balance'] = all(indeg[v] == outdeg[v] for v in V)
    res['segments_once'] = len({frozenset(e) for e in E}) == L
    # (ii) connectivity
    adj = defaultdict(list)
    for a, b in E:
        adj[a].append(b); adj[b].append(a)
    start = next(iter(V)); seen = {start}; dq = deque([start])
    while dq:
        v = dq.popleft()
        for w in adj[v]:
            if w not in seen:
                seen.add(w); dq.append(w)
    res['connected'] = len(seen) == len(V)
    # (iii) Euler circuit (Hierholzer) and non-reversal
    out = defaultdict(list)
    for a, b in E:
        out[a].append(b)
    stack = [start]; circ = []
    ptr = {v: list(out[v]) for v in V}
    while stack:
        v = stack[-1]
        if ptr[v]:
            stack.append(ptr[v].pop())
        else:
            circ.append(stack.pop())
    circ.reverse()
    res['euler'] = (len(circ) == L + 1 and circ[0] == circ[-1])
    rev = False
    for k in range(1, len(circ) - 1):
        if circ[k - 1] == circ[k + 1]:
            rev = True
    if len(circ) > 2 and circ[1] == circ[-2]:
        rev = True
    res['no_reversal'] = not rev
    # (iv) lengths
    svals = [z[0] + z[1] for z in F]; uvals = [z[0] - z[1] for z in F]
    smax, smin = max(svals) + 1, min(svals) - 1
    umax, umin = max(uvals) + 1, min(uvals) - 1
    res['len_s'] = L >= 2 * (smax - smin)
    res['len_u'] = L >= 2 * (umax - umin)
    # (v) root
    if (0, 0) in F:
        cands = []
        for z in F:
            u, s = z[0] - z[1], z[0] + z[1]
            if u == 0:
                cands.append(s - 1)
            elif abs(u) == 1:
                cands.append(s)
        sstar = min(cands)
        res['root_on_contour'] = (0, sstar) in V
        res['root_range'] = (1 - L / 2 <= sstar <= -1)
    # (vi)
    res['upper_half'] = (2 * upper == L)
    res['S_quarter'] = (4 * len(S) >= L)
    if closed is not None:
        res['S_closed'] = all(closed(w) for w in S)
    return res, L


def random_animal(k, rng, holes):
    A = {(0, 0)}; forbidden = set(); cand = {(1, 0), (-1, 0), (0, 1), (0, -1)}
    while len(A) < k and cand:
        q = rng.choice(sorted(cand)); cand.discard(q)
        if rng.random() < holes:
            forbidden.add(q); continue
        A.add(q)
        for dx, dy in NN:
            r = (q[0] + dx, q[1] + dy)
            if r not in A and r not in forbidden:
                cand.add(r)
    return A


def oriented_F(rng, p_closed, Abox=6, cap=4000):
    """A = open nn-cluster of 0 restricted to [-Abox,Abox]^2; F = F(A) (closure under open forward steps). None if too big."""
    st = {}
    def isclosed(q):
        if q not in st:
            st[q] = rng.random() < p_closed
        return st[q]
    if isclosed((0, 0)):
        return None
    A = {(0, 0)}; dq = deque([(0, 0)])
    while dq:
        x, y = dq.popleft()
        for dx, dy in NN:
            q = (x + dx, y + dy)
            if max(abs(q[0]), abs(q[1])) <= Abox and q not in A and not isclosed(q):
                A.add(q); dq.append(q)
    F = set(A); dq = deque(A)
    while dq:
        x, y = dq.popleft()
        for dx, dy in ((1, 0), (0, 1)):
            q = (x + dx, y + dy)
            if q not in F and not isclosed(q):
                F.add(q); dq.append(q)
                if len(F) > cap:
                    return None
    return F, isclosed


def main():
    rng = random.Random(7)
    tally = defaultdict(lambda: [0, 0])
    nsets = 0
    for trial in range(4000):
        F = random_animal(rng.randint(1, 120), rng, rng.choice([0.0, 0.2, 0.45]))
        res, L = analyse(F); nsets += 1
        for k, v in res.items():
            tally[k][0] += 1; tally[k][1] += (not v)
    nF = 0
    for trial in range(20000):
        out = oriented_F(rng, rng.choice([0.3, 0.4, 0.5, 0.6]))
        if out is None:
            continue
        F, isclosed = out
        res, L = analyse(F, closed=isclosed); nF += 1
        for k, v in res.items():
            tally['F(A):' + k][0] += 1; tally['F(A):' + k][1] += (not v)
    print(f"random animals: {nsets}; finite F(A) sets from oriented site percolation: {nF}")
    for k in sorted(tally):
        print(f"  {k:24s} tested {tally[k][0]:6d}  failures {tally[k][1]}")


if __name__ == '__main__':
    main()
