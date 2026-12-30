# Curated by Paata Ivanisvili
# Test of the key step in Section 9.4: for symmetric lists in the hypothesis of Theorem 1.7 and b at the right end of I = [0,1],
# sup |p(b)|/sup_E|p| over sets E of measure delta is attained by an interval. Control: lists outside of the hypothesis.
import numpy as np, sys
sys.argv = [sys.argv[0]]+sys.argv[1:]
src = open(__file__.replace('interval_is_worst', 'small_lists')).read().split("T = int(sys.argv[2])")[0]; exec(src)
rng = np.random.default_rng(11)
def worst_interval(lam, d, b=1.0):
    return max(ratio(lam, [(s, s+d)], b, M=220, it=250)[1] for s in np.linspace(0, 1-d, 13))
fam = {'(-a,-a,a,a)': lambda f: [-np.pi*f]*2+[np.pi*f]*2, '4-term progression, step 2 pi f': lambda f: [-3*np.pi*f, -np.pi*f, np.pi*f, 3*np.pi*f],
       '(-a)^3,(a)^3': lambda f: [-np.pi*f]*3+[np.pi*f]*3, '(-2a,0,2a),(-c,c)': lambda f: [-2*np.pi*f, 0, 2*np.pi*f, -np.pi*f*.6, np.pi*f*.6]}
for name, L in fam.items():
    out = []
    for inside in (True, False):
        m = 0
        for t in range(45):
            f = rng.uniform(.6, .995) if inside else rng.uniform(1.05, 1.9); d = rng.uniform(.06, .4); lam = L(f)
            if rng.random() < .5: E = sets(int(rng.integers(2, 4)), d)
            else:  # two intervals at the distance of one period 1/f, or as far as possible
                g = min(1/f, 1-d/2-1e-3); s = rng.uniform(0, 1-d/2-g); E = [(s, s+d/2), (s+g, s+g+d/2)] if g > d/2 else sets(2, d)
            if E[-1][1] > 1: E[-1] = (E[-1][0], 1.0)
            q = ratio(lam, E, 1.0, M=260, it=250)[0]/worst_interval(lam, d)
            if q > m: m, arg = q, (round(float(f), 3), round(float(d), 3), [tuple(round(float(z), 3) for z in e) for e in E])
        out.append((m, arg))
    print('%-32s inside: %.4f %s\n%-32s outside: %.4f %s' % (name, *out[0], '', *out[1]))
