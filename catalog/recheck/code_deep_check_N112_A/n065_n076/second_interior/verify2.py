# Curated by Paata Ivanisvili
"""Second program for the interior position, part 6: evaluation of the certificates n<n>_interior.json (format of SYSTEM.md 14.2).
usage: python3 verify2.py n certfile planesfile [first last | closed | open | all] [processes]
Residual estimate with intervals: l+sum tr(Y_jM_j)=beta+sum v_iu_i<=beta+sum max(v_i lo_i,v_i hi_i); Y_j=L_jL_j^T, L_j a float matrix used as exact dyadic matrix.
Variants A, B, C (the next one only if the window is not closed): see bound2; all are proofs."""
import sys, json, time, multiprocessing as mp, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np
from consts import *
from slices2 import Flow
import model2 as M2, caps2 as C2, majorant2 as MJ
SIGNED = ('g', 't')
def lower(S, k):
    if k == 'zeta': return low(1/S.d.P)
    if isinstance(k, tuple) and k[0] in SIGNED or k in ('u4', 'u6', 'x4', 'x6', 'st'): return -S.bd[k]
    return arb(0)                                  # e_j, w14, F_c, m, y, D, dl, t0, s0, tv, y, up, dd >=0
VAR = ['A']
def factors(S, unit, duals):
    """float factors L_j of the given multipliers (positive part) and the scales s_r=2^-round(log2 sqrt t_r) of the certificate format"""
    out = []
    for z in duals:
        lab, B = S.bl[z[0]]; R = len(B); tri = z[1:]; assert len(tri) == R*(R+1)//2, ('size', z[0], lab, R, len(tri)); s = []
        for i in range(R):
            t = max([1e-300]+[abs(float(c))*(1. if k == 1 else float(S.bd[k])) for k, c in B[i][i].items()]); s.append(2.0**(-round(math.log2(math.sqrt(t)))))
        Y = np.zeros((R, R)); p = 0
        for i in range(R):
            for j in range(i, R): Y[i, j] = Y[j, i] = tri[p]*unit; p += 1
        w, U = np.linalg.eigh(Y); w = np.clip(w, 0, None)
        if w[-1] > 0: out.append([z[0], np.array(s), U*np.sqrt(w)])
    return out
def polish(S, fac, obj, rounds=2):
    """small change of the factors L_j such that the float residual vanishes (least squares, minimal norm); only a new choice of multipliers"""
    ix = {k: i for i, k in enumerate(S.bd)}; K = len(ix)+1; bd = np.array([float(S.bd[k]) for k in ix]+[1.]); T = []
    for b, s, L in fac:
        B = S.bl[b][1]; R = len(B); ks, C = {}, []
        for i in range(R):
            for j in range(i, R):
                for k, c in B[i][j].items():
                    if k not in ks: ks[k] = len(C); C.append(np.zeros((R, R)))
                    C[ks[k]][i, j] = C[ks[k]][j, i] = float(c)*s[i]*s[j]
        id_ = np.array([K-1 if k == 1 else ix[k] for k in ks]); T.append((id_, np.array(C)*bd[id_][:, None, None]))
    v0 = np.zeros(K)
    for k, c in obj.items(): v0[K-1 if k == 1 else ix[k]] += float(c)*bd[K-1 if k == 1 else ix[k]]
    beta = None
    for _ in range(rounds):
        v = v0.copy(); G = np.zeros((K, K)); Js = []
        for (b, s, L), (id_, C) in zip(fac, T): J = 2*np.einsum('kij,ja->kia', C, L).reshape(len(id_), -1); np.add.at(v, id_, J @ L.reshape(-1)/2); G[np.ix_(id_, id_)] += J @ J.T; Js.append(J)
        beta = v[-1] if beta is None else beta; v[-1] -= beta; d = np.sqrt(np.diag(G))+1e-300; lam = np.linalg.lstsq(G/d[:, None]/d[None, :], -v/d, rcond=1e-13)[0]/d
        fac = [[b, s, L+(lam[id_] @ J).reshape(L.shape)] for (b, s, L), (id_, C), J in zip(fac, T, Js)]
    return fac
def evaluate(S, fac, obj):
    """rigorous: obj+sum tr(L_jL_j^T S_jM_jS_j)=beta+sum v_ku_k<=beta+sum max(v_k lo_k,v_k hi_k); the floats L_j, s_j are used as exact numbers"""
    v = {}; beta = arb(0)
    for k, c in obj.items():
        if k == 1: beta += c
        else: v[k] = v.get(k, arb(0))+c
    for b, s, L in fac:
        B = S.bl[b][1]; R = len(B); La = [[arb(float(x)) for x in r_] for r_ in L]
        for i in range(R):
            for j in range(i, R):
                if not B[i][j]: continue
                c = sum((x*y for x, y in zip(La[i], La[j])), arb(0))*arb(float(s[i]))*arb(float(s[j]))*(1 if i == j else 2)
                for k, x in B[i][j].items():
                    if k == 1: beta += c*x
                    else: v[k] = v.get(k, arb(0))+c*x
    t = beta
    for k, c in v.items(): t += mx(c*lower(S, k), c*S.bd[k]) if VAR[0] == 'A' else abs(c)*S.bd[k]
    return hi(t)
def bound2(S, unit, duals, obj, need=None):
    """variant A: interval residual.  Variant B: residual with |u_k|<=b_k (then the intermediate numbers are those to which the multipliers belong); if a required inequality need(bound) fails, the corrected multipliers are tried.
    Variant C: as B, but the corrected multipliers are tried at every step and the smaller bound is used"""
    fac = factors(S, unit, duals); a = evaluate(S, fac, obj)
    if VAR[0] == 'C': return mn(a, evaluate(S, polish(S, fac, obj), obj))
    if VAR[0] == 'B' and need is not None and not need(a):
        c = evaluate(S, polish(S, fac, obj), obj)
        if need(c): return c
    return a
_vl = None
def lines():
    """(alpha,beta) of V<=alpha Delta+beta n (3.4), proved by vlines_second.py"""
    global _vl
    if _vl is None: _vl = [(arb(q(repr(z['alpha']))), arb(q(repr(z['beta'])))) for z in json.load(open('/tmp/w65/rel/interior/data/vlines.json'))['lines']]
    return _vl
def score(n, Q, u):
    """Phi_Q(u), (0.1+)"""
    u = arb(u)
    if not bool(Q > 0): return hi(arb(593)*u/400)
    x = Q*u/n; g = mn(r('2.895')*x, arb(1)/5, *[a*x+b for a, b in lines()]); return hi(u+arb(n)/(2*Q)*(1+g/3).log())
_rows = {}
def add_rows(S, rows, idx):
    for i in idx:
        e, a, co = rows[i]; key = (e, tuple(co))
        if key not in _rows: _rows[key] = MJ.proved(q(e), tuple(q(x) for x in co))
        assert _rows[key], 'majorant'; S.row(q(e), q(a), tuple(q(x) for x in co))
def closed(n, Q, P, steps, rows, flow, planes):
    fine = any(s[0] == 'g4' for s in steps); d = M2.Num(n, Q, P, flow); new = lambda: M2.System(d, fine, planes); S = new(); u = None; dp = d.E['dp']; Vm = None; g2 = g3 = False; one = {1: arb(1)}; worst = arb(0); below = lambda x: bool(score(n, d.Q, x) < 1); N = arb(n); LOW = arb(0)
    dd_ = {'dd': arb(1)}; ge_us = lambda us: S.ge('dd>=u*', (1, dd_), (-arb(us), one))
    def chk(us): assert bool(d.Q > 0) and bool(u < r('1.6')) and bool(score(n, d.Q, us) <= 1)
    for s in steps:
        k = s[0]; nb = len(S.bl)
        if k in ('g2', 'g3', 'g4'): g2, g3 = g2 or k == 'g2', g3 or k == 'g3'
        elif k == 'vol': add_rows(S, rows, s[2]); v = bound2(S, s[1], s[3], S.obj); u = v if u is None else mn(u, v)
        elif k == 'cy': u = mn(u, bound2(S, s[1], s[2], S.obj, below))
        elif k == 'pl':
            assert bool(d.Q > 0) and bool(u < r('1.6')); S.slice_rows(s[2], u, dp, g2); t = score(n, d.Q, bound2(S, s[1], s[3], dd_, below)); assert bool(t < 1), ('slice', n, Q, P, float(t)); worst = mx(worst, t); u = mn(u, arb(s[2])); S.drop(nb)
        elif k == 'py': chk(s[3]); S.slice_rows(s[2], u, dp, g2); ge_us(s[3]); u = mn(u, mx(arb(s[2]), bound2(S, s[1], s[4], S.obj))); S.drop(nb)
        elif k == 'cb':
            chk(s[1]); S.slice_rows(s[1], u, dp, g2); ge_us(s[1]); dp = mn(dp, d.P*mx(arb(0), bound2(S, s[2], s[3], {'dl': arb(1)}))); Vm = mn(S.Vm, bound2(S, s[4], s[5], S.V)); S.drop(nb)
        elif k in ('ose', 'osf'):
            chk(s[2])
            if k == 'ose': S.slice_rows(s[2], u, dp, g2); ge_us(s[2])
            m0, ob = S.onesided(s[3], s[2], s[4]); v = bound2(S, s[1], s[5], ob, lambda x: bool(x < 0) or bool(x > r('.003')))
            if bool(v < 0): return u, LOW, worst
            ends = [t for t in S.g if t > fmpq(203, 200)]; L = low(exp(-(d.P+dp)/N)); sm = C2.suffix_mass(n, d.P, d.Q, L, m0, u, v, ends, g3); S = new(); S.suffix(ends, sm); S.Vm = S.Vm if Vm is None else mn(S.Vm, Vm)
            if k == 'ose': add_rows(S, rows, s[6])
            else: raise ValueError('osf: rows follow in a step cap')
        elif k == 'ps':
            y1, us = s[1], s[2]; chk(us); dn = dp
            for un, y in s[3]: S.slice_rows(y1, u, dn, g2); ge_us(us); dn = mn(dn, d.P*mx(arb(0), bound2(S, un, y, {'dl': arb(1)}))); S.drop(nb)
            S.slice_rows(y1, u, dn, g2); t = score(n, d.Q, bound2(S, s[4], s[5], dd_, below)); S.drop(nb); assert bool(t < 1); worst = mx(worst, t); u = mn(u, arb(y1))
        else: raise ValueError(k)
    return u, score(n, d.Q, u), worst
def opened(n, Q, P, steps, rows, flow, planes):
    """bounds of C on an open window: (4.1), (4.2) of PROOF_strip.md"""
    assert [s[0] for s in steps] == ['vol', 'cc']; d = M2.Num(n, Q, P, flow); S = M2.System(d, False, planes); add_rows(S, rows, steps[0][2]); N = arb(n); u = bound2(S, steps[0][1], steps[0][3], S.obj); assert bool(u < 2) and bool(d.Q > 0)
    b = d.E['b']; bm = 1-1/b; k = hi(b.log()/bm); ob = M2.lin((1, S.obj), (N*k, S.chord(lambda t: (t+2)*(t-1)**2/2, lambda t: 3*t, 1)), (N*k*d.eps, {'zeta': arb(1)}), (-1, {'dl': arb(1)})); w = bound2(S, steps[1][1], steps[1][2], ob)
    a, c = 0., 1.
    for _ in range(40):
        m = (a+c)/2
        if bool(score(n, d.Q, m) < 1): a = m
        else: c = m
    us = arb(a); assert bool(score(n, d.Q, us) < 1) and bool(us < 1)
    return u, low(exp(-((1-us)*d.P+4*S.Vm*d.P/N)/N)), hi(exp((w-1)*(d.P if bool(w >= 1) else d.Q)/N))
def job(a):
    n, cert, pf, kind, i = a; t = time.time(); J = json.load(open(cert)); assert J['n'] == n; Q, P, st = J[kind][i]; pl = (json.load(open(pf)) if pf != '-' else {}).get('%s %s' % (Q, P)); fl = Flow(n)
    if kind == 'intervals':
        for var in 'ABC':
            VAR[0] = var
            try: u, sc, w = closed(n, Q, P, st, J['rows'], fl, pl)
            except AssertionError as z: u, sc, w = arb(2), arb(2), arb(2)
            if bool(sc < 1) and bool(w < 1): break
        return kind, i, Q, P, bool(sc < 1) and bool(w < 1), 'closed(%s) p/a<=%.5f score %.6f slices %.6f' % (var, float(u), float(sc), float(w)), time.time()-t, None
    u, a, b = opened(n, Q, P, st, J['rows'], fl, pl); return kind, i, Q, P, True, 'open    p/a<=%.5f C in [%.6f,%.6f]' % (float(u), float(a.lower()), float(b.upper())), time.time()-t, [repr(float(a.lower())*(1-1e-14)), repr(float(b.upper())*(1+1e-14))]
if __name__ == '__main__':
    n, cert, pf = int(sys.argv[1]), sys.argv[2], sys.argv[3]; w = sys.argv[4:]; J = json.load(open(cert)); k = int(w[-1]) if w else 1; w = w[0] if w else 'all'
    T = [(n, cert, pf, 'intervals', i) for i in range(len(J['intervals']))]*(w != 'open')+[(n, cert, pf, 'open', i) for i in range(len(J['open']))]*(w != 'closed')
    if w.isdigit(): T = [T[int(w)]]
    al = sorted(J['intervals']+J['open'], key=lambda z: float(z[0])); assert q(al[0][0]) == 0 and all(q(x[1]) == q(y[0]) for x, y in zip(al, al[1:])) and all(q(x[0]) < q(x[1]) for x in al) and bool(arb(q(al[-1][1])) >= a_max(n)); print('n=%d: %d+%d windows, no gap, last end %s >= a_n=%.5f' % (n, len(J['intervals']), len(J['open']), al[-1][1], float(a_max(n))), flush=True); bad = 0
    tab = []
    with mp.Pool(k) as p:
        for kind, i, Q, P, ok, s, t, cr in p.imap(job, T): bad += not ok; tab += [[Q, P]+cr] if cr else []; print('  %s [%s,%s] %s %s %.0fs' % (kind, Q, P, s, 'ok' if ok else 'NOT CLOSED', t), flush=True)
    if len(T) == len(al): json.dump(dict(curated='Curated by Paata Ivanisvili', n=n, ok=not bad, open=tab), open('table2_n%d.json' % n, 'w'), indent=0)
    print('n=%d second program: %s' % (n, 'ALL WINDOWS VERIFIED' if not bad else '%d FAILED' % bad))
