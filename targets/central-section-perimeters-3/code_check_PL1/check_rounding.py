# Curated by Paata Ivanisvili
"""Check 1 of PLANAR_LOWER.md (evidence only): the bounds of Section 3 of check_planar_lower_1.md.
(1) removing the circle vertices with an angle < b1 (> pi-b1) lowers the length by at most 2 R b1 (2+t_m) (6 R b1);
(2) moving all vertices to nodes: F(original) - max F(node arcs next to it) <= 2 lambda R d^2 + sum of the terms (2.1); random arcs, the moves are carried out."""
import math, random
random.seed(3); PI = math.pi
def pt(x, r): return (x*math.sin(r), x*math.cos(r))
def dist(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def I(a, b):
    c = a[1]*b[0]-a[0]*b[1]; d = b[0]-a[0]; return c*(2/(a[0]+b[0]) if abs(d) < 1e-9 else math.log(b[0]/a[0])/d)
def F(la, r0, V):
    A, E = (0, r0), (0, -r0); W = [A]+V+[E]; L = sum(dist(a, b) for a, b in zip(W, W[1:])); a = r0*math.log(V[0][0]/(2*r0))+r0*math.log(V[-1][0]/(2*r0))+sum(I(a, b) for a, b in zip(V, V[1:])); return la*L-a
worst = 0
for _ in range(20000):                                                     # (1)
    R = 1+0.2113*random.random(); mu = 0.56; r0 = R*(1-random.choice([0, 1e-5, 1e-4, 1e-3, 1e-2])*random.random()); tm = math.sqrt(r0*r0/mu/mu-1); b = 10**random.uniform(-4, -1.5)
    rs = sorted(b*random.random()**random.choice([.2, 1, 3]) for _ in range(random.randint(1, 5))); rs = [r for r in rs if R*math.cos(r) <= r0+tm*R*math.sin(r)]
    if not rs: continue
    V = [pt(R, r) for r in rs]; Y = pt(R, random.uniform(b, 2)); A = (0, r0); W = [A]+V+[Y]; loss = sum(dist(p, q) for p, q in zip(W, W[1:]))-dist(A, Y); worst = max(worst, loss/(2*R*b*(2+tm)))
print('(1) removal near A0: loss / bound <= %.3f' % worst)
worst = -9; mx = 0; cnt = 0
for _ in range(30000):                                                     # (2) type (A)/(B) arcs, uniform nodes of width d away from the axis
    d = random.choice([0.03, 0.015]); nd = lambda r: (math.floor(r/d)*d, math.floor(r/d)*d+d); R = 1+0.2113*random.random(); r0 = random.uniform(0.6, R); la = random.uniform(0.5, 4.5); k = random.randint(1, 8)
    rs = sorted(random.uniform(0.35, PI-0.35) for _ in range(k)); mu = 0.56; tm = math.sqrt(r0*r0/mu/mu-1)
    if R*math.cos(rs[0]) > r0+tm*R*math.sin(rs[0]) or -R*math.cos(rs[-1]) > r0+R*math.sin(rs[-1]): continue
    w = None; be = 0
    if random.random() < .5 and k >= 2:                                    # insert P where the arc stays convex
        i = random.randrange(k-1); w = random.uniform(rs[i], rs[i+1])
        if w < PI/2 or min(w-rs[i], rs[i+1]-w) < d: w = None
        else: X = R*math.cos((rs[i+1]-rs[i])/2)/math.cos(w-(rs[i+1]+rs[i])/2); be = X+(R-X)*0.5*random.random()
    ang = [(r, R) for r in rs]+([(w, be)] if w else []); ang.sort(); base = F(la, r0, [pt(x, r) for r, x in ang]); cost = 2*la*R*d*d
    lo, hi = nd(ang[0][0]); cost += 2*max(0, R*math.cos(lo)-r0)/math.sin(min(lo, PI-hi))**2*d*d/8; lo, hi = nd(ang[-1][0]); cost += 2*max(0, -R*math.cos(hi)-r0)/math.sin(min(lo, PI-hi))**2*d*d/8
    if w: s2 = math.sin(nd(w)[1])**2; cost += 4*max(0, (R-be)*abs(math.cos(nd(w)[1]))+R*d)/s2*d*d/8+2*max(0, be-r0)/s2*d*d/8
    cur = [list(a) for a in ang]; i = 0                                     # greedy: every vertex to its better end (or merge)
    while i < len(cur):
        lo, hi = nd(ang[i][0]); best = None
        for t in (lo, hi):
            t2 = t
            if i > 0 and cur[i-1][1] == R == cur[i][1]: t2 = max(t2, cur[i-1][0])
            if i+1 < len(cur) and cur[i+1][1] == R == cur[i][1]: t2 = min(t2, cur[i+1][0])
            T = [c[:] for c in cur]; T[i][0] = t2; v = F(la, r0, [pt(x, r) for r, x in T]); best = max(best, (v, t2)) if best else (v, t2)
        cur[i][0] = best[1]; i += 1
    # vertices that merged are moved once more
    for j in range(len(cur)):
        lo, hi = nd(ang[j][0]); same = [q for q in range(len(cur)) if abs(cur[q][0]-cur[j][0]) < 1e-15 and cur[q][1] == cur[j][1]]; vals = []
        for t in (lo, hi):
            T = [c[:] for c in cur]
            for q in same: T[q][0] = t
            vals.append((F(la, r0, [pt(x, r) for r, x in T]), T))
        cur = max(vals, key=lambda z: z[0])[1]
    val = F(la, r0, [pt(x, r) for r, x in cur]); cnt += 1; mx = max(mx, base-val); worst = max(worst, (base-val)/cost)
print('(2) rounding: %d arcs, largest loss %.2e, loss / bound <= %.3f' % (cnt, mx, worst))
