"""Paper audit 1: Lemma 4.1 (window estimate) and the choice of the window in Proposition 4.3, tested with exact measures.
X is a finite union of intervals (random, few or many, Cantor-type, or a cloud near the ends of the window); everything below is
computed exactly from the end points (piecewise linear functions of sigma), with s = 0, w = 1.
Evidence only."""
import random
from fractions import Fraction as Fr
rnd = random.Random(11)

def norm(iv):
    iv = sorted((a, b) for a, b in iv if b > a); out = []
    for a, b in iv:
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return [(a, b) for a, b in out]
def meas(iv): return sum((b-a for a, b in norm(iv)), Fr(0))
def cut(iv, lo, hi): return norm([(max(a, lo), min(b, hi)) for a, b in iv])
def R(q=10**4): return Fr(rnd.randint(0, q), q)

def sample(kind):
    if kind == 'few': return [(lambda c, l: (c-l, c+l))(2*R()-1, R()/40) for _ in range(rnd.randint(1, 4))]
    if kind == 'many': return [(lambda c, l: (c-l, c+l))(2*R()-1, R()/2000) for _ in range(rnd.randint(20, 120))]
    if kind == 'ends': return [(lambda c, l: (c-l, c+l))(rnd.choice((-1, 1))*(Fr(3, 4)+R()/4), R()/3000) for _ in range(rnd.randint(2, 30))]
    iv = [(Fr(-1), Fr(1))]
    for _ in range(rnd.randint(2, 5)): iv = [p for a, b in iv for p in ((a, a+(b-a)/5), (b-(b-a)/5, b))]
    return iv

worst = [0.0, 0.0, 0.0, 1.0]; used = 0; tot = 0
for trial in range(2500):
    X = norm(sample(rnd.choice(('few', 'many', 'ends', 'cantor'))))
    n = rnd.randint(1, 4); N = rnd.randint(16*n, 60*n); eps = Fr(8*n, N)
    F = norm(cut(X, Fr(0), Fr(1))+[(-b, -a) for a, b in cut(X, Fr(-1), Fr(0))])
    xi = meas(cut(X, Fr(-1), Fr(1))); assert meas(F) <= xi
    # (i) mean number of holes with k >= 3
    mean = sum((4*Fr(N, k)*meas(cut(F, Fr(3*k, 4*N), Fr(k, N))) for k in range(3, N+1)), Fr(0))
    assert mean <= 4*N*meas(F)
    if xi: worst[0] = max(worst[0], float(mean/(4*N*meas(F)))) if meas(F) else worst[0]
    # (ii) probability of an outermost hole
    bad = norm([(max(a*Fr(N, k), Fr(3, 4)), min(b*Fr(N, k), Fr(1))) for k in range(N-8*n+3, N+1) for a, b in F])
    Xe = norm([(a-2*eps, b+2*eps) for a, b in X])
    A = meas(cut(Xe, Fr(3, 4), Fr(1)))+meas(cut(Xe, Fr(-1), Fr(-3, 4)))
    p = 4*meas(bad); assert p <= 4*A
    if A: worst[1] = max(worst[1], float(p/(4*A)))
    tot += 1
    if A <= Fr(1, 16):
        used += 1
        # (iii) a dilation without outermost holes and with at most 4+8N xi holes: exact share of good sigma
        cuts = sorted({Fr(3, 4), Fr(1)} | {c for k in range(1, N+1) for a, b in F for c in (a*Fr(N, k), b*Fr(N, k)) if Fr(3, 4) < c < 1})
        good = Fr(0)
        for u, v in zip(cuts, cuts[1:]):
            m = (u+v)/2
            J = [k for k in range(1, N+1) if any(a < m*k/N < b for a, b in F)]
            if len(J) <= 4+8*N*xi and (not J or max(J) <= N-8*n+2): good += v-u
        worst[3] = min(worst[3], float(4*good)); assert 4*good >= Fr(1, 4)
print(f'{tot} configurations, {used} of them with (4.1); no violation')
print(f'(i)   largest mean number of holes with k>=3, divided by 4N|F|: {worst[0]:.3f}  (proof: <= 1)')
print(f'(ii)  largest probability of an outermost hole / (4|X_(2 eps w) cap A_w|/w): {worst[1]:.3f}  (proof: <= 1)')
print(f'(iii) smallest share of good dilations under (4.1): {worst[3]:.3f}  (proof: >= 1/4)')
# window choice in Proposition 4.3: min over w in [1/2,1] of |Y cap A_w| <= |Y|*2/3 for Y in [-1,1], and the averaging bound
mx = 0.0
for trial in range(3000):
    Y = cut(sample(rnd.choice(('few', 'many', 'ends', 'cantor'))), Fr(-1), Fr(1))
    if not Y: continue
    Z = [(abs(a), abs(b)) if a >= 0 else (abs(b), abs(a)) if b <= 0 else None for a, b in Y]
    if None in Z: Z = [q for a, b in Y for q in ([(Fr(0), -a), (Fr(0), b)] if a < 0 < b else [(min(abs(a), abs(b)), max(abs(a), abs(b)))])]
    f = lambda w: sum((max(Fr(0), min(b, w)-max(a, Fr(3, 4)*w)) for a, b in Z), Fr(0))
    m = min(f(Fr(1, 2)+Fr(i, 400)) for i in range(201)); tY = sum((b-a for a, b in Z), Fr(0))
    mx = max(mx, float(m/tY))
print(f'window: largest min_w |Y cap A_w| / |Y| = {mx:.3f}  (proof: <= 2/3)')
