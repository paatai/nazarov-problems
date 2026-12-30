# Curated by Paata Ivanisvili
"""Checker of the certificates cert/n<n>.json (SYSTEM.md, Section 14). No solver, no optimisation: the inequalities are rebuilt from (n,Q,P) in ball arithmetic, the
stored multipliers are evaluated by the residual estimate, the majorant polynomials and the tail kernels are proved again.
usage:  python3 prove.py check n1 n2 ...        verifies the dimensions and prints the certified bounds
        python3 prove.py log FILE n1 n2 ...     the same, results are appended to FILE (dimensions already verified there are skipped)
The lemmas which do not depend on the certificates (scalar inequalities, c/A<1.32, a tail kernel) are proved by lemmas.py."""
import sys, time, json, os, math, io, contextlib, fcntl
import numpy as np
from flint import arb, fmpq
from entry import up, lo, amin, amax, Q as D, a_end, f
from slices import Heat
from model import Data, build, row_form, comb, Ufun
from caps import OneSided, cap_measures, suffix_masses, fine_suffix, suffix2, add_suffix, transport_rows, gain_rows, drop_rows
import rowcheck
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def fl(x):
    if isinstance(x, arb): return float(x.mid())
    if isinstance(x, fmpq): return int(x.p)/int(x.q)
    return float(x)
def rat(s):
    a = s.split('/'); return fmpq(int(a[0]), int(a[1]) if len(a) > 1 else 1)

def bound(m, unit, duals, obj):
    """rigorous upper bound of the linear form obj on the set {all blocks of m positive semidefinite, |u_i|<=b_i}:
    obj+sum_j tr(L_jL_j^T S_jM_jS_j) = beta+sum v_i u_i <= beta+sum b_i|v_i|.  duals = list of [block index, upper triangle of Y_j / unit] (integers);
    L_j is a float factor of Y_j with clipped eigenvalues, used as an exact dyadic matrix; S_j = powers of two."""
    res = {k: arb(0) for k in m.var}; beta = arb(0)
    for k, v in obj.items():
        if k == 1: beta += v
        else: res[k] = res[k]+v
    for z in duals:
        M = m.blocks[z[0]][1]; R = len(M); tri_ = [q*unit for q in z[1:]]; assert len(tri_) == R*(R+1)//2
        s = []
        for r in range(R):
            t = 1e-300
            for k, v in M[r][r].items(): t = max(t, abs(fl(v))*(1. if k == 1 else fl(m.var[k])))
            s.append(2.0**(-round(math.log2(math.sqrt(t)))))
        if R == 1:
            if tri_[0] <= 0: continue
            YY = [[arb(tri_[0])]]
        else:
            Y = np.zeros((R, R)); p = 0
            for i in range(R):
                for j in range(i, R): Y[i, j] = Y[j, i] = tri_[p]; p += 1
            w, U = np.linalg.eigh(Y); Lf = U*np.sqrt(np.clip(w, 0, None)); La = [[arb(float(x)) for x in r] for r in Lf]
            YY = [[None]*R for _ in range(R)]
            for i in range(R):
                for j in range(i, R):
                    t = arb(0)
                    for k in range(R): t += La[i][k]*La[j][k]
                    YY[i][j] = t
        for i in range(R):
            for j in range(i, R):
                c = YY[i][j]*arb(s[i])*arb(s[j])*(1 if i == j else 2)
                for k, v in M[i][j].items():
                    if k == 1: beta += c*v
                    else: res[k] += c*v
    cost = arb(0)
    for k, v in res.items(): cost += abs(v)*m.var[k]
    return up(beta+cost)

_vl = None
def vlines():
    """(alpha_i,beta_i): V<=alpha_i Delta+beta_i n in the mean position (SYSTEM.md 3.4, proved by lemmas.py L6), exact decimals"""
    global _vl
    if _vl is None: _vl = [(D(repr(z['alpha'])), D(repr(z['beta']))) for z in json.load(open(os.path.join(HERE, 'data', 'vlines.json')))['lines']]
    return _vl
def Phi(n, Q, u):
    """upper bound of the score Phi_Q(u): SYSTEM.md (0.1) for n>=90, (0.1+) for n<90"""
    if not bool(Q > 0): return up(arb(593)*u/400)
    N = arb(n)
    if n >= 90: t = amin(1+D('.965')*Q*u/N, arb(16)/15)
    else: x = Q*u/N; t = 1+amin(D('2.895')*x, arb(1)/5, *[al*x+be for al, be in vlines()])/3
    return up(u+N/(2*Q)*t.log())
def ustar(n, Q):
    """a number u with Phi_Q(u)<1, close to the threshold"""
    a, b = 0., 1.
    for _ in range(34):
        c = (a+b)/2
        if bool(Phi(n, Q, arb(c)) < 1): a = c
        else: b = c
    return a

_p0, _ok = {}, {}
def p0_of(eta):
    """smallest p_0>=4 in tenths with p_0 U(eta)>1+eta^2/(1-eta), (p_0-2)U(eta)>=eta^2"""
    if eta not in _p0:
        e = arb(eta); U = Ufun(e); p = 40
        while not (bool(arb(fmpq(p, 10))*U > 1+e**2/(1-e)) and bool((arb(fmpq(p, 10))-2)*U >= e**2)): p += 1
        _p0[eta] = fmpq(p, 10)
    return _p0[eta]
def addrow(m, row):
    eta, al, co = rat(row[0]), rat(row[1]), tuple(rat(x) for x in row[2]); key = (row[0], tuple(row[2]))
    if key not in _ok: _ok[key] = rowcheck.check(eta, co)
    assert _ok[key], 'majorant polynomial not proved'
    m.scalar('row', comb((1, row_form(m, eta, al, co, p0_of(eta))), (-1, {'y': arb(1)})))

def check_interval(n, Q, P, steps, rows, heat):
    """returns the certified bound u of p/a (or of Delta/a after a step 'tr'), Phi_Q(u) and the largest score of the excluded slices"""
    d = Data(n, Q, P, heat=heat); d.fine = any(st[0] == 'g4' for st in steps); m = build(d); u = None      # g4: finer radial cells
    suf = radii = None; sl = arb(0); de = V_ = None; g2 = g3 = False
    for st in steps:
        kind, unit = st[0], (st[1] if len(st) > 1 else None)
        if kind == 'g4': pass
        elif kind == 'g3': g3 = True          # finer grids in the caps for even sets (13.4)
        elif kind == 'g2': g2 = True          # n<80: the rows (3.7) are added to the rows of 3.5
        elif kind in ('vol', 'cap'):
            if kind == 'cap': m = build(d); add_suffix(m, suf, radii)
            for i in st[2]: addrow(m, rows[i])
            v = bound(m, unit, st[3], m.obj); u = v if u is None else amin(u, v)
        elif kind == 'os':
            assert bool(d.Q > 0) and bool(u < D('1.6'))
            o = OneSided(m); us = arb(st[2]); assert bool(Phi(n, d.Q, us) <= 1)
            m.scalar('p>=ustar', {'y': arb(1), 1: -us})
            for h, tau, al in st[3]: o.row(h, tau, rat(al))
            v = bound(m, unit, st[4], o.obj); radii = [h for l, h in m.cells if bool(h > D('1.015'))]
            c = cap_measures(n, d.P, d.Q, d.ent['L'], o.m0, u, v, radii); suf = suffix_masses(n, d.ent['L'], radii, c)
        elif kind == 'osf':        # n<90: free depth lam, finer cap estimate; v_-<0 excludes the interval
            assert bool(d.Q > 0) and bool(u < D('1.6')); us, lam = arb(st[2]), st[3]; assert bool(Phi(n, d.Q, us) <= 1)
            o = OneSided(m, lam); m.scalar('p>=ustar', {'y': arb(1), 1: -us})
            for h, tau, al in st[4]: o.row(h, tau, rat(al))
            v = bound(m, unit, st[5], o.obj)
            if bool(v < 0): return u, arb(0), sl
            ends = [r for r in m.gridq if r > fmpq(203, 200)]; radii = [arb(r) for r in ends]; suf = fine_suffix(n, d.P, d.Q, d.ent['L'], o.m0, u, v, ends)
        elif kind == 'pl':         # n<90: in the slice y1<=p/a<=u the bound Delta/a<=b with Phi_Q(b)<1 is impossible for a solution; hence p/a<=y1
            assert bool(d.Q > 0) and bool(u < D('1.6')); k = len(m.blocks); gain_rows(m, st[2], u, de, g2); s = Phi(n, d.Q, bound(m, unit, st[3], m.objT)); assert bool(s < 1), (n, Q, P, s); sl = amax(sl, s); u = amin(u, arb(st[2])); drop_rows(m, k)
        elif kind == 'ose':        # n<80: as 'osf' with the constraints of the slice y>=u_* and Delta/a>=u_*, caps for even sets
            assert bool(d.Q > 0) and bool(u < D('1.6')); us, lam = arb(st[2]), st[3]; assert bool(Phi(n, d.Q, us) <= 1)
            gain_rows(m, us, u, de, g2); m.scalar('dd>=ustar', {'dd': arb(1), 1: -us}); o = OneSided(m, lam); m.scalar('p>=ustar', {'y': arb(1), 1: -us})
            for h, tau, al in st[4]: o.row(h, tau, rat(al))
            v = bound(m, unit, st[5], o.obj)
            if bool(v < 0): return u, arb(0), sl
            ends = [r for r in m.gridq if r > fmpq(203, 200)]; radii = [arb(r) for r in ends]; suf = (suffix2(n, d.P, d.Q, d.ent['L'] if de is None else lo((-(d.P+de)/n).exp()), o.m0, u, v, ends) if g3 else fine_suffix(n, d.P, d.Q, d.ent['L'] if de is None else lo((-(d.P+de)/n).exp()), o.m0, u, v, ends, even=True))
            m = build(d); add_suffix(m, suf, radii); m.Vmax = m.Vmax if V_ is None else amin(m.Vmax, V_)
            for i in st[6]: addrow(m, rows[i])
        elif kind == 'cb':         # n<80: better bounds of delta (used in L=exp(-(a+delta)/n) of the caps and in c_*) and of V_0 (used in B_*)
            us = arb(unit); assert bool(d.Q > 0) and bool(u < D('1.6')) and bool(Phi(n, d.Q, us) <= 1); k = len(m.blocks); gain_rows(m, us, u, de, g2); m.scalar('dd>=ustar', {'dd': arb(1), 1: -us})
            de = amin(d.ent['delta'] if de is None else de, up(d.P*bound(m, st[2], st[3], {'dl': arb(1)}))); V_ = amin(m.Vmax, bound(m, st[4], st[5], m.V)); drop_rows(m, k)
        elif kind == 'ps':         # n<80: slice y1<=p/a<=u; bounds of delta proved inside the slice (with Delta/a>=u_*) sharpen c_*; then as 'pl'
            y1, us = st[1], arb(st[2]); assert bool(d.Q > 0) and bool(u < D('1.6')) and bool(Phi(n, d.Q, us) <= 1); k = len(m.blocks); dn = d.ent['delta'] if de is None else de
            for un, q in st[3]: gain_rows(m, y1, u, dn, g2); m.scalar('dd>=ustar', {'dd': arb(1), 1: -us}); dn = amin(dn, up(d.P*bound(m, un, q, {'dl': arb(1)}))); drop_rows(m, k)
            gain_rows(m, y1, u, dn, g2); s = Phi(n, d.Q, bound(m, st[4], st[5], m.objT)); drop_rows(m, k); assert bool(s < 1), (n, Q, P, s); sl = amax(sl, s); u = amin(u, arb(y1))
        elif kind == 'in':         # n<80: slice y1<=p/a<=u with its own bounds of delta, V_0 and its own caps (all conditional on the slice); ul = proved upper bound of p/a in the slice
            y1, us = st[1], arb(st[2]); assert bool(d.Q > 0) and bool(u < D('1.6')) and bool(Phi(n, d.Q, us) <= 1); mi, dn, Vn = m, d.ent['delta'] if de is None else de, m.Vmax if V_ is None else amin(m.Vmax, V_); ul = u; dd1 = {'dd': arb(1), 1: -us}
            for z in st[3]:
                k = len(mi.blocks)
                if z[0] == 's':    # thin slice z[1]<=p/a<=ul inside: as 'ps'
                    assert z[1] >= y1; dt = dn
                    for un, q in z[2]: gain_rows(mi, z[1], ul, dt, g2); mi.scalar('dd>=ustar', dd1); dt = amin(dt, up(d.P*bound(mi, un, q, {'dl': arb(1)}))); drop_rows(mi, k)
                    gain_rows(mi, z[1], ul, dt, g2); s = Phi(n, d.Q, bound(mi, z[3], z[4], mi.objT)); assert bool(s < 1), (n, Q, P, s); sl = amax(sl, s); ul = amin(ul, arb(z[1])); drop_rows(mi, k); continue
                gain_rows(mi, y1, ul, dn, g2)
                if z[0] == 'x': s = Phi(n, d.Q, bound(mi, z[1], z[2], mi.objT)); assert bool(s < 1), (n, Q, P, s); sl = amax(sl, s); ul = amin(ul, arb(y1))
                else:
                    mi.scalar('dd>=ustar', dd1)
                    if z[0] == 'd': dn = amin(dn, up(d.P*bound(mi, z[1], z[2], {'dl': arb(1)})))
                    elif z[0] == 'v': Vn = amin(Vn, bound(mi, z[1], z[2], mi.V))
                    elif z[0] == 'y': ul = amin(ul, amax(arb(y1), bound(mi, z[1], z[2], mi.obj)))
                    elif z[0] == 'o':
                        o = OneSided(mi, z[2]); mi.scalar('p>=ustar', {'y': arb(1), 1: -us})
                        for h, tau, al in z[3]: o.row(h, tau, rat(al))
                        v = bound(mi, z[1], z[4], o.obj)
                        if bool(v < 0): ul = amin(ul, arb(y1))
                        else:
                            ends = [r for r in mi.gridq if r > fmpq(203, 200)]; s2 = (suffix2(n, d.P, d.Q, lo((-(d.P+dn)/n).exp()), o.m0, ul, v, ends) if g3 else fine_suffix(n, d.P, d.Q, lo((-(d.P+dn)/n).exp()), o.m0, ul, v, ends, even=True))
                            drop_rows(mi, k); mi = build(d); add_suffix(mi, s2, [arb(r) for r in ends]); mi.Vmax = amin(mi.Vmax, Vn)
                            for i in z[5]: addrow(mi, rows[i])
                            continue
                    else: raise ValueError(z[0])
                drop_rows(mi, k)
            u = amin(u, ul)
        elif kind == 'cy': u = amin(u, bound(m, unit, st[2], m.obj))
        elif kind == 'py':         # n<80: slice y1<=p/a<=u, objective p/a, constraint Delta/a>=u_*
            assert bool(d.Q > 0) and bool(u < D('1.6')); us = arb(st[3]); assert bool(Phi(n, d.Q, us) <= 1); k = len(m.blocks)
            gain_rows(m, st[2], u, de, g2); m.scalar('dd>=ustar', {'dd': arb(1), 1: -us}); u = amin(u, amax(arb(st[2]), bound(m, unit, st[4], m.obj))); drop_rows(m, k)
        elif kind == 'tr':
            assert bool(d.Q > 0) and bool(u < D('1.6')); transport_rows(m); u = bound(m, unit, st[2], m.objT); return u, Phi(n, d.Q, u), sl
        else: raise ValueError(kind)
    return u, Phi(n, d.Q, u), sl

def check(n):
    t0 = time.process_time(); S = json.load(open(os.path.join(HERE, 'cert', 'n%d.json' % n))); assert S['n'] == n; H = Heat(n); L = S['intervals']; worst = 0.
    assert D(L[0][0]) == 0 and all(a[1] == b[0] for a, b in zip(L, L[1:])) and all(bool(D(a[0]) < D(a[1])) for a in L) and bool(D(L[-1][1]) >= a_end(n)), 'cover of (0,a_n]'
    for Q, P, steps in L:
        u, sc, sl = check_interval(n, Q, P, steps, S['rows'], H); assert bool(sc < 1), (n, Q, P, sc); k = steps[-1][0]
        w = float((sl if k in ('pl', 'ps', 'in') else sc).upper()); worst = max(worst, w)      # closed by slices: the score that counts is the largest one of the excluded slices
        print('  n=%d a in [%s,%s]: %s<=%.6f, %sscore<=%.6f <1   (%s)' % (n, Q, P, 'Delta/a' if k == 'tr' else 'p/a', float(u.upper())+5e-7, 'slice ' if k in ('pl', 'ps', 'in') else '', w+5e-7, ' '.join(s[0] for s in steps)), flush=True)
    print('n=%d VERIFIED: %d closed intervals, %d multiplier vectors, cover of (0,%s], a_n=%s, worst score %.6f, %.0f CPU s' % (n, len(L), sum(len(s) for _, _, s in L), L[-1][1], f(a_end(n), 5), worst+5e-7, time.process_time()-t0), flush=True)

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'check':
        for n in sys.argv[2:]: check(int(n))
    elif len(sys.argv) > 3 and sys.argv[1] == 'log':
        fn = sys.argv[2]
        for n in map(int, sys.argv[3:]):
            old = open(fn).read() if os.path.exists(fn) else ''
            if 'n=%d VERIFIED' % n in old: continue
            b = io.StringIO()
            with contextlib.redirect_stdout(b): check(n)
            with open(fn, 'a') as g:
                fcntl.flock(g, fcntl.LOCK_EX)
                if os.path.getsize(fn) == 0: g.write('Curated by Paata Ivanisvili\nlog of `prove.py log` (no solver, no cached values); every line is a statement proved in ball arithmetic\n')
                g.write(b.getvalue()); g.flush()
            print(b.getvalue().strip().splitlines()[-1], flush=True)
    else: print(__doc__)
