"""Third reading of N234 (viii): exact check of the counting steps of the proof on the sheet for random unions of intervals.
s uniform on [1/2,1]; x_k^{+-} = t0 +- s r k/N. All probabilities are exact measures of unions of intervals (floating point)."""
import random, math
random.seed(234)
def meas(iv):
    iv = sorted((a, b) for a, b in iv if b > a); tot = 0; cur = None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur: tot += cur[1]-cur[0]
            cur = [a, b]
        else: cur[1] = max(cur[1], b)
    return tot + (cur[1]-cur[0] if cur else 0)
def sset(E, t0, c, sign, lo=.5, hi=1.):            # {s in [lo,hi]: t0+sign*s*c in E}
    out = []
    for a, b in E:
        u, v = sorted((sign*(a-t0)/c, sign*(b-t0)/c)); u, v = max(u, lo), min(v, hi)
        if v > u: out.append((u, v))
    return out
def randE(kind, m, x):
    if kind == 'random':
        L = [random.random() for _ in range(m)]; S = sum(L); L = [x*l/S for l in L]
        p = [random.random() for _ in range(m)]
    elif kind == 'equal': L = [x/m]*m; p = [(i+.5)/m for i in range(m)]
    else: L = [x/m]*m; p = [min(.999, .5+random.gauss(0, .1)) for _ in range(m)]
    E = sorted((max(0, a), min(1, a+l)) for a, l in zip(p, L)); return E
w1 = w2 = w3 = 0; n2 = 0; cnt = 0
for it in range(3000):
    n = random.choice([1, 2, 3, 5, 8]); m = random.choice([1, 2, 5, 20, 100]); x = 10**random.uniform(-4, -1)
    E = randE(random.choice(['random', 'equal', 'cluster']), m, x); mE = meas(E)
    if mE <= 0: continue
    r = 10**random.uniform(-1.5, math.log10(.25)); t0 = random.uniform(r, 1-r); N = 16*n*random.choice([1, 2, 5, 12]); k0 = N-8*n+2
    mean = sum(2*meas(sset(E, t0, r*k/N, 1)+sset(E, t0, r*k/N, -1)) for k in range(1, k0+1))
    w1 = max(w1, mean/(2*(1+math.log(2))*N*mE/r)); cnt += 1
    # outermost points, part (a): probability of an outer hole against 2|N_delta(E)|/r for each sign
    d = 16*n*r/N; Nd = meas([(a-d, b+d) for a, b in E])
    for sg in (1, -1):
        p = 2*meas([iv for k in range(k0+1, N+1) for iv in sset(E, t0, r*k/N, sg)]); w2 = max(w2, p/(2*Nd/r))
    # part (b): mean of |E cap L_s^+| against 2 l |E|/r
    l = 8*n*r/N; K = 400; mm = sum(meas([(max(a, t0+s*r-l), min(b, t0+s*r)) for a, b in E]) for s in [.5+.5*(i+.5)/K for i in range(K)])/K
    w3 = max(w3, mm/(2*l*mE/r))
print(cnt, 'configurations')
print('mean number of holes / bound 2(1+log 2)N|E|/r        : at most %.3f' % w1)
print('probability of an outer hole / bound 2|N_delta(E)|/r : at most %.3f' % w2)
print('mean of |E cap L_s^+| / bound 2 l|E|/r               : at most %.3f' % w3)
