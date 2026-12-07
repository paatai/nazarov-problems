"""Gamma (Lemma M) route with right truncation K' = (-inf, beta') at the hostile Counterexample 2
(m = 1, V = 1 - x (x <= 0), 1 + 0.01 x (0 <= x < 10), b = delta = 0.01).  The part [beta', 10) is neutral.
val(beta') = mu([beta',10)) + mu(K') E_{pi'}[G'_s(b)^delta];  target = phi_{-1}(G(b))."""
from mpmath import mp, quad, exp, inf, mpf
mp.dps = 30
eps, R, b, d = mpf('0.01'), mpf(10), mpf('0.01'), mpf('0.01')
V2 = lambda x: (1 - x) ** -2 if x <= 0 else (1 + eps * x) ** -2
Ztot = quad(V2, [-inf, 0, R])
G = quad(V2, [b, R]) / Ztot
target = 1 / (d / G + 1 - d)
print("G(b) =", G, " target =", target)
best = None
for bp in [mpf(x) for x in ['0.02', '0.05', '0.1', '0.3', '1', '2', '3', '5', '7', '10']]:
    muK = quad(V2, [-inf, 0, bp]) / Ztot
    Zp = lambda s: exp(-s) / s + exp(-s) * (1 - exp(-eps * s * bp)) / (eps * s)
    Gs = lambda s: (exp(-s) * (exp(-eps * s * b) - exp(-eps * s * bp)) / (eps * s)) / Zp(s)
    norm = quad(lambda s: s * Zp(s), [0, 1, 10, inf])
    E = quad(lambda s: s * Zp(s) * Gs(s) ** d, [0, 1, 10, inf]) / norm
    val = (1 - muK) + muK * E
    print(f"beta'={float(bp):6.2f}: val = {mp.nstr(val, 15)}  val - target = {mp.nstr(val - target, 6)}")
