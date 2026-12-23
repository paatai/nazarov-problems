# Curated by Paata Ivanisvili
# Recorder's check of the form of the Key Lemma proved in blind_reconstruction_A2.md (turning <= pi/4, weights |Q|/(|P|+|Q|) and
# |P|/(|P|+|Q|), lambda = 2/15, bound 4 tau^{-2} (D/Delta)^{7.52+15 log(1/tau)}).  Own program, evidence only.
# (1) Lemma 2 there: max of log(|x-P|^alpha |x-Q|^beta/|x|)/scale on extreme and random convex configurations; also the two steps
#     |x-P|^a|x-Q|^b <= |x-Z| <= |x| separately, and turning slightly above pi/4 (the inequality has to fail there).
# (2) The switching rule of Section 2 there, implemented from the text; every displayed inequality is asserted; E is also computed
#     by enumeration for short sequences; exact I_tau <= (2.5).
import numpy as np
np.seterr(divide='ignore', invalid='ignore')
rng = np.random.default_rng(11); LAM = 2/15
def lemma2(theta, N=1000000):
    """angles psi_P <= psi_Q <= psi (chords P0, 0Q, Qx) in an interval of length theta, extreme values with positive probability"""
    a = rng.random((3, N)); e = rng.random((3, N)); a = np.where(e < .2, 0, np.where(e > .8, 1, a)); a = np.sort(a, axis=0)*theta
    p, q, d = 10**rng.uniform(-5, 5, N), 10**rng.uniform(-3, 3, N), 10**rng.uniform(-6, 6, N)
    P, Q = -p*np.exp(1j*a[0]), q*np.exp(1j*a[1]); x = Q+d*np.exp(1j*a[2]); al, be = q/(p+q), p/(p+q); Z = al*P+be*Q
    L = al*np.log(np.abs(1-P/x))+be*np.log(np.abs(1-Q/x)); s = np.minimum(p*q, q*np.abs(x))/np.abs(x)**2; ok = s > 1e-9
    r = L[ok]/s[ok]; k = np.argmax(r)
    st1 = (al*np.log(np.abs(x-P))+be*np.log(np.abs(x-Q))-np.log(np.abs(x-Z)))[ok].max(); st2 = (np.abs(x-Z)/np.abs(x)-1)[ok].max()
    # x between 0 and Q with |x| >= e^{-lambda}|Q| : chords 0x, xQ
    f = np.exp(-LAM*rng.random(N)); th = np.sort(rng.random((3, N))*theta, axis=0); X = np.exp(1j*th[1])
    lo = np.zeros(N); hi = np.ones(N)
    for _ in range(60):                      # |X + u e^{i psi}| = 1/f
        u = (lo+hi)/2; big = np.abs(X+u*np.exp(1j*th[2])) > 1/f; hi = np.where(big, u, hi); lo = np.where(big, lo, u)
    Q2 = X+lo*np.exp(1j*th[2]); P2 = -p*np.exp(1j*th[0]); aq = np.abs(Q2); al2, be2 = aq/(p+aq), p/(p+aq)
    c1 = ((al2*np.log(np.abs(X-P2))+be2*np.log(np.abs(X-Q2)))/be2).max()
    return r[k], st1, st2, c1
print("(1) theta/pi | max L/scale (x beyond Q) | step (i) | step (ii) | x between 0 and Q: max L/beta")
for th in (0, np.arctan(1/6)/np.pi, .125, .2, .25, .26, .3):
    print("    %.4f    %+.4f   %+.1e   %+.1e   %+.4f" % ((th,)+lemma2(th*np.pi)), flush=True)

def log_I(x, lt):
    q = len(x)-1; A = np.log(np.abs(x[:, None]-x[None, :])); cost = np.full(q+1, np.inf); cost[q] = lt
    for j in range(q-1, 0, -1):
        c = cost[j+1:]+A[j+1:, j]; cost[j+1:] = c; cost[j] = c.min()+lt
    return (cost[1:]+A[1:, 0]).min()-A[0, 1:].sum()
def arc(theta):
    """polygonal convex arc through 0, slopes angles in an interval of length theta"""
    k = rng.integers(1, 40); ang = np.sort(np.where(rng.random(k+1) < .4, rng.choice([0., 1.], k+1), rng.random(k+1)))*theta
    c = np.sort(rng.choice([-1, 1], k)*10**rng.uniform(-6, 0, k)); i0 = np.searchsorted(c, 0)
    def z(s):                                # s = signed arc length from 0
        out = np.zeros(len(s), complex)
        for n, t in enumerate(s):
            if t >= 0: b = np.concatenate([[0], c[i0:][c[i0:] < t], [t]]); out[n] = (np.diff(b)*np.exp(1j*ang[i0:i0+len(b)-1])).sum()
            else: b = np.concatenate([[0], c[:i0][c[:i0] > t][::-1], [t]]); out[n] = (np.diff(b)*np.exp(1j*ang[i0::-1][:len(b)-1])).sum()
        return out
    return z
def run(z, tau, enum):
    q = len(z)-1; r = np.abs(z); D = r[1:].max(); Dl = r[1:q].min() if q > 1 else D; lg = lambda v: np.log(np.abs(v)); LL = np.log(D/Dl)
    neg = [j for j in range(1, q) if z[j].real < 0]; q1 = max(neg) if neg else 0; X = q; s1 = 0; S = 0.0
    for j in range(q-1, q1, -1):
        c = lg(z[X]-z[j])-lg(z[j]); new = j if r[j] < np.exp(-LAM)*r[X] else X; assert c <= np.log(r[X]/r[new])+1e-9; S += c; s1 += new != X; X = new
    if q1 == 0: assert S+np.log(r[X]/r[q]) <= 1e-9 and s1 <= 7.5*LL+1e-9; return
    P, Q = q1, X; P1, Q1 = P, Q; al = r[Q]/(r[P]+r[Q]); E = 0.0; l = 1; paths = [((P,), al), ((Q,), 1-al)] if enum else None
    for j in range(q1-1, 0, -1):
        e = al*lg(z[P]-z[j])+(1-al)*lg(z[Q]-z[j])-lg(z[j]); left = z[j].real < 0; R = P if left else Q
        if r[j] >= np.exp(-LAM)*r[R]:
            assert e <= 1e-9, e; paths = [(w+(w[-1],), p) for w, p in paths] if enum else None
        else:
            assert e <= 3.76*np.log(r[R]/r[j])+1e-9; oP, oQ = P, Q
            if left: P = j
            else: Q = j
            a2 = r[Q]/(r[P]+r[Q]); l += 1; pr = (a2-al)/(1-al) if left else (al-a2)/al; assert 0 <= pr <= 1; other = oQ if left else oP
            if enum: paths = [(w+(o,), p*pp) for w, p in paths for o, pp in (((j, pr), (other, 1-pr)) if w[-1] == other else ((j, 1.0),))]
            al = a2
        E += e
    T = r[P1]*r[Q1]/(r[P]*r[Q]); assert E <= 3.76*np.log(T)+1e-8
    E += al*np.log(r[P])+(1-al)*np.log(r[Q]); mu = min(r[P1], r[Q1]); assert E <= np.log(2*mu)+3.76*np.log(T)+1e-8 and np.log(T) <= 2*LL+1e-9 and s1+l-1 <= 15*LL+1e-9
    tot = E-np.log(r[q])+S+lg(z[Q1]-z[P1])-np.log(r[P1]); assert tot <= np.log(4)+7.52*LL+1e-8
    if enum:
        v = sum(p*(sum(lg(z[w[i]]-z[j])-lg(z[j]) for i, j in enumerate(range(q1-1, 0, -1)))+np.log(r[w[-1]])) for w, p in paths if p > 0)
        assert abs(sum(p for _, p in paths)-1) < 1e-9 and (v == E or abs(v-E) < 1e-7)      # both are -inf if nodes coincide with a reference
n = two = en = 0; worst = -9
for tr in range(5000):
    q = int(np.exp(rng.uniform(np.log(1.01), np.log(120)))); Dl = 10**rng.uniform(-5, -.05); g = arc(np.pi/4 if tr % 2 else rng.uniform(0, np.pi/4))
    d = np.exp(rng.uniform(np.log(Dl), 0, q)); k = tr % 5; d = np.sort(d) if k == 1 else np.sort(d)[::-1] if k == 2 else d
    if k == 3: d = np.maximum(Dl, 2.0**(-np.arange(q, 0, -1)*rng.uniform(.1, 1.5)))
    sg = (-1.)**np.arange(q) if k == 3 else rng.choice([-1., 1.], q); d[-1] = np.exp(rng.uniform(3*np.log(Dl), 0)); z = np.concatenate([[0], g(sg*d)])
    if z[-1].real < 0: z = -np.conj(z)
    if q > 1 and np.abs(z[1:q]).min() > 2: continue
    enum = q <= 13; run(z, 1.0, enum); n += 1; r = np.abs(z); DD = r[1:].max(); dl = min(DD, r[1:q].min()) if q > 1 else DD
    for tau in (1., .5, .05):
        lt = -np.log(tau); I = log_I(z, lt); assert I <= np.log(4)+2*lt+(7.52+15*lt)*np.log(DD/dl)+1e-8
    worst = max(worst, log_I(z, 0.)/(1+np.log(DD/dl)))
print("(2) %d configurations on polygonal convex arcs of turning up to pi/4: no violated inequality; max log I_1/(1+log(D/Delta)) = %.3f" % (n, worst))
