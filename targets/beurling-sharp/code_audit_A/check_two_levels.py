# Curated by Paata Ivanisvili
# Hostile audit A: numerical test of Lemma 2.1 / Theorem 1 (a), (b) on products of sines with prescribed (multiple, clustered) zeros.
# f = P + e^{-L} * (worst perturbation): E_L(f) is replaced by {|P| <= 2e^{-L}} and E_s(f) by {|P| <= e^{-s}-e^{-L}} (worst case for (a)).
import numpy as np
rng = np.random.default_rng(148)
R = np.concatenate([[0.0], np.logspace(-280, np.log10(np.pi), 2500)])
def level_measures(zeros, mult, levels):
    """zeros sorted in [0,2pi), P = prod sin((x-z)/2)^m / max; returns the measure of {log|P| <= -t} for t in levels"""
    z = np.asarray(zeros); m = np.asarray(mult, float); k = len(z)
    G = np.linspace(0, 2*np.pi, 4001)
    with np.errstate(divide='ignore'):
        def logP(j, r, sgn):           # x = z_j + sgn*r, exact offsets
            d = (z[j]-z)[:, None] + sgn*r[None, :]
            return (m[:, None]*np.log(np.abs(np.sin(d/2)))).sum(0)
        top = max(((m[:, None]*np.log(np.abs(np.sin((G[None, :]-z[:, None])/2)))).sum(0)).max(), -1e300)
        out = np.zeros(len(levels))
        for j in range(k):
            for sgn in (1, -1):
                nb = z[(j+sgn) % k]; gap = (sgn*(nb-z[j])) % (2*np.pi)
                if k == 1: gap = 2*np.pi
                half = gap/2
                r = np.concatenate([R[R < half], [half]])
                v = logP(j, r, sgn)-top
                for i, t in enumerate(levels):
                    ok = v <= -t
                    # add lengths of cells with both ends inside; partial cells by interpolation in log r
                    a, b = r[:-1], r[1:]
                    both = ok[:-1] & ok[1:]
                    out[i] += (b-a)[both].sum()
                    ch = np.nonzero(ok[:-1] != ok[1:])[0]
                    for c in ch:
                        va, vb = v[c], v[c+1]
                        if a[c] == 0: root = b[c]
                        elif not np.isfinite(va) or not np.isfinite(vb): root = a[c]
                        else: root = np.exp(np.log(a[c])+(np.log(b[c])-np.log(a[c]))*(-t-va)/(vb-va))
                        out[i] += (root-a[c]) if ok[c] else (b[c]-root)
    return out
worst_a = -1e9; worst_b = 1e9; na = nb = 0; arg = None; ratio = []
for trial in range(1200):
    kind = rng.integers(4)
    if kind == 0:                      # one multiple zero + others spread
        n = int(rng.integers(1, 60)); mu = int(rng.integers(1, 2*n+1)); rest = 2*n-mu
        zs = [np.pi]+list(rng.uniform(0, 2*np.pi, min(rest, 12))); ms = [mu]+[0]*(len(zs)-1)
        for i in range(rest): ms[1+i % (len(zs)-1)] += 1
    elif kind == 1:                    # cluster of zeros
        n = int(rng.integers(2, 60)); w = 10**rng.uniform(-6, 0); q = int(rng.integers(2, 9))
        zs = list(np.pi+w*rng.uniform(-1, 1, q)); ms = [0]*q
        for i in range(2*n): ms[rng.integers(q)] += 1
        zs = [z for z, mm in zip(zs, ms) if mm]; ms = [mm for mm in ms if mm]
    elif kind == 2:                    # two scales
        n = int(rng.integers(4, 60)); w1 = 10**rng.uniform(-3, 0); w2 = w1*10**rng.uniform(-4, 0)
        zs = list(np.pi+w1*rng.uniform(-1, 1, 4))+list(np.pi+w2*rng.uniform(-1, 1, 4)); ms = [0]*8
        for i in range(2*n): ms[rng.integers(8)] += 1
        zs = [z for z, mm in zip(zs, ms) if mm]; ms = [mm for mm in ms if mm]
    else:                              # incomplete-polynomial type: high zero at pi, the rest equidistributed
        n = int(rng.integers(5, 16)); mu = int(rng.integers(1, n)); rest = 2*n-mu
        zs = [np.pi]+list(np.pi+rng.uniform(0.02, 1)+np.linspace(0, 2*np.pi-1.1, rest)); ms = [mu]+[1]*rest
    o = np.argsort(np.mod(zs, 2*np.pi)); zs = np.mod(zs, 2*np.pi)[o]; ms = np.array(ms)[o]
    keep = ms > 0; zs = zs[keep]; ms = ms[keep]
    N = int(ms.sum()//2); assert ms.sum() % 2 == 0
    for _ in range(3):
        s = 5+rng.exponential(3*N); eps = rng.choice([1.0, 0.5, 0.1]); L = s*(1+rng.exponential(4))
        if L < s+2.05: continue
        lev = [s-np.log1p(-np.exp(s-L)), L-np.log(2), s, L]
        ms_, mL_, es, eL = level_measures(zs, ms, lev)
        if mL_ < 1e-250: continue          # below the resolution of the grid (smallest offset 1e-280)
        h = min(1, eps*s/(4*N)); p = (L-1)/((1+eps)*(s+2))
        if 0 < ms_ <= h/4 and mL_ > 0:
            d = np.log(mL_)-np.log(2*h)-p*np.log(2*ms_/h); na += 1
            ratio.append((np.log(1/mL_)/np.log(1/ms_))/(L/s))
            if d > worst_a: worst_a = d; arg = (kind, N, s, L, eps, ms_, mL_)
        h1 = min(1, s/(4*N)); p1 = (L-1)/(2*(s+2))
        if p1 >= 2 and mL_ > 0:
            nb += 1; worst_b = min(worst_b, ms_/(mL_+min(mL_, h1/32)))
print("Theorem 1(a): %d admissible tests, max of log(lhs/rhs) = %.3f (must be <= 0) at" % (na, worst_a), arg)
print("   smallest ratio  [log 1/|E_L| / log 1/|E_s|] / (L/s) = %.3f" % min(ratio))
print("Theorem 1(b): %d tests, min of lhs/rhs = %.3f (must be >= 1)" % (nb, worst_b))
# the extremal family: f = cos^{2n}(x/2)
print("cos^{2n}(x/2): |E_t| = 4 arcsin(e^{-t/2n}); exponent log(|E_L|/4)/log(|E_s|/4) divided by L/s:")
for n, s, L in [(5, 60, 600), (20, 400, 4000), (100, 3000, 9000)]:
    print("   n=%d s=%d L=%d: %.4f;  p/(L/s) of Theorem 1 with eps=.1: %.4f" % (n, s, L, 1.0, (L-1)/(1.1*(s+2))/(L/s)))
