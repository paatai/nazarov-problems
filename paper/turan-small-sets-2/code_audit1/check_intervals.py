"""Paper audit 1, optional addition (rate (m|E|)^{1/2} for unions of m intervals): test of the combinatorial part of the proof.
E = union of m intervals with m|E| <= 1/16 (random, equally spaced, clustered at an end, Cantor-type, geometric, 'trap' = half of the components
clustered next to the longest gap).
Choose t0 outside E with N(K) <= 8m|K| and |E cap K| <= 8|E||K| for all intervals K containing t0 (N = number of marked components),
start with the closure of the component of the complement that contains t0, and absorb the components of E one after another
(side chosen at random, always left first, or the more expensive one).  Checked at every step:
|J_i| >= (i+1)/(16m) and |E_j| <= |J_i|;  at the end: Sigma = sum (|E_j|/|J_i|)^{1/2} <= 78 (m|E|)^{1/2}.
Compared with the choice of Remark 4.4 of the draft (start with the longest gap).  Evidence only."""
import random, math
rnd = random.Random(5)

def make(kind, m):
    y = rnd.choice((1/16, 1/40, 1/400)); x = y/m
    if kind == 'random': c = sorted(rnd.random() for _ in range(m)); w = [rnd.random()**3 for _ in range(m)]
    elif kind == 'equal': c = [(i+.5)/m for i in range(m)]; w = [1.0]*m
    elif kind == 'trap':
        h = m//2; c = [2.2/(m+2.2)+1.5*(i+1)*x/m for i in range(h)]; r = m-h; a0 = c[-1] if c else 0.
        c += [a0+(1-a0)*(i+1)/(r+1) for i in range(r)]; w = [1.0]*m
    elif kind == 'end': d = rnd.choice((.3, .05, y**(2/3), y)); c = sorted(d*rnd.random() for _ in range(m)); w = [rnd.random() for _ in range(m)]
    elif kind == 'geometric': q = rnd.uniform(.5, .95); c = sorted(q**i for i in range(m)); w = [a for a in c]
    elif kind == 'geometric2': q = rnd.uniform(.5, .95); c = sorted(.5+.5*q**i for i in range(m)); w = [1/(i+1) for i in range(m)]
    else:
        L = max(1, int(math.log2(m))); c = [0.5]
        for l in range(L): c = [z for a in c for z in (a-.5*.35**(l+1)*1.4, a+.5*.35**(l+1)*1.4)]
        c = sorted(c)[:m]; w = [1.0]*len(c)
    s = sum(w); w = [a*x/s for a in w]
    E = []
    for a, l in zip(c, w):
        lo, hi = max(0., a-l/2), min(1., a+l/2)
        if E and lo <= E[-1][1]+1e-15: E[-1] = (E[-1][0], max(hi, E[-1][1]))
        elif hi > lo: E.append((lo, hi))
    return E

def ok(t, E, m, x):
    L = [t]+[a for a, b in E if b <= t]; Rr = [t]+[b for a, b in E if a >= t]
    ce = [(a+b)/2 for a, b in E]
    for l in [t]+[c for c in ce if c <= t]:
        for r in [t]+[c for c in ce if c >= t]:
            if sum(l <= c <= r for c in ce) > 8*m*(r-l)+1e-12 and r > l: return False
            if r == l and l in ce: return False
    for l in L:
        for r in Rr:
            if sum(max(0., min(b, r)-max(a, l)) for a, b in E) > 8*x*(r-l)*(1+1e-9)+1e-15: return False
    return True

def chain(E, g, mode, m=None):        # g = index of the starting gap (gap g lies before component g)
    k = len(E); lo = E[g-1][1] if g else 0.; hi = E[g][0] if g < k else 1.
    left, right = g-1, g; S = 0.; i = 0
    while left >= 0 or right < k:
        el = E[left][1]-E[left][0] if left >= 0 else -1; er = E[right][1]-E[right][0] if right < k else -1
        side = 'L' if right >= k else 'R' if left < 0 else (rnd.choice('LR') if mode == 'random' else 'L' if mode == 'left' else ('L' if el >= er else 'R'))
        e = el if side == 'L' else er; J = hi-lo
        if m: assert J >= (i+1)/(16*m)-1e-12 and e <= J, (J, i, m, e)
        S += math.sqrt(e/J); i += 1
        if side == 'L': left -= 1; lo = E[left][1] if left >= 0 else 0.
        else: right += 1; hi = E[right][0] if right < k else 1.
    return S

best = {}
for trial in range(1500):
    kind = rnd.choice(('random', 'equal', 'end', 'geometric', 'geometric2', 'cantor', 'trap')); m = rnd.choice((1, 2, 3, 5, 8, 16, 32, 64) if kind != 'trap' else (8, 32, 64, 128))
    E = make(kind, m); m = max(m, len(E)); x = sum(b-a for a, b in E)
    if not E or m*x > 1/16+1e-12: continue
    gaps = [(E[i-1][1] if i else 0., E[i][0] if i < len(E) else 1.) for i in range(len(E)+1)]
    cand = [(i, a+(b-a)*u) for i, (a, b) in enumerate(gaps) if b > a for u in (.5, .1, .9, .3, .7)]
    rnd.shuffle(cand)
    good = next(((i, t) for i, t in cand if ok(t, E, m, x)), None)
    assert good is not None, (kind, m)
    s = max(chain(E, good[0], md, m) for md in ('random', 'left', 'worst'))
    glong = max(range(len(gaps)), key=lambda i: gaps[i][1]-gaps[i][0]); s0 = chain(E, glong, 'worst')
    r = best.setdefault((kind, m), [0., 0., 0]); r[0] = max(r[0], s/math.sqrt(m*x)); r[1] = max(r[1], s0/math.sqrt(m*x)); r[2] += 1
print('no violation; largest Sigma/(m|E|)^(1/2): good point t0', round(max(v[0] for v in best.values()), 2), '(proof: <= 78), longest gap', round(max(v[1] for v in best.values()), 2))
for key in sorted(best): print(f'{key[0]:11s} m={key[1]:3d}  t0: {best[key][0]:6.2f}   longest gap: {best[key][1]:6.2f}   ({best[key][2]} sets)')
