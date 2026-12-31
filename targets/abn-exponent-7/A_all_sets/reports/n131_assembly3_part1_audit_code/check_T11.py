# Curated by Paata Ivanisvili
# ASSEMBLY_3_B.md, Theorem 11. If Sigma is one interval of length W -> oo and K a very light cluster at 0, the exact content of K is pi |S n K| W X(0), X = Martin factor of the other blocks (normal derivative at 0). So the theorem claims X(0) <= C(1+e^{-c_6 Theta}(1+beta/h)).
# (i) two-sided geometric chains with relative gap t: rate alpha(t) = 1 - (growth exponent of X); the theorem needs alpha(t) >= c t.  (ii) hill climbing for the smallest (log(3(1+beta/h)) - log X(0))/Theta.
import numpy as np, math, time, sys
from martin import Martin
rng = np.random.default_rng(5)
def X0(B): return float(Martin(B).X([0.])[0])
def theta(B, h=1.):
    L = np.array([b-a for a, b in B]); beta = L.max(); n = 1
    while beta >= 2.**(n+1): n += 1
    P = sorted(B); t = []
    for k in range(1, n+1):
        big = [I for I in P if I[1]-I[0] >= 2.**k]; d = min([big[i+1][0]-big[i][1] for i in range(len(big)-1)], default=math.inf); t.append(max(1., min(d, 2.**k))/2.**k)
    tt = [min(2**((i-k)/4)*t[i] for i in range(k, n)) for k in range(n)]; k0 = max(1, math.ceil(-math.log2(min(t))-1e-12)); return sum(tt[k0-1:]), beta, n
def chain(t, n, q=2.):
    B = []; x = 1.
    for i in range(1, n+1): l = q**i; B += [(x, x+l), (-x-l, -x)]; x += l+max(1., t*l)
    return sorted(B)
for t in (1., .5, .25, .1, .05, .025):
    n1, n2 = (7, 11) if t > .06 else (8, 12); a, b = X0(chain(t, n1)), X0(chain(t, n2)); al = 1-math.log2(b/a)/(n2-n1); th, be, n = theta(chain(t, n2)); print(f'(i) t = {t}: X(0) = {a:.3f}, {b:.3f} for n = {n1}, {n2}; alpha(t) = {al:.3f}, alpha/t = {al/t:.2f}; Theta = {th:.2f}, (log(3(1+beta))-log X)/Theta = {(math.log(3*(1+be))-math.log(b))/th:.2f}', flush=True)
best = 9; arg = None; t0 = time.time(); cnt = 0
while time.time()-t0 < float(sys.argv[1]):
    m = [int(rng.integers(2, 9)) for _ in range(2)]; D = [[(float(np.exp(rng.uniform(0, 6))), float(1+np.exp(rng.uniform(-3, 5)))) for _ in range(k)] for k in m]; cur = -1
    def build(D):
        B = []
        for sg, d in zip((1, -1), D):
            x = 1.
            for j, (l, g) in enumerate(d): B.append((x, x+l) if sg > 0 else (-x-l, -x)); x += l+g
        return sorted(B)
    def val(D):
        B = build(D); th, be, n = theta(B)
        if th < 1.5 or be > 3000: return 99
        return (math.log(3*(1+be))-math.log(X0(B)))/th
    cur = val(D); h = .5
    for it in range(80):
        E = [[(max(1., l*float(np.exp(h*rng.normal()))), 1+max(1e-3, (g-1)*float(np.exp(h*rng.normal())))) for l, g in d] for d in D]
        for d in E: d.sort(key=lambda z: z[0]) if rng.random() < .3 else None
        v = val(E); cnt += 1
        if v < cur: cur, D = v, E
        else: h = max(.05, h*.96)
    if cur < best: best = cur; arg = build(D); print(f'(ii) {cnt} sets: smallest (log(3(1+beta))-log X)/Theta = {best:.3f}, Theta, beta, n = {theta(arg)}, X = {X0(arg):.3f}', flush=True)
