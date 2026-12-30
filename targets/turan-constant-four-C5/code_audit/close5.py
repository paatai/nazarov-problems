# Curated by Paata Ivanisvili
# Hostile audit of n129_C5, Theorem 1.1, step (c): Phi(tau) = max_{[0,a+tau]}|q_tau| / max_{F_tau}|q_tau| does not decrease while a gap of F is closed
# (lists that are NOT symmetric, S|I| = s m), and the consequence (1.4).
import sys, random, math
sys.path.insert(0, '/tmp/pylib')
from flint import arb, ctx
from capa5 import coeffs, lq, sep, rand_list
import numpy as np
ctx.prec = 2200
rnd = random.Random(int(sys.argv[1])); trials = int(sys.argv[2]); s = float(sys.argv[3])
def mx(lam, c, lo, hi, N=24, rounds=3):
    """maximum of log|q| on [lo,hi]: grid and refinement"""
    best = -9e9
    for r in range(rounds):
        x = np.linspace(lo, hi, N); v = [lq(lam, c, arb(float(u))+arb('1.3e-8')) for u in x]; j = int(np.argmax(v)); best = max(best, v[j])
        h = (hi-lo)/(N-1); lo, hi = max(lo, x[j]-h), min(hi, x[j]+h)
    return best
dec = 0; cnt = 0; w14 = -9e9; worst = 9e9
for t in range(trials):
    m = rnd.randint(1, 5); L, kind = rand_list(rnd, m, s); lam = sep(L, arb('1e-9'))
    p = sorted(rnd.random() for _ in range(4))
    if min(p[1]-p[0], p[3]-p[2], p[2]-p[1]) < .02 or p[0] < .02: continue
    (a, b1, c1, b) = p; T = [rnd.choice([rnd.uniform(a, b1), rnd.uniform(c1, b), a, b1, c1, b]) for _ in range(m)]
    prev = None; F = b1-a+b-c1
    for tau in np.linspace(0, c1-b1, 7):
        Tt = [u+tau if u <= b1 else u for u in T]; c = coeffs(lam, sep(Tt, arb('1e-9')))
        num = mx(lam, c, 0.0, a+tau); den = max(mx(lam, c, a+tau, b1+tau), mx(lam, c, c1, b)); ph = num-den
        if tau == 0: w14 = max(w14, ph-(.5*math.log(49/60)+m*math.log(4*b/F)))
        if prev is not None and prev > 1e-6:
            cnt += 1; worst = min(worst, ph-prev); dec += ph-prev < -1e-6
        prev = ph
print('s=%.2f: steps with Phi>1: %d, decreasing: %d, smallest increment %.2e; max of log|q_T|/bound in (1.4): %.4f' % (s, cnt, dec, worst, w14))
