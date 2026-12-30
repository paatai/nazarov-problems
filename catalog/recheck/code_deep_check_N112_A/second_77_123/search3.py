# Curated by Paata Ivanisvili
"""Search of own multipliers for the second program (verify2.py) with all its steps: vol, pl, py, cb, ose (names as in verify2.closed).  Floating point only proposes; every bound used here is V.bound2 (ball arithmetic).
usage: python3 search3.py n certificate_of_first_program out.json workers [flags]      flags: g2,g3,g4 (finer options of the second program)"""
import sys, json, time, multiprocessing as mp
import verify2 as V, model2 as M2, caps2 as C2
from search2 import solve, UNIT
from consts import *
FLAGS = sys.argv[5].split(',') if len(sys.argv) > 5 else []
OS = [[h, t, a] for h in (1.0, 1.5, 2.0, 2.5) for t in (.1, .2, .4) for a in ('0', '2/5')]
one = {1: arb(1)}; dd_ = {'dd': arb(1)}
def sc(n, Q, u): return V.score(n, Q, u)
def bnd(S, obj, need=None):
    val, du, st = solve(S, obj); best = None
    for var in 'AC':
        V.VAR[0] = var; b = V.bound2(S, UNIT, du, obj, need); best = b if best is None or bool(b < best) else best
        if need is None or need(best): break
    return best, du
def thr(n, Q):
    a, b = .2, 1.
    for _ in range(45):
        m = (a+b)/2
        if bool(sc(n, Q, m) < 1): a = m
        else: b = m
    return a*(1-1e-9)
def attempt(n, Q, P, rows, fl, log, rounds=7):
    fine = 'g4' in FLAGS; g2 = 'g2' in FLAGS; g3 = 'g3' in FLAGS; idx = list(range(len(rows))); d = M2.Num(n, Q, P, fl); new = lambda: M2.System(d, fine, None); S = new(); steps = [[f] for f in FLAGS]; V.add_rows(S, rows, idx); dp = d.E['dp']; Vm = None
    ge_us = lambda us: S.ge('dd>=u*', (1, dd_), (-arb(us), one)); below = lambda x: bool(sc(n, d.Q, x) < 1)
    u, du = bnd(S, S.obj, below); steps.append(['vol', UNIT, idx, du]); log.append('vol %.4f' % float(u))
    if below(u): return steps, u
    if not bool(d.Q > 0): return None, u
    us = thr(n, d.Q); target = us*(1-1e-7)
    if not bool(u < r('1.6')): return None, u
    def pl(y1):
        nonlocal u
        nb = len(S.bl); S.slice_rows(y1, u, dp, g2); b, du = bnd(S, dd_, below); t = sc(n, d.Q, b); S.drop(nb)
        if bool(t < 1): steps.append(['pl', UNIT, y1, du]); u = mn(u, arb(y1)); return True
        return False
    def slices():
        """lower u by slices as far as possible; True if the threshold is reached"""
        while True:
            uf = float(u.upper())
            if pl(target): log.append('pl->end'); return True
            lo_, ok = target, False
            for _ in range(4):
                m = (lo_+uf)/2
                if uf-m < .004: break
                if pl(m): ok = True; break
                lo_ = m
            if not ok: return False
            log.append('pl %.4f' % float(u))
    for rd in range(rounds):
        if slices(): return steps, u
        nb = len(S.bl); y1 = us; S.slice_rows(y1, u, dp, g2); ge_us(us); b, du = bnd(S, S.obj); S.drop(nb); nu = mx(arb(y1), b)
        if bool(nu < u): steps.append(['py', UNIT, y1, us, du]); u = mn(u, nu); log.append('py %.4f' % float(u))
        if below(u): return steps, u
        S.slice_rows(us, u, dp, g2); ge_us(us); b1, d1 = bnd(S, {'dl': arb(1)}); dp = mn(dp, d.P*mx(arb(0), b1)); b2, d2 = bnd(S, S.V); Vm = mn(S.Vm, b2); S.drop(nb); steps.append(['cb', us, UNIT, d1, UNIT, d2])
        S.slice_rows(us, u, dp, g2); ge_us(us); lam = '1.2'; m0, ob = S.onesided(lam, us, OS); v, d3 = bnd(S, ob, lambda x: bool(x < 0) or bool(x > r('.003'))); steps.append(['ose', UNIT, us, lam, OS, d3, idx]); log.append('ose v=%.4f' % float(v))
        if bool(v < 0): return steps, u
        ends = [t for t in S.g if t > fmpq(203, 200)]; L = low(exp(-(d.P+dp)/arb(n))); sm = C2.suffix_mass(n, d.P, d.Q, L, m0, u, v, ends, g3); S = new(); S.suffix(ends, sm); S.Vm = S.Vm if Vm is None else mn(S.Vm, Vm); V.add_rows(S, rows, idx)
        b, du = bnd(S, S.obj, below); u0 = u
        if bool(b < u): steps.append(['cy', UNIT, du]); u = mn(u, b)
        log.append('cy %.4f' % float(u))
        if below(u): return steps, u
    if slices(): return steps, u
    return None, u
def job(a):
    n, Q, P, f = a; t = time.time(); rows = json.load(open(f))['rows']; fl = V.Flow(n); st = [(Q, P, 0)]; res = []
    while st:
        Q, P, dep = st.pop(); log = []
        try: steps, u = attempt(n, Q, P, rows, fl, log)
        except (AssertionError, ZeroDivisionError, ValueError) as z: steps, u = None, arb(9); log.append('%s %s' % (type(z).__name__, z))
        print('  n=%d [%s,%s] %s %s %.0fs' % (n, Q, P, 'ok' if steps else 'NO', '; '.join(log)[:150], time.time()-t), flush=True)
        if steps: res.append([Q, P, steps]); continue
        if dep >= 5: return res, False
        m = str((q(Q)+q(P))/2); st += [(m, P, dep+1), (Q, m, dep+1)]
    return res, True
if __name__ == '__main__':
    n = int(sys.argv[1]); C = json.load(open(sys.argv[2])); L = [(n, x[0], x[1], sys.argv[2]) for x in C['intervals']]
    with mp.Pool(int(sys.argv[4])) as p: R = list(p.imap(job, L))
    assert len(R) == len(L); iv = sorted([x for r_ in R for x in r_[0]], key=lambda x: float(arb(q(x[0])))); ok = all(r_[1] for r_ in R)
    json.dump(dict(curated='Curated by Paata Ivanisvili', n=n, format='as in SYSTEM.md 14.2; block numbers of the second program', rows=C['rows'], intervals=iv, open=[]), open(sys.argv[3], 'w'), separators=(',', ':')); print('n=%d search: %s, %d intervals' % (n, 'COMPLETE' if ok else 'NOT COMPLETE', len(iv)))
