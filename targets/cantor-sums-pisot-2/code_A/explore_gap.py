# Curated by Paata Ivanisvili
#
# Exploration (floating point; NOT a proof): does (G + H) mod 1 miss an interval?
# theta: quadratic Pisot root of x^2 - A x - B with conjugate theta' in (-1, 0) or (0,1);
# multiplier c = gamma / P'(theta), gamma = theta^k (units) or small elements of Z[theta];
# g_n = c theta^n (n < 0),  g_n = -c' theta'^n (n >= 0);  G = {sum_n w_n g_n : w in {0,1}^Z}.
# H = {sum_{m>=1} w_m q^{-m}}  (or -H).
# Level-L outer approximation: G is contained in the union over w in {0,1}^{[-L, L-1]} of
# [S(w) + tail_min, S(w) + tail_max].
# Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 explore_gap.py A B q
import sys, math, itertools

A = int(sys.argv[1]); B = int(sys.argv[2]); q = int(sys.argv[3])
disc = A * A + 4 * B
th = (A + math.sqrt(disc)) / 2
thp = (A - math.sqrt(disc)) / 2
Pd = 2 * th - A; Pdp = 2 * thp - A

def merge(iv):
    iv.sort()
    out = []
    for a, b in iv:
        if out and a <= out[-1][1]:
            if b > out[-1][1]:
                out[-1][1] = b
        else:
            out.append([a, b])
    return out

def G_union(c, cp, L):
    g = {}
    for n in range(-L, L):
        g[n] = c * th ** n if n < 0 else -cp * thp ** n
    tmin = 0.0; tmax = 0.0
    # tails: n < -L (c th^n) and n >= L (-c' thp^n)
    t_neg = c * th ** (-L) / (th - 1)       # sum_{n<-L} c th^n = c th^{-L-1}/(1-1/th)
    if t_neg >= 0: tmax += t_neg
    else: tmin += t_neg
    for n in range(L, L + 200):
        v = -cp * thp ** n
        if v > 0: tmax += v
        else: tmin += v
    sums = [0.0]
    for n in range(-L, L):
        sums = sums + [s + g[n] for s in sums]
    return merge([[s + tmin, s + tmax] for s in sums])

def H_union(M, sign):
    pts = [0.0]
    for m in range(1, M + 1):
        pts = pts + [p + q ** (-m) for p in pts]
    w = q ** (-M) / (q - 1)
    iv = [[p, p + w] for p in pts]
    if sign < 0:
        iv = [[-b, -a] for a, b in iv]
    return merge(iv)

def sum_mod1(G, H):
    iv = []
    for a, b in G:
        for c, d in H:
            lo, hi = a + c, b + d
            if hi - lo >= 1:
                return [[0.0, 1.0]]
            lo0 = lo - math.floor(lo); hi0 = lo0 + (hi - lo)
            if hi0 <= 1:
                iv.append([lo0, hi0])
            else:
                iv.append([lo0, 1.0]); iv.append([0.0, hi0 - 1])
    return merge(iv)

def gaps(U):
    out = []
    prev = 0.0
    for a, b in U:
        if a > prev + 1e-12:
            out.append((prev, a))
        prev = max(prev, b)
    if prev < 1 - 1e-12:
        out.append((prev, 1.0))
    # merge wrap
    return out

print("theta=%.6f theta'=%.6f q=%d" % (th, thp, q))
for k in range(-2, 4):
    for gam_name, gam, gamp in [("theta^%d" % k, th ** k, thp ** k)]:
        c = gam / Pd; cp = gamp / Pdp
        for sign in (1, -1):
            for L, M in [(4, 6), (6, 9), (8, 11)]:
                G = G_union(c, cp, L)
                H = H_union(M, sign)
                U = sum_mod1(G, H)
                gp = gaps(U)
                tot = sum(b - a for a, b in gp)
                big = max([b - a for a, b in gp], default=0)
                print("%s sign=%+d L=%d M=%d: |G|=%d |H|=%d uncovered total=%.5f largest=%.5f %s" %
                      (gam_name, sign, L, M, len(G), len(H), tot, big,
                       ("e.g. (%.5f,%.5f)" % max(gp, key=lambda x: x[1]-x[0])) if gp else ""), flush=True)
