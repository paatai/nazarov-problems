# Curated by Paata Ivanisvili
"""verify2_cov.py with the records of one dimension distributed over k processes: python3 verify2_par.py DATADIR n k [log.txt]
Only functions of verify2_cov are used: the four sides of the root rectangle, the exact cover test with ALL leaves, then every record exactly as in dimension(). 'OK2' is printed only if every record passes and the files did not change."""
import sys, os, time, hashlib, multiprocessing as mp
import verify2_cov as V
from verify2_cov import *


def record(t):
    """the loop body of V.dimension for the record number i"""
    DATA, n, i = t; t0 = time.process_time(); V.USED.clear()
    try:
        c = REC[i]; need(c['n'] == n, 'dimension')
        if c['type'] == 'empty': z = geometry(n, [dq(q) for q in c['box']], [dq(q) for q in c['iota']] if 'iota' in c else None, True); need(isinstance(z, str), 'box is not empty'); r = ('empty', None, 0)
        elif c['type'] == 'sdp':
            need('rR' not in c and not c.get('pre'), 'rR/pre'); z = verify(c, None)
            if z[0] == 'ok': need(z[1] > 0 and z[2] >= 0, 'a = %s, q = %s' % z[1:3]); r = ('sdp', str(z[1]), z[3])
            else: r = ('sdp', None, 0)
        elif c['type'] == 'ball': v, k = ball_record(c); r = ('ball', 'V0 %.3g ratio %.3f' % (fl(v), contracts.ratio), k)
        else: raise Fail('type')
        return i, True, r, dict(V.USED), time.process_time() - t0
    except Exception as e: return i, False, '%s: %s (%s, box %s)' % (type(e).__name__, e, REC[i].get('type'), REC[i].get('box')), {}, time.process_time() - t0


def digest(DATA, n):
    h = hashlib.sha256()
    for w in ('certs.jsonl', 'state.json'): h.update(open(find(DATA, 'n%d_%s' % (n, w)), 'rb').read())
    return h.hexdigest()


if __name__ == '__main__':
    DATA, n, k = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); t0 = time.time(); d0 = digest(DATA, n); REC = read(DATA, n, 'certs.jsonl'); St = read(DATA, n, 'state.json'); msg = []; USED = {}
    try:
        Clo, Chi, slo, shi = root = [dq(z) for z in St['root']]; need(n >= 14 and REC, 'n >= 14'); need(not read(DATA, n, 'pre.jsonl'), 'preliminary certificates are not used here')
        need(Clo < 1 < Chi and slo < shi, 'root'); need(H0(n, Clo) <= 1, 'C < C_lo'); need(shi * L0(n, Clo) >= 1, 's > s_hi'); lc = L0(n, Chi); need((lc is not None and lc >= 1) or large_C(n, Chi), 'C > C_hi'); need(arb(Chi) ** (arb(-1) / n) >= slo, 's < s_lo')
        ok, info = covers([leaf_box(c) for c in REC], root, n); need(ok, 'cover: hole %s' % info)
    except Fail as e: ok = False; msg.append(str(e))
    cnt = dict(empty=0, sdp=0, ball=0); pieces = 0; amin = None; ball = ''; cpu = 0.0; seen = set()
    order = sorted(range(len(REC)), key=lambda i: -len(REC[i].get('xf', [])))
    with mp.Pool(k) as P:
        for i, good, r, us, c in P.imap_unordered(record, [(DATA, n, i) for i in order], chunksize=1):
            cpu += c; seen.add(i)
            if not good: ok = False; msg.append('record %d: %s' % (i, r)); continue
            cnt[r[0]] += 1; pieces += r[2]
            if r[0] == 'sdp' and r[1] is not None: a = fl(dq(r[1])); amin = a if amin is None else min(amin, a)
            if r[0] == 'ball': ball = r[1]
            for q, z in us.items(): USED[q] = USED.get(q, 0) + (z if isinstance(z, int) else 0)
    ok = ok and seen == set(range(len(REC))) and digest(DATA, n) == d0
    out = ('n=%d OK2  records %s  cover cells %s  pieces %d  min a %.3g  ball %s  uses %s  cpu %.0f s  elapsed %.0f s' % (n, cnt, info, pieces, amin, ball, dict(sorted(USED.items())), cpu, time.time() - t0)) if ok else 'n=%d NOT VERIFIED: %s' % (n, '; '.join(msg[:5]))
    print(out, flush=True)
    if len(sys.argv) > 4: open(sys.argv[4], 'a').write(out + '\n')
    sys.exit(0 if ok else 1)
