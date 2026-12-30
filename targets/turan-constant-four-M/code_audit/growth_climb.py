# Curated by Paata Ivanisvili
# Hill climbing for the extremal growth at a FIXED ratio delta: two or three clusters (points with multiplicities), E = up to 3 intervals,
# b free. Reports the best rate minus log(4/delta) and, for comparison, the value of polynomials on one end interval with the same n.
import numpy as np, sys, math
from flint import arb
from growth_test import rate
import flint
flint.ctx.prec = 3200

def build(v, k, L, n, dl):
    m = np.exp(v[:k]); m = m/m.sum()*(n-k); mult = np.floor(m).astype(int)+1; mult[np.argmax(m)] += n-mult.sum()
    fr = np.concatenate([[0], np.cumsum(np.exp(v[k:2*k-1]))])*n
    c = np.exp(v[2*k-1:2*k-1+L]); c = c/c.sum()*dl; g = np.exp(v[2*k-1+L:2*k+2*L]); g = g/g.sum()*(1-dl)
    pos = 0; E = []
    for q in range(L): pos += g[q]; E.append((arb(pos), arb(pos+c[q]))); pos += c[q]
    b = 1/(1+math.exp(-v[-1])); return fr, mult, E, b

def val(v, k, L, n, dl):
    fr, mult, E, b = build(v, k, L, n, dl)
    if min(mult) < 1 or fr[-1] > 40*n: return -9
    try: r, d = rate([arb(float(f)) for f in fr], [int(m) for m in mult], E, [arb(b), arb(0), arb(1)])
    except ZeroDivisionError: return -9
    r = [z for z in r if z == z]
    return max(r) if len(r) == 3 else -9

if __name__ == "__main__":
    seed = int(sys.argv[1]); rng = np.random.default_rng(seed); n = 30
    for dl in (0.1, 0.25, 0.5):
        ref = rate([arb(0)], [n], [(arb(0), arb(dl))], [arb(1)])[0][0]; top = (-9, None)
        for start in range(4):
            k = int(rng.integers(2, 4)); L = int(rng.integers(1, 4)); D = 2*k-1+2*L+1+1
            v = rng.normal(size=D); v[k:2*k-1] = rng.uniform(-3, 1.5, size=k-1); f = val(v, k, L, n, dl); st = 0.7
            for it in range(260):
                w = v+st*rng.normal(size=D)*(rng.random(D) < 0.5); g = val(w, k, L, n, dl)
                if g > f: v, f = w, g; st = min(1.2, st*1.3)
                else: st = max(0.02, st*0.96)
            if f > top[0]: top = (f, build(v, k, L, n, dl))
        fr, mult, E, b = top[1]
        print("delta %.2f: best rate-log(4/delta) = %.4f (polynomials on an end interval: %.4f); freq/n %s mult %s E %s b %.3f" % (dl, top[0], ref, np.round(fr/n, 3).tolist(), mult.tolist(), [(round(float(a), 3), round(float(c), 3)) for a, c in E], b), flush=True)
