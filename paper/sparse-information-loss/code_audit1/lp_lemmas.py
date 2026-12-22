# Curated by Paata Ivanisvili
# Random tests for the optional L^p version: (1) the inequality for sums of a_Q 1_Q; (2) the sum over cubes with
# <s>^{p-1}<w> in [t,2t); (3) admissibility and the A_p constant of the weight in part (c), dimension 1, few levels.
import random, math
random.seed(5)
D = 9
def tree(vals):                       # averages over all dyadic intervals; level k has 2^k intervals
    L = [vals]
    while len(L[-1]) > 1: L.append([(L[-1][2 * i] + L[-1][2 * i + 1]) / 2 for i in range(len(L[-1]) // 2)])
    return L[::-1]
def field(c): 
    v = [1.0]
    for _ in range(D): v = [x * f for x in v for f in (lambda e: (1 + e, 1 - e))(random.uniform(-c, c))]
    return v
def carleson(S):                      # exact Carleson constant of a set of (k,i)
    best = 0; tot = {}
    for k in range(D, -1, -1):
        for i in range(2 ** k):
            t = (2.0 ** -k if (k, i) in S else 0) + (tot[(k + 1, 2 * i)] + tot[(k + 1, 2 * i + 1)] if k < D else 0)
            tot[(k, i)] = t; best = max(best, t * 2 ** k)
    return best
w1 = w2 = 0
for trial in range(4000):
    c = random.choice([.3, .6, .9, .97]); s, w = tree(field(c)), tree(field(c)); p = random.choice([1.05, 1.2, 1.5, 1.8, 2.0])
    S = {(k, i) for k in range(D + 1) for i in range(2 ** k) if random.random() < random.choice([.2, .7, 1])}
    t = random.choice([s[k][i] ** (p - 1) * w[k][i] for (k, i) in S] or [1]); S = {(k, i) for (k, i) in S if t <= s[k][i] ** (p - 1) * w[k][i] < 2 * t}
    if not S: continue
    La = carleson(S)
    sub = {}
    def below(k, i):
        r = s[k][i] * w[k][i] * 2.0 ** -k if (k, i) in S else 0.0
        if k < D: r += below(k + 1, 2 * i) + below(k + 1, 2 * i + 1)
        sub[(k, i)] = r; return r
    below(0, 0)
    for (k, i) in S: w1 = max(w1, sub[(k, i)] / (2 * La / (p - 1) * s[k][i] * w[k][i] * 2.0 ** -k))
    for q, a, m in ((p, s, w), (p / (p - 1), w, s)):
        if q > 12: continue
        B = max(sub[(k, i)] / (a[k][i] * m[k][i] * 2.0 ** -k) for (k, i) in S)
        lhs = sum(sum(a[k][x >> (D - k)] for k in range(D + 1) if (k, x >> (D - k)) in S) ** q * m[D][x] for x in range(2 ** D)) * 2.0 ** -D
        Y = sum(a[k][i] ** q * m[k][i] * 2.0 ** -k for (k, i) in S)
        w2 = max(w2, lhs / (Y * (q * B ** (q - 1) if q <= 2 else q * ((q - 1) * B) ** (q - 1))))
print("(1) max of left/right for the two cases q<=2, q>=2:", round(w2, 4), "(must be <= 1)")
print("(2) max of left/right:", round(w1, 4), "(must be <= 1)")

def pieces(N, p, levels):             # weight of part (c), n=1, r=N, truncated after `levels` generations
    eps = 2.0 ** -(N - 1); pp = p / (p - 1); out = []
    def rec(a, l, j):
        x = 4.0 ** j
        if j == levels: out.append((a, a + l, x, eps ** p * x ** (1 - p))); return
        q = a + l / 2; h = l / 2 ** N
        out.append((q - h, q - h / 2, x, eps ** p * x ** (1 - p))); out.append((q - h / 2, q, eps ** pp * x, x ** (1 - p))); out.append((q, q + h, x, eps ** p * x ** (1 - p)))
        for i in range(1, N):
            c = l / 2 ** (N + i)
            for lo in (q - l / 2 ** i, q + l / 2 ** (i + 1)):
                for m in range(2 ** (N - 1)):
                    b = lo + m * c
                    out.append((b, b + c / 4, eps * x, eps * x ** (1 - p))); rec(b + c / 4, c / 4, j + 1); out.append((b + c / 2, b + c, eps * x, eps * x ** (1 - p)))
    rec(0.0, 1.0, 0); return eps, sorted(out)
print("(3)  N   p   max |s^(p-1)w/eps^p-1|   sup_Q <s>^(p-1)<w> (random and dyadic intervals)")
for N, p in ((4, 2.0), (4, 3.0), (4, 5.0), (5, 3.0)):
    eps, P = pieces(N, p, 2); dev = max(abs(s ** (p - 1) * w / eps ** p - 1) for _, _, s, w in P)
    e = [x[0] for x in P] + [1.0]; Ss = [0.0]; Ww = [0.0]
    for a, b, s, w in P: Ss.append(Ss[-1] + s * (b - a)); Ww.append(Ww[-1] + w * (b - a))
    best = 0; m = len(P)
    for _ in range(400000):
        i = random.randrange(m); j = min(m, i + 1 + int(2 ** random.uniform(0, math.log2(m)))); d = e[j] - e[i]
        best = max(best, ((Ss[j] - Ss[i]) / d) ** (p - 1) * (Ww[j] - Ww[i]) / d)
    print("    %2d  %.1f  %.1e                %.4f   pieces %d, s(Q0)=%.3f" % (N, p, dev, best, m, Ss[-1]))
