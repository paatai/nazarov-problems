# Curated by Paata Ivanisvili
# Sanity check of Lemma 10 with kap = 0 and f = u_S: S = (-1/2,b) u pieces, |S cap (0,oo)| = l_R near 1/2. Is there a cut p with
# I_R(p,l_L) = int_p^oo (u_S* - T)(x) P_{(-l_L,p)}(0,x) dx <= 0 ?  Reports max over S of min over p of I_R/h_R.
import numpy as np, importlib.util, sys
spec = importlib.util.spec_from_file_location('u1m', __file__.replace('lemma10.py', 'u1.py'))
src = open(__file__.replace('lemma10.py', 'u1.py')).read().split("def rhs")[0]
exec(src)
rng = np.random.default_rng(7)
def test(iv):
    lL = 0.5; lR = sum(b-a for a, b in iv)-0.5; u = solve(iv, 40); X = []; V = []
    for k in range(len(iv)):
        x, v = u(k, 600); X += list(x); V += list(v)
    o = np.argsort(X); X = np.array(X)[o]; V = np.array(V)[o]
    keep = X > 0.02; X = X[keep]; V = V[keep]
    hR = sum(max(0, b-max(a, lR)) for a, b in iv)
    star = np.maximum.accumulate(V[::-1])[::-1]; end = iv[-1][1]
    best = 1e9
    ps = [a for a, b in iv[1:]]+[b for a, b in iv]+list(lR-hR*10**np.linspace(-1, 2.5, 40))+list(np.linspace(0.05, lR, 30))
    for p in ps:
        if not (0.03 < p <= lR): continue
        s = np.linspace(0, 1, 6001)[1:]; x = p+(end-p)*s**2; w = 2*(end-p)*s/6000        # x-p = (end-p)s^2
        f = np.interp(x, X, star, right=0); T = np.sqrt(np.maximum(0, (lR-x)*(x+lL)))
        P = np.sqrt(p*lL/((x-p)*(x+lL)))/(np.pi*x); best = min(best, np.sum((f-T)*P*w))
    return best/hR
worst = -1e9; cnt = 0
for t in range(600):
    tot = 10**rng.uniform(-3, -1.3); n = rng.integers(1, 5)                 # total size of the irregular part
    holes = rng.dirichlet(np.ones(n))*tot*10**rng.uniform(-3, 0.5); ps = rng.dirichlet(np.ones(n+1))*tot
    b = 0.5-ps.sum(); x = b; iv = [(-0.5, b)]
    if t % 3 == 0:                                                            # a tiny hole in the bulk
        z = rng.uniform(0.1, 0.45); s = 10**rng.uniform(-8, -3); iv = [(-0.5, z), (z+s, 0.5+s)]
    else:
        for i in range(n): x += holes[i]; iv.append((x, x+ps[i])); x += ps[i]
    r = test(iv); cnt += 1; worst = max(worst, r)
print('sets tested', cnt, ' max over S of min_p I_R/h_R =', worst)
