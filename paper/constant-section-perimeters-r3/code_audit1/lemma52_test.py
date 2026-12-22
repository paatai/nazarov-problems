# Curated by Paata Ivanisvili
"""Paper audit 1 (floating point, evidence only).  Direct test of the reduction in Lemma 5.2: for random (rho0, h, M, lambda) the functional g - lambda e is
minimized over convex polygons E_1 W_1 ... W_k E_2, k <= 4, in the region R (between the lines l_-, l_+, above the chord, norm <= M) by a random local search with
free vertices, and the result is compared with min(0, min G) over the pairs alpha <= beta on the circle.  The lemma says: it is never smaller."""
import math, random
random.seed(3)
def Lam(a, b): return math.log(b/a)/(b-a) if abs(b-a) > 1e-7*(a+b) else 2/(a+b)
def val(P, r, h, lam):                                                        # g - lambda e of the polygon E_1, P, E_2 (P not empty)
    v = r*math.log(P[0][1]/h); L = math.hypot(P[0][0]-r, P[0][1]); Q = P+[(0., h)]
    for (z, y), (z2, y2) in zip(Q, Q[1:]): v += (z*y2-y*z2)*Lam(y, y2); L += math.hypot(z-z2, y-y2)
    return v-lam*(L-math.hypot(r, h))
def ok(P, r, h, M):                                                           # convex and in R
    Q = [(r, 0.)]+P+[(0., h)]
    for z, y in P:
        if z <= 0 or y <= 1e-9 or z*z+y*y > M*M or y > h*(1+z/r) or y < h*(z/r-1) or z/r+y/h < 1: return False
    for a, b in zip(Q, Q[1:]):                                                # increasing angles
        if a[0]*b[1]-a[1]*b[0] <= 0: return False
    for a, b, c in zip(Q, Q[1:], Q[2:]):
        if (b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0]) < 0: return False
    return True
worst, act, n, on = 9., 0, 0, 0
while n < 400:
    r = random.uniform(.58, 1.21); h = random.uniform(.58, 1.21)
    if r*r+h*h > math.pi**2/4: continue
    M = max(r, h)+random.choice([.005, .03, .1, .3])*random.random(); lam = random.uniform(0, 2); n += 1; N = 40
    def root(f, a, b):                                                        # f increasing, f(a) <= 0
        if f(b) <= 0: return b
        for _ in range(60): c = (a+b)/2; a, b = (c, b) if f(c) <= 0 else (a, c)
        return a
    a0 = root(lambda t: M*math.sin(t)-h*(M*math.cos(t)/r-1), 1e-9, math.pi/2); a1 = root(lambda t: M*math.sin(t)-h*(1+M*math.cos(t)/r), 1e-9, math.pi/2)
    def G(a, b):
        p, q = (M*math.cos(a), M*math.sin(a)), (M*math.cos(b), M*math.sin(b))
        return r*math.log(p[1]/h)+(p[0]*q[1]-p[1]*q[0])*Lam(p[1], q[1])+q[0]*h*Lam(q[1], h)-lam*(math.hypot(p[0]-r, p[1])+math.hypot(p[0]-q[0], p[1]-q[1])+math.hypot(q[0], q[1]-h)-math.hypot(r, h))
    g = [a0+(a1-a0)*i/N for i in range(N+1)]; best, ba, bb = min((G(a, b), a, b) for i, a in enumerate(g) for b in g[i:]); d = (a1-a0)/N
    while d > 1e-7:                                                           # refinement of the minimum of G, a0 <= alpha <= beta <= a1
        c = min((G(a, b), a, b) for a in (ba-d, ba, ba+d) for b in (bb-d, bb, bb+d) for a, b in [(min(max(a, a0), a1), min(max(b, a0), a1))] if a <= b)
        if c[0] < best-1e-15: best, ba, bb = c
        else: d /= 2
    best = min(best, 0.)
    m = 9.
    for st in range(5):
        k = random.randint(1, 4)
        for _ in range(400):
            t = sorted(random.uniform(0, math.pi/2) for _ in range(k)); P = [(s*math.cos(u), s*math.sin(u)) for u in t for s in [random.uniform(.6, 1)*M]]
            if ok(P, r, h, M): break
        else: continue
        f = val(P, r, h, lam); d = .2
        while d > 1e-5:
            imp = False
            for _ in range(60):
                i = random.randrange(k); Q = list(P)
                if random.random() < .7: Q[i] = (P[i][0]+d*random.gauss(0, 1), P[i][1]+d*random.gauss(0, 1))
                else: Q = [(z*(1+d*random.gauss(0, 1)), y*(1+d*random.gauss(0, 1))) for z, y in P]
                if ok(Q, r, h, M):
                    g = val(Q, r, h, lam)
                    if g < f: P, f, imp = Q, g, True
            if not imp: d *= .6
        m = min(m, f)
    if m < 9: worst = min(worst, m-best); act += best < -1e-3; on += m < 1e-3
print('%d random (rho0,h,M,lambda), in %d of them min G < -0.001: smallest (minimum over polygons) - min(0, min G) = %.2e' % (n, act, worst))
