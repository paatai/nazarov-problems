# Curated by Paata Ivanisvili
"""End-to-end test of Lemmas 5.2-5.5 on real spherical harmonics.

For f_1 = u: near-critical saddles T, discs of radius h, tracing of the arcs of {u=0} outside the discs
(pairing of the ends), private saddles.  For independent f_2 = v: N(alpha u + delta v) is counted by an
independent method (Morse theory, exact critical points) and compared with
   c_u + number of cycles of the graph (pairing + signs of the critical values c_p(1)).
The additive formula of Lemma 5.4 is checked for all (or many) symmetric sign vectors.
"""
import sys, time, itertools
import numpy as np
from scipy.spatial import cKDTree
from sph import move
from charts import Atlas, Fast

ANG = np.array([np.pi / 4, 3 * np.pi / 4, -3 * np.pi / 4, -np.pi / 4])


def axes(cr, i):
    """orthonormal frame at the saddles i, first axis = direction of the positive eigenvalue of the Hessian"""
    a, b, c = cr['a'][i], cr['b'][i], cr['c'][i]
    th = 0.5 * np.arctan2(2 * b, a - c)
    d1 = np.cos(th)[:, None] * cr['e1'][i] + np.sin(th)[:, None] * cr['e2'][i]
    d2 = -np.sin(th)[:, None] * cr['e1'][i] + np.cos(th)[:, None] * cr['e2'][i]
    m = np.hypot((a - c) / 2, b)
    return d1, d2, m


def ends(Q, x, d1, d2, h, K=360):
    """angles of the zeros of f on the circle |y|=h around each point; None if not exactly 4, one near each angle"""
    nu = Q.S.nu
    th = np.linspace(-np.pi, np.pi, K + 1)
    out = []
    for p, e, g in zip(x, d1, d2):
        f = lambda t: Q.ev(move(np.repeat(p[None], len(t), 0), h * (np.cos(t)[:, None] * e + np.sin(t)[:, None] * g), nu))
        w = f(th)
        i = np.nonzero(w[:-1] * w[1:] < 0)[0]
        if len(i) != 4:
            out.append(None); continue
        lo, hi = th[i].copy(), th[i + 1].copy(); wl = w[i]
        for _ in range(40):
            mid = (lo + hi) / 2; wm = f(mid)
            s = wm * wl > 0
            lo = np.where(s, mid, lo); hi = np.where(s, hi, mid)
        t = (lo + hi) / 2
        lab = np.array([np.argmin(np.abs(np.angle(np.exp(1j * (a - t))))) for a in ANG])
        out.append(t[lab] if len(set(lab)) == 4 else None)
    return out


def trace(Q, X, d1, d2, h, EN, maxit=400000):
    """follow {f=0} from every end outwards until a disc is entered; returns the pairing and lengths"""
    nu = Q.S.nu
    k = len(X)
    P = np.repeat(np.arange(k), 4); J = np.tile(np.arange(4), k)
    t = np.array([EN[p][j] for p, j in zip(P, J)])
    rad = np.cos(t)[:, None] * d1[P] + np.sin(t)[:, None] * d2[P]
    x = move(X[P], h * rad, nu)
    v, G = Q.ev(x, 1)
    tau = np.cross(x, G)
    # outward direction: derivative of the distance to the centre
    away = x - X[P]
    s = np.sign(np.sum(tau * away, 1))
    tree = cKDTree(X)
    act = np.arange(4 * k); left = np.zeros(4 * k, bool); length = np.zeros(4 * k)
    target = np.full((4 * k, 2), -1)
    chord = lambda r: 2 * np.sin(r / nu / 2)
    def fieldv(y, sg):
        v, G = Q.ev(y, 1)
        r = np.linalg.norm(G, axis=1)
        return sg[:, None] * np.cross(y, G) / r[:, None], r
    for it in range(maxit):
        if len(act) == 0:
            break
        y = x[act]; sg = s[act]
        T1, r = fieldv(y, sg)
        ds = np.clip(0.3 * r, 0.003, 0.1)
        T2, _ = fieldv(move(y, T1 * (ds / 2)[:, None], nu), sg)
        T2 = T2 - np.sum(T2 * y, 1)[:, None] * y
        z = move(y, T2 * ds[:, None], nu)
        for _ in range(2):
            v, G = Q.ev(z, 1)
            z = move(z, -(v / np.sum(G * G, 1))[:, None] * G, nu)
        x[act] = z; length[act] += ds
        d, j = tree.query(z)
        inside = d < chord(h)
        own = j == P[act]
        lf = left[act] | ~inside
        hit = inside & left[act]
        left[act] = lf
        for q in np.nonzero(hit)[0]:
            i = act[q]; p = j[q]
            w = z[q] - X[p]
            ang = np.arctan2(w @ d2[p], w @ d1[p])
            e = int(np.argmin(np.abs(np.angle(np.exp(1j * (EN[p] - ang))))))
            target[i] = (p, e)
        act = act[~hit]
    return P, J, target, length


def cycles(pair, b):
    """pair: involution on 4k ends; b: signs; number of cycles"""
    k = len(b)
    n = 4 * k
    ins = np.empty(n, int)
    for p in range(k):
        q = 4 * p
        if b[p] > 0:
            ins[q], ins[q + 1], ins[q + 2], ins[q + 3] = q + 1, q, q + 3, q + 2
        else:
            ins[q], ins[q + 3], ins[q + 1], ins[q + 2] = q + 3, q, q + 2, q + 1
    seen = np.zeros(n, bool); c = 0
    for i in range(n):
        if not seen[i]:
            c += 1; j = i
            while not seen[j]:
                seen[j] = True; j = pair[j]
                seen[j] = True; j = ins[j]
    return c


def setup(At, z, eps, h):
    Q = Fast(At, z)
    N, ok, d = Q.count(detail=True)
    cr = d['crit']
    i = np.nonzero((cr['typ'] == 0) & (np.abs(cr['v']) <= eps))[0]
    X = cr['x'][i]
    # order: pairs p, -p
    t = cKDTree(X); _, anti = t.query(-X)
    d1, d2, m = axes(cr, i)
    EN = ends(Q, X, d1, d2, h)
    if any(e is None for e in EN):
        return dict(ok=False, why='ends', N=N)
    if len(X) > 1:
        dd = t.query(X, k=2)[0][:, 1]
        if dd.min() * At.S.nu < 2.2 * h:
            return dict(ok=False, why='close', N=N)
    P, J, T, le = trace(Q, X, d1, d2, h, EN)
    pair = 4 * T[:, 0] + T[:, 1]
    inv = bool((pair[pair] == np.arange(len(pair))).all())
    par = bool(((J + T[:, 1]) % 2 == 1)[T[:, 0] == P].all())
    return dict(ok=ok and inv, Q=Q, N=N, X=X, anti=anti, v=cr['v'][i], m=m, d1=d1, d2=d2, pair=pair, P=P, J=J, T=T,
                len=le, inv=inv, par=par, crit=cr)


def private(D):
    """dict p -> list of (i,j) ends joined by an arc, beta"""
    out = {}
    for e, (p, j, t) in enumerate(zip(D['P'], D['J'], D['T'])):
        if t[0] == p and j < t[1]:
            pr = (j, t[1])
            beta = 1 if pr in ((0, 1), (2, 3)) else -1
            out.setdefault(p, []).append((pr, beta, D['len'][e]))
    return out


def main(n, eps, nu1, nu2, seed, h=0.45, fac=3.5):
    rng = np.random.default_rng(seed)
    At = Atlas(n)
    sig = (-1) ** n
    delta = eps / fac; alpha = np.sqrt(1 - delta ** 2)
    good = bad = skipped = 0; changes = []
    npriv = nT = 0; addok = True; signok = True
    t0 = time.time()
    a = 0
    while a < nu1:
        z = At.S.random(rng)
        D = setup(At, z, eps, h)
        if not D['ok']:
            print("  f_1 not used:", D.get('why', 'inv/ok'), flush=True)
            a += 1; continue
        a += 1
        X, anti = D['X'], D['anti']; k = len(X)
        pv = private(D); npriv += len(pv); nT += k
        base = np.sign(D['v']).astype(int)
        cu = D['N'] - cycles(D['pair'], base)
        # Lemma 5.4 on symmetric sign vectors
        reps = [i for i in range(k) if i < anti[i]]
        assert all((base[anti] == sig * base))
        I = [i for i in reps if i in pv]
        beta = {i: pv[i][0][1] for i in pv}
        symbeta = all(any(pv[anti[i]][q][1] == sig * beta[i] for q in range(len(pv[anti[i]]))) for i in I)
        vals = {}
        allb = itertools.product((1, -1), repeat=len(reps)) if len(reps) <= 11 else (tuple(rng.choice((1, -1), len(reps))) for _ in range(3000))
        cnt = 0
        for bb in allb:
            b = np.zeros(k, int)
            for i, s in zip(reps, bb):
                b[i] = s; b[anti[i]] = sig * s
            c = cycles(D['pair'], b) - 2 * sum(b[i] == beta[i] for i in I)
            key = tuple(s for i, s in zip(reps, bb) if i not in pv)
            if vals.setdefault(key, c) != c:
                addok = False
            cnt += 1
        # one flip changes the count by at most one (per saddle)
        s0 = "f_1 #%d: N=%d, #T=%d (pairs %d), private pairs %d, c_u=%d, parity rule %s, beta(-p) rule %s, sign vectors %d, additive %s" % (
            a, D['N'], k, len(reps), len(I), cu, D['par'], symbeta, cnt, addok)
        print(s0, "private loop lengths", [round(float(min(q[2] for q in pv[i])), 1) for i in I], flush=True)
        for _ in range(nu2):
            w = At.S.random(rng)
            f = Fast(At, alpha * z + delta * w)
            N, ok, d = f.count(detail=True, extra=D['crit']['x'])
            cr = d['crit']
            sd = np.nonzero(cr['typ'] == 0)[0]
            dist, j = cKDTree(cr['x'][sd]).query(X)
            c1 = cr['v'][sd][j]
            lin = alpha * D['v'] + delta * At_val(At, w, X)
            # all other saddles keep their sign
            oth = np.setdiff1d(np.arange(len(sd)), j)
            du, ju = cKDTree(D['crit']['x']).query(cr['x'][sd][oth])
            keep = bool((np.sign(cr['v'][sd][oth]) == np.sign(D['crit']['v'][ju])).all())
            b = np.sign(c1).astype(int)
            pred = cu + cycles(D['pair'], b)
            signok &= bool((np.sign(lin) == b).all())
            if not ok or not keep:
                skipped += 1; print("   skipped: count ok", ok, "other saddles keep sign", keep, flush=True); continue
            if pred == N:
                good += 1
            else:
                bad += 1; print("   MISMATCH", N, pred, flush=True)
            changes.append((int(N - D['N']), int((b != base).sum())))
    print("n=%d eps1=%.4g delta=%.4g h=%.2f: agree %d, disagree %d, skipped %d; private/T = %d/%d; additivity %s; sgn c_p(1)=sgn(alpha u+delta v) %s; time %.0f s" % (
        n, eps, delta, h, good, bad, skipped, npriv, nT, addok, signok, time.time() - t0))
    print("   (N(f)-N(f_1), number of changed signs):", changes, flush=True)


def At_val(At, w, X):
    from sph import Field
    return Field(At.S, w).val(X)


if __name__ == "__main__":
    n = int(sys.argv[1]); eps = float(sys.argv[2]); n1 = int(sys.argv[3]); n2 = int(sys.argv[4]); seed = int(sys.argv[5])
    main(n, eps, n1, n2, seed, fac=float(sys.argv[6]) if len(sys.argv) > 6 else 3.5)
