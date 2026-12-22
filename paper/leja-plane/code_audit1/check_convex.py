# Curated by Paata Ivanisvili
# Paper audit 1 of paper/leja-plane, test 1: Section 4 (convex arcs of turning at most pi/4).
# (a) constants; (b) Lemmas 4.2 and 4.3 on random convex arcs; (c) the strategy of Section 4.3 with exact expectations;
# (d) I_tau by dynamic programming over all switching choices, against (1.5). Evidence only.
import numpy as np, math
rng = np.random.default_rng(20261222)
eta = 2/15
print('Curated by Paata Ivanisvili')
print('e^(2 eta)-1)/sqrt2 = %.5f <= 0.217 ; 0.217 e^(e^eta) = %.5f < 0.69 ; 1/e = %.5f < 2.76 eta = %.5f'
      % ((math.exp(2*eta)-1)/math.sqrt(2), .217*math.exp(math.exp(eta)), 1/math.e, 2.76*eta))

def arc(turn, k):
    """random convex polygonal arc through 0, chord directions in an interval of length turn; returns vertices, 0 inserted"""
    d = np.sort(rng.uniform(0, turn, k)) + rng.uniform(-1.4+turn/2, 1.4-turn/2) - turn/2
    if rng.random() < .3: d = np.round(d/turn*3)/3*turn if turn > 0 else d
    l = 10**rng.uniform(-3, 1, k)
    v = np.concatenate([[0], np.cumsum(l*np.exp(1j*d))]); i = rng.integers(0, k); s = rng.random()
    p = v[i]+s*(v[i+1]-v[i]); return np.concatenate([v[:i+1], [p], v[i+1:]])-p

def pts(v, m):
    """m random points of the polygonal arc with many scales near 0"""
    t = np.concatenate([[0], np.cumsum(abs(np.diff(v)))]); i0 = np.argmin(abs(v))
    s = t[i0]+rng.choice([-1, 1], m)*10**rng.uniform(-5, 1.5, m); s = np.clip(s, t[0], t[-1])
    x = np.interp(s, t, v.real)+1j*np.interp(s, t, v.imag); return x[abs(x) > 1e-9]

bad = 0; worst = -9; worst2 = -9; n2 = n1 = 0
for _ in range(20000):
    v = arc(rng.choice([math.pi/4, math.pi/4*rng.random(), .01]), rng.integers(1, 12)); x = pts(v, 40)
    L = x[x.real < 0]; R = x[x.real > 0]
    for S in (L, R):
        if len(S) > 1:
            a, b = S[0], S[1]; m, M = min(abs(a), abs(b)), max(abs(a), abs(b))
            worst2 = max(worst2, abs(a-b)/M-1); n1 += 1
            if M <= math.exp(eta)*m: worst2 = max(worst2, abs(a-b)/m-.217)
    if len(L) and len(R):
        P = L[rng.integers(len(L))]; Q = R[rng.integers(len(R))]
        al = abs(Q)/(abs(P)+abs(Q)); be = 1-al
        for y in x:
            if (y.real > 0 and abs(y) >= math.exp(-eta)*abs(Q)) or (y.real < 0 and abs(y) >= math.exp(-eta)*abs(P)):
                if y != P and y != Q: worst = max(worst, al*math.log(abs(y-P))+be*math.log(abs(y-Q))-math.log(abs(y))); n2 += 1
print('Lemma 4.2: %d pairs, max of |x-y|/max-1 and |x-y|/|x|-0.217: %.4f <= 0 ; Lemma 4.3: %d triples, max of log(left/right) = %.2e <= 0' % (n1, worst2, n2, worst))

def strategy(x):
    """x[1..q] on the arc, x_0 = 0. Returns E log Pi, log 4 + 3.76 log T, S bound for all choices, 1+15 log(D/Delta)"""
    q = len(x)-1; r = lambda z: z.real > 0
    if not r(x[q]): x = [-z.conjugate() for z in x]
    qp = max([j for j in range(1, q) if not r(x[j])], default=0)
    X = x[q]; E = -math.log(abs(x[q])); S = 0
    for j in range(q-1, qp, -1):
        E += math.log(abs(X-x[j])/abs(x[j])) if X != x[j] else -1e18
        if abs(x[j]) < math.exp(-eta)*abs(X): X = x[j]; S += 1
    if qp == 0: return E+math.log(abs(X)), 0., S, None
    P, Q = x[qp], X; P1, Q1 = P, Q
    E += math.log(abs(Q-P)/abs(P)); S += 1
    for j in range(qp-1, 0, -1):
        al = abs(Q)/(abs(P)+abs(Q)); y = x[j]
        E += al*(math.log(abs(P-y)/abs(y)) if P != y else -1e18)+(1-al)*(math.log(abs(Q-y)/abs(y)) if Q != y else -1e18)
        if r(y) and abs(y) < math.exp(-eta)*abs(Q): Q = y; S += 1
        elif not r(y) and abs(y) < math.exp(-eta)*abs(P): P = y; S += 1
    al = abs(Q)/(abs(P)+abs(Q)); E += al*math.log(abs(P))+(1-al)*math.log(abs(Q))
    return E, math.log(4)+3.76*math.log(abs(P1)*abs(Q1)/(abs(P)*abs(Q))), S, None

def I_tau(x, tau):
    """min over all choices of tau^(-1-S) Pi by dynamic programming over the current reference point"""
    q = len(x)-1; best = {q: 0.}
    for j in range(q-1, 0, -1):
        new = {}
        for i, c in best.items():
            d = abs(x[i]-x[j]); c2 = c+(math.log(d/abs(x[j])) if d > 0 else -1e18)
            new[i] = min(new.get(i, 1e18), c2); new[j] = min(new.get(j, 1e18), c2-math.log(tau))
        best = new
    return min(c+math.log(abs(x[i])) for i, c in best.items())-math.log(abs(x[q]))-math.log(tau)

m1 = m2 = -1e9; m3 = m4 = -1e9; cnt = 0
for _ in range(4000):
    turn = rng.choice([math.pi/4, math.pi/4*rng.random()]); v = arc(turn, rng.integers(1, 10)); x = pts(v, rng.integers(2, 60))
    if len(x) < 2: continue
    # hard sequences: the points are visited with decreasing or random moduli, alternating sides
    if rng.random() < .5: x = x[np.argsort(-abs(x))][::1]
    x = [0j]+list(x); q = len(x)-1; D = max(abs(z) for z in x[1:]); De = min(abs(z) for z in x[1:q]) if q > 1 else D
    E, B, S, _ = strategy(x); LD = math.log(max(D/De, 1))
    m1 = max(m1, E-B); m2 = max(m2, S-(1+15*LD)); cnt += 1
    for tau in (1., .5, .1):
        I = I_tau(x, tau); m3 = max(m3, I-(math.log(4/tau**2)+(8+15*math.log(1/tau))*LD)); m4 = max(m4, I-(E-(1+S)*math.log(tau)))
print('Section 4.3: %d sequences; max of E log Pi - log(4 T^3.76): %.3f <= 0 ; max of S - 1 - 15 log(D/Delta): %.3f <= 0' % (cnt, m1, m2))
print('I_tau (exact minimum over all switching choices): max of log I - log of the bound (1.5): %.3f <= 0 ; log I - (E log Pi - (1+S) log tau): %.3f <= 0' % (m3, m4))

# (e) worst case of Lemma 4.3 by local search: P = -p e^{i f}, Q = q e^{i g}, x = Q + d e^{i h}, f <= g <= h <= f + turn, |x| >= |Q|
def worst_ratio(turn, it=60000):
    best = -9; par = None
    for k in range(it):
        if par is None or rng.random() < .3: p, q, d = 10**rng.uniform(-3, 3, 3); f = 0.; g, h = np.sort(rng.uniform(0, turn, 2))
        else:
            p, q, d, g, h = par; s = 10**rng.uniform(-4, 0); p, q, d = p*math.exp(s*rng.normal()), q*math.exp(s*rng.normal()), d*math.exp(s*rng.normal())
            g = min(max(g+s*rng.normal(), 0), turn); h = min(max(h+s*rng.normal(), g), turn)
        P, Q = -p+0j, q*np.exp(1j*g); x = Q+d*np.exp(1j*h)
        if abs(x) < abs(Q): continue
        al = q/(p+q); v = al*math.log(abs(x-P))+(1-al)*math.log(abs(x-Q))-math.log(abs(x))
        if v > best: best, par = v, (p, q, d, g, h)
    return best
print('local search, |x| >= |Q|: turning pi/4: max log(left/right) = %.2e <= 0 ; turning 0.27 pi: %.4f (> 0: the lemma fails, as the remark in the paper says)' % (worst_ratio(math.pi/4), worst_ratio(.27*math.pi)))
