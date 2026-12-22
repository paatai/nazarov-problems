# Curated by Paata Ivanisvili
# Hostile audit A2 of leja-complex-3 (N162), own program, evidence only.
# (A) The near-extremal real family x_0 = 0, x_j = (-r)^{j-1} (Pouchol 2026, Remark 1.1, r = 2) bent at the base point by
#     arctan(1/6), and with the corner shifted; exact I_tau.
# (B) The random switching rule of Section 4 of constructor_A2.md, implemented from the text: every inequality of the proof is
#     tested separately ((4.3), the law of the reference after each change, the cost at each step, (4.4), (4.5), the number of
#     switches, the final bound), on random and on adversarial inputs: base point at a corner / at an end point / between dense
#     corners, x_q much closer to x_0 than all nodes, nodes equal to x_q, clusters, tau in {1, 1/2, 0.01}.
#     The expectation is computed twice: from the marginal law and by enumeration of all outcomes of the random choices.
import numpy as np, itertools
np.seterr(divide='ignore')
rng = np.random.default_rng(7)
TH = np.arctan(1/6); T = 1/6; KAP = 0.2; CT = np.sqrt(1+T*T)
C2 = (np.log(4)+KAP)/KAP+T*T/(2*KAP); C3 = 3*C2+2; C0 = max(C3, np.exp(C3*(1+np.log(CT))))

def log_I(x, lt=0.0):
    q = len(x)-1
    with np.errstate(divide='ignore'): A = np.log(np.abs(x[:, None]-x[None, :]))
    cost = np.full(q+1, np.inf); cost[q] = lt
    for j in range(q-1, 0, -1):
        c = cost[j+1:]+A[j+1:, j]; cost[j+1:] = c; cost[j] = c.min()+lt
    return (cost[1:]+A[1:, 0]).min()-A[0, 1:].sum()

print("(A) x_j = (-r)^{j-1}, j = 1..q, bent; log I_tau/log(D/Delta), q = 40")
for tau in (1.0, 0.5, 0.1):
    for th, nm in ((0.0, 'straight'), (TH, 'bent at x_0'), (-TH, 'bent, other half only')):
        out = []
        for r in (1.2, 1.5, 2.0, 3.0, 1+1/tau if tau < 1 else 2.0):
            j = np.arange(40); s = (-r)**j
            z = np.where(s > 0, s, -s*np.exp(1j*(np.pi-abs(th)))).astype(complex)
            if th < 0: z = z*np.exp(1j*0.5*th)
            out.append(log_I(np.concatenate([[0], z]), np.log(1/tau))/(39*np.log(r)))
        print("  tau %.1f  %-22s r = 1.2, 1.5, 2, 3, 1+1/tau: %s" % (tau, nm, ' '.join('%.4f' % v for v in out)))
j = np.arange(40); s = (-2.0)**j
for c in (0.7, 3.0, 1e3, 1e6):          # corner at distance c from the base point, turning arctan(1/6)
    z = np.where(s < c, s, c+(s-c)*np.exp(1j*TH)); print("  corner at %.0e: exponent %.4f (straight: %.4f)" % (c, log_I(np.concatenate([[0], z]))/(39*np.log(2)), np.log2(1.5)))

# ---------------------------------------------------------------- (B)
def random_h(kind):
    """returns a convex h (piecewise linear or smooth) with h>=0=h(0), slopes in [-T,T]"""
    if kind == 'corner0':  # corner at the base point, extreme slopes
        p, q_ = T*rng.beta(.4, .4), T*rng.beta(.4, .4); return lambda t: np.where(t > 0, q_*t, -p*t)
    if kind == 'dense':
        k = 200; c = rng.uniform(-1, 1, k)*10**rng.uniform(-4, 0, k); w = rng.dirichlet(np.ones(k)*.2)*T
        # sum of w_k (positive part away from 0): slope 0 at the base point, corners everywhere
        return lambda t: (w[:, None]*np.where(c[:, None] > 0, np.maximum(t[None, :]-c[:, None], 0), np.maximum(c[:, None]-t[None, :], 0))).sum(0)
    if kind == 'far':      # flat near 0, maximal slopes far away
        c1, c2 = 10**rng.uniform(-4, 0, 2); return lambda t: T*np.maximum(t-c1, 0)+T*np.maximum(-t-c2, 0)
    if kind == 'smooth':
        d = 10**rng.uniform(-4, 0); return lambda t: T*(np.sqrt(t*t+d*d)-d)
def nodes(q, Dl):
    kind = rng.integers(6)
    d = np.exp(rng.uniform(np.log(Dl), 0, q))
    if kind == 0: d = np.sort(d)
    if kind == 1: d = np.sort(d)[::-1]
    sg = rng.choice([-1, 1], q)
    if kind == 2: d = np.maximum(Dl, 2.0**(-np.arange(q, 0, -1)*rng.uniform(.2, 1.5))); sg = (-1)**np.arange(q)
    if kind == 3: d = np.repeat(np.exp(rng.uniform(np.log(Dl), 0, q//4+1)), 4)[:q]*(1+1e-3*rng.random(q)); d = np.clip(d, Dl, 1)
    if kind == 4: sg = -np.ones(q)
    t = sg*np.clip(d, Dl, 1)
    t[-1] = rng.choice([1, -1])*np.exp(rng.uniform(np.log(Dl)*2.5, 0))
    if kind == 5 and q > 3: t[1] = t[-1] if abs(t[-1]) >= Dl else t[1]
    return t

def scheme(t, h, lt, enum=False):
    z = np.concatenate([[0], t+1j*h(t)]); t = np.concatenate([[0], t]); q = len(t)-1
    if t[q] < 0: t = -t; z = -np.conj(z)
    with np.errstate(divide='ignore'): lg = lambda v: np.log(np.abs(v))
    D = max(np.abs(z[1:])); Dl = np.abs(z[1:q]).min() if q > 1 else D; Dl = min(Dl, D); Dp = Dl/CT; LL = np.log(D/Dp)
    neg = [j for j in range(1, q) if t[j] < 0]; q1 = max(neg) if neg else 0
    X = q; S1 = 0; step1 = 0.0
    for j in range(q-1, q1, -1):
        r = lg(z[X]-z[j])-lg(z[j]); new = j if t[j] < np.exp(-KAP)*t[X] else X
        assert r <= lg(z[X])-lg(z[new])+1e-10; step1 += r; S1 += new != X; X = new
    assert step1 <= lg(z[q])-lg(z[X])+1e-9 and S1 <= LL/KAP+1e-9
    if q1 == 0:
        E = lg(z[X])-lg(z[q])+step1; assert E <= 1e-9; return z, D, Dl, LL, E, S1+1, None
    Y = [q1, X]; a, b = -t[q1], t[X]; a1, b1 = a, b; p = b/(a+b)
    paths = [((q1,), p), ((X,), 1-p)] if enum else None
    E = -lg(z[q])+step1+lg(z[X]-z[q1])-lg(z[q1]); EN = S1+p; ch = 0; s2 = 0.0
    for j in range(q1-1, 0, -1):
        al = b/(a+b); assert abs(p-al) < 1e-9
        c = al*lg(z[Y[0]]-z[j])+(1-al)*lg(z[Y[1]]-z[j])-lg(z[j]); s2 += c
        if 0 < t[j] < np.exp(-KAP)*b:
            nb = t[j]; na = a; B = C2*(np.log(b/nb)+np.log(min(a, b)/min(a, nb))); assert c <= B+1e-9
            pn = nb/(a+nb); keep = pn/al; assert 0 <= keep <= 1
            EN += (1-al)+al*(1-keep); 
            if enum: paths = [(w+(o,), pr*pp) for w, pr in paths for o, pp in (((Y[0], keep), (j, 1-keep)) if w[-1] == Y[0] else ((j, 1.0),))]
            p = al*keep; Y[1] = j; b = nb; ch += 1
        elif -np.exp(-KAP)*a < t[j] < 0:
            na = -t[j]; B = C2*(np.log(a/na)+np.log(min(a, b)/min(na, b))); assert c <= B+1e-9
            bn = na/(na+b); keep = bn/(1-al); assert 0 <= keep <= 1
            EN += al+(1-al)*(1-keep)
            if enum: paths = [(w+(o,), pr*pp) for w, pr in paths for o, pp in (((Y[1], keep), (j, 1-keep)) if w[-1] == Y[1] else ((j, 1.0),))]
            p = 1-(1-al)*keep; Y[0] = j; a = na; ch += 1
        else:
            assert c <= 1e-10, c
            if enum: paths = [(w+(w[-1],), pr) for w, pr in paths]
    al = b/(a+b); E += s2+al*lg(z[Y[0]])+(1-al)*lg(z[Y[1]])
    b44 = C2*(np.log(a1/a)+np.log(b1/b)+np.log(min(a1, b1)/min(a, b))); assert s2 <= b44+1e-8
    assert E <= np.log(CT)+al*np.log(a)+(1-al)*np.log(b)+np.log(1/a1+1/b1)+b44+1e-8
    assert EN+1 <= 2+15*LL+1e-9 and E <= C3*(1+LL)+1e-8 and ch <= (2*LL if b1 >= Dp-1e-15 else LL)/KAP+1e-9
    if enum:                                             # direct evaluation of E log Pi_N and E|N| over all outcomes
        EE = EEN = tot = 0.0
        for w, pr in paths:
            if pr == 0: continue
            refs = list(w)                              # references X_{q1-1},...,X_0
            v = -lg(z[q])+step1+lg(z[X]-z[q1])-lg(z[q1])
            for i, j in enumerate(range(q1-1, 0, -1)): v += lg(z[refs[i]]-z[j])-lg(z[j])
            v += lg(z[refs[-1]]); n = S1+(refs[0] != X)+sum(refs[i] != refs[i+1] for i in range(len(refs)-1))
            EE += pr*v; EEN += pr*n; tot += pr
        assert abs(tot-1) < 1e-9 and (EE == E or abs(EE-E) < 1e-7) and EEN <= EN+1e-9, (tot, EE, E, EEN, EN)
    return z, D, Dl, LL, E, EN+1, (a1, b1, a, b)

cnt = 0; mx = [-9, -9, -9]; two = 0; case2 = 0; enumd = 0
for trial in range(6000):
    h = random_h(['corner0', 'dense', 'far', 'smooth'][trial % 4]); q = int(np.exp(rng.uniform(np.log(1.01), np.log(150)))); Dl = 10**rng.uniform(-6, -.1)
    t = nodes(q, Dl)
    if trial % 7 == 0: t[:-1] = np.abs(t[:-1])*1.0          # base point = left end point of the arc (all nodes on one side)
    small = q <= 14
    z, D, Dlt, LL, E, EN, st = scheme(t, h, 0.0, enum=small); enumd += small and st is not None
    if st is not None: two += 1; case2 += st[1] < Dlt/CT
    for tau in (1.0, 0.5, 0.01):
        lt = np.log(1/tau); I = log_I(z, lt); L = np.log(D/Dlt)
        assert I <= EN*lt+E+1e-7, (I, EN*lt+E)
        assert I <= np.log(C0)+3*lt+(C0+15*lt)*L+1e-7
    mx = [max(mx[0], E/(1+LL)), max(mx[1], EN/(1+LL)), max(mx[2], log_I(z)/(1+L))]; cnt += 1
print("(B) %d configurations (%d with two references, %d in Case II, %d also by enumeration of all outcomes): all inequalities of the proof hold" % (cnt, two, case2, enumd))
print("    max E log Pi_N/(1+L) = %.3f, max (E|N|+1)/(1+L) = %.3f, max log I_1/(1+log(D/Delta)) = %.3f;  C_2 = %.2f, C_3 = %.1f, log C_0 = %.1f" % (mx[0], mx[1], mx[2], C2, C3, np.log(C0)))
