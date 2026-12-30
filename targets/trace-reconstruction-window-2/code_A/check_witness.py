# Curated by Paata Ivanisvili
# Sanity check (evidence only) of Lemma 5.3: cheapest (g,q) without a witness, over R = 2G/c'.
# For fixed R the pointwise minimum of g+q over W without a witness is attained at g=0 (q=T'-2R) or g=T'/2 (q=0);
# conversions are done where cheapest; the remaining g-mass needed for G = c'R/2 is placed anywhere at cost 1.
# Also a random search over piecewise-constant (g,q) with a general check of the witness condition.
import numpy as np
rng = np.random.default_rng(1)
rho, cp = 2.12, 0.7150
def mass(a,b,w): return (np.arctan(b-w)-np.arctan(a-w))/np.pi
def cheapest(Tp, w):
    muW = mass(-rho, rho, w); best = np.inf
    for R in np.linspace(0, Tp/2, 2001):
        G = cp*R/2; base = Tp-2*R
        # convert W-points from (g=0,q=base) to (g=T'/2,q=0): saves base-T'/2 of q per point, supplies T'/2 of g
        x = min(muW, 2*G/Tp) if base > Tp/2 else 0.0    # conversions only pay if base > T'/2
        gain = x*(base - Tp/2)
        tot = muW*base - gain + max(0., G - x*Tp/2)
        # alternative: use conversions even if not profitable, when g-mass is needed
        x2 = min(muW, 2*G/Tp); tot2 = muW*base - x2*(base-Tp/2) + max(0., G-x2*Tp/2)
        best = min(best, tot, tot2)
    return min(best, cp*Tp/4)
for w in [0., 1., 2.0023]:
    lo, hi = 1., 10.
    for _ in range(60):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if cheapest(mid, w) <= 1.002 else (lo, mid)
    print("centre %.4f: threshold T' = %.4f (Lemma 5.3 uses 5.79)" % (w, lo))
# random search with the exact witness condition (grid of cells on [-rho,rho] + outside)
def has_witness(g, q, muc, Gout, Tp):
    G = (g*muc).sum() + Gout; R = 2*G/cp
    ok = (2*g <= Tp) & (q <= Tp - R - np.maximum(g, R))
    return ok.any(), G
worst = np.inf; Tp = 5.79; w = 2.0023; N = 200
edges = np.linspace(-rho, rho, N+1); muc = np.array([mass(edges[i], edges[i+1], w) for i in range(N)])
for trial in range(200000):
    R = rng.uniform(0, Tp/2)
    k = rng.integers(1, 6); cuts = np.sort(rng.integers(0, N+1, size=2*k))
    g = np.zeros(N)
    for j in range(k): g[cuts[2*j]:cuts[2*j+1]] = rng.choice([Tp/2, R, rng.uniform(0, Tp/2)])
    q = np.maximum(0, Tp - R - np.maximum(g, R)) * (2*g < Tp)
    Gin = (g*muc).sum(); Gout = max(0., cp*R/2 - Gin)
    cost = ((g+q)*muc).sum() + Gout
    if cost < worst:
        w_exists, G = has_witness(g + 1e-9, q - 1e-9, muc, Gout, Tp)
        worst = cost
print("random search: smallest cost of a configuration built to have no witness at T'=5.79: %.4f (> 1.002 needed)" % worst)
