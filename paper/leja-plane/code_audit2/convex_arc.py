# Curated by Paata Ivanisvili
# Paper audit 2 of leja-plane, Section 4 (convex arcs of turning at most pi/4).
#  (1) Lemma 4.2 and Lemma 4.3 on random and on extremal configurations;
#  (2) I_tau by dynamic programming against (1.5): exponent actually needed;
#  (3) the random decision rule of the proof of Theorem 2(i): law of X_j, E log Pi, S, exactly
#      as in the text, on random configurations with points on both sides of x_0.
import numpy as np, sys
rng = np.random.default_rng(20261222)
ETA = 2/15

def arc_points(nedge, scales, full=True):
    """Vertices of a random convex polygonal graph; directions in an interval of length pi/4."""
    psi0 = rng.uniform(-np.pi/2+1e-3, np.pi/4-1e-3)
    d = np.sort(rng.uniform(0, np.pi/4, nedge))
    if full: d[0], d[-1] = 0, np.pi/4
    L = np.exp(rng.uniform(-scales, scales, nedge))
    z = np.concatenate([[0], np.cumsum(L*np.exp(1j*(psi0+d)))])
    return z

def sample(q, scales):
    """q points on both sides of 0 on a random arc, distances spread over many scales."""
    nl, nr = rng.integers(1, 6), rng.integers(1, 6)
    z = arc_points(nl+nr, scales)
    base = z[nl] if rng.random() < .7 else z[nl]+rng.random()*(z[nl+1]-z[nl])
    pts = []
    while len(pts) < q:
        e = rng.integers(0, nl+nr)
        t = np.exp(rng.uniform(-scales, 0))
        p = z[e]+t*(z[e+1]-z[e]) if rng.random() < .5 else z[e+1]-t*(z[e+1]-z[e])
        if abs(p-base) > 1e-9: pts.append(p-base)
    return np.array(pts)

def lemma43(trials):
    worst2, worst3 = 0, -9
    for _ in range(trials):
        s = rng.choice([.1, 1, 4, 8])
        p = sample(12, s); r = np.abs(p)
        R, Lf = p[p.real > 0], p[p.real < 0]
        for A in (R, Lf):
            for i in range(len(A)):
                for j in range(len(A)):
                    x, y = A[i], A[j]
                    m = max(abs(x), abs(y))
                    worst3 = max(worst3, abs(x-y)/m-1)
                    if abs(x) <= abs(y) <= np.exp(ETA)*abs(x):
                        worst2 = max(worst2, abs(x-y)/abs(x))
    return worst2, worst3

def lemma44(trials):
    w = -9
    for _ in range(trials):
        s = rng.choice([.05, .3, 1, 4, 8])
        p = sample(10, s)
        R, Lf = p[p.real > 0], p[p.real < 0]
        for P in Lf:
            for Q in R:
                a = abs(Q)/(abs(P)+abs(Q)); b = 1-a
                for x in p:
                    ok = abs(x) >= np.exp(-ETA)*(abs(Q) if x.real > 0 else abs(P))
                    if ok and abs(x-P) > 0 and abs(x-Q) > 0:
                        w = max(w, a*np.log(abs(x-P))+b*np.log(abs(x-Q))-np.log(abs(x)))
    return w

def lemma44_extremal():
    """P,0,Q on one line, x behind Q seen under exactly pi/4: the critical direction."""
    w = -9
    for p in np.exp(np.linspace(-9, 3, 60)):
        for s in np.exp(np.linspace(-6, 6, 60)):
            P, Q = -p*s, p
            a = abs(Q)/(abs(P)+abs(Q)); b = 1-a
            for t in np.exp(np.linspace(-9, 9, 80)):
                x = Q+t*np.exp(1j*np.pi/4)
                w = max(w, a*np.log(abs(x-P))+b*np.log(abs(x-Q))-np.log(abs(x)))
    return w

def I_tau(x, ell):
    """log I_tau(x_0,...,x_q) by dynamic programming."""
    q = len(x)-1
    with np.errstate(divide='ignore'):
        lg = np.log(np.abs(x[:, None]-x[None, :]))
    best = np.full(q+1, np.inf); best[0] = 0
    for m in range(1, q+1):
        # sum_{l<=j<m} log|x_m-x_j|
        c = np.cumsum(lg[m, :m][::-1])[::-1]
        best[m] = np.min(best[:m]+ell+c)
    return best[q]-np.sum(lg[0, 1:])

def bound_test(trials, qs, ell):
    worst, wrel = -9, -9
    for _ in range(trials):
        q = int(rng.choice(qs)); s = rng.choice([.5, 2, 5, 8])
        p = sample(q, s)
        if rng.random() < .4: p = p[np.argsort(np.abs(p))]
        x = np.concatenate([[0], p])
        r = np.abs(p); D = r.max(); De = r[:-1].min() if q > 1 else D
        De = min(De, D)
        li = I_tau(x, ell)
        lDD = np.log(D/De)
        wrel = max(wrel, li-np.log(4)-2*ell-(8+15*ell)*lDD)
        if lDD > .5: worst = max(worst, (li-np.log(4)-2*ell)/lDD)
    return worst, wrel

def proof_rule(trials, qs):
    """E log Pi and S along the rule of the proof, with the law of X_j computed exactly."""
    out = [-9, -9, -9]
    for _ in range(trials):
        q = int(rng.choice(qs)); s = rng.choice([.5, 2, 5])
        p = sample(q, s)
        if p[-1].real < 0: p = -p.conj()
        x = np.concatenate([[0], p]); r = np.abs(x)
        D = r[1:].max(); De = min(r[1:-1].min(), D) if q > 1 else D
        left = [j for j in range(1, q) if x[j].real < 0]
        qp = max(left) if left else 0
        X = x[q]; S = 0; E = np.log(r[1:q] ** -1.).sum()-np.log(r[q])
        for j in range(q-1, qp, -1):
            E += np.log(abs(X-x[j]))
            if r[j] < np.exp(-ETA)*abs(X): X = x[j]; S += 1
        if qp == 0:
            E += np.log(abs(X)); T = 1; smax = S
            out[0] = max(out[0], E)
        else:
            P, Q = x[qp], X; P1, Q1 = P, Q
            E += np.log(abs(X-x[qp]))
            smax = S+1
            law = {0: abs(Q)/(abs(P)+abs(Q)), 1: abs(P)/(abs(P)+abs(Q))}
            for j in range(qp-1, 0, -1):
                a = abs(Q)/(abs(P)+abs(Q)); b = 1-a
                assert abs(law[0]-a) < 1e-9
                E += a*np.log(abs(P-x[j]))+b*np.log(abs(Q-x[j]))
                if x[j].real < 0:
                    if r[j] < np.exp(-ETA)*abs(P):
                        P2 = x[j]; a2 = abs(Q)/(abs(P2)+abs(Q)); assert a2 > a
                        law = {0: law[0]+law[1]*(a2-a)/b, 1: law[1]*(1-(a2-a)/b)}
                        P = P2; smax += 1
                else:
                    if r[j] < np.exp(-ETA)*abs(Q):
                        Q2 = x[j]; b2 = abs(P)/(abs(P)+abs(Q2)); assert b2 > b
                        law = {1: law[1]+law[0]*(b2-b)/a, 0: law[0]*(1-(b2-b)/a)}
                        Q = Q2; smax += 1
            a = abs(Q)/(abs(P)+abs(Q))
            E += a*np.log(abs(P))+(1-a)*np.log(abs(Q))
            T = abs(P1)*abs(Q1)/abs(P)/abs(Q)
            out[0] = max(out[0], E-np.log(4)-3.76*np.log(T))
            out[2] = max(out[2], np.log(T)-2*np.log(D/De))
        out[1] = max(out[1], smax-1-15*np.log(D/De))
    return out

if __name__ == '__main__':
    print('Lemma 4.2: max |x-y|/|x| for |x|<=|y|<=e^eta|x| (claim <= 0.217), max |x-y|/max(|x|,|y|)-1 (claim <= 0):', lemma43(4000))
    print('constants: (e^{2eta}-1)/sqrt2 = %.5f, 0.217 e^{e^eta} = %.5f, 1/e = %.6f, 2.76 eta = %.6f' % ((np.exp(2*ETA)-1)/2**.5, .217*np.exp(np.exp(ETA)), 1/np.e, 2.76*ETA))
    print('Lemma 4.3: max of log(lhs/rhs) (claim <= 0): random', lemma44(6000), ' extremal family', lemma44_extremal())
    for ell in (0, .1, 1, 3):
        w, wr = bound_test(4000, [2, 5, 20, 60, 150], ell)
        print('Theorem 2(i), log(1/tau)=%.1f: largest (log I - log(4/tau^2))/log(D/Delta) = %.3f (allowed %.1f); max of log(I/bound) = %.3f' % (ell, w, 8+15*ell, wr))
    print('Rule of the proof: max of E log Pi - log 4 - 3.76 log T, S-1-15 log(D/Delta), log T - 2 log(D/Delta) (claims <= 0):', proof_rule(20000, [2, 5, 20, 60]))
