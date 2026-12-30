# Curated by Paata Ivanisvili
"""
The check of check_cover.py with the leaves of one dimension distributed over k processes (same data, same functions).
usage:  python3 check_parallel.py n k [log.txt]            one dimension
        python3 check_parallel.py all n0 n1 k [log.txt]     dimensions n0..n1 one after the other
Every process calls check_cover.main(n, a, b), i.e. it tests the root rectangle and the exact cover by ALL leaves and verifies the leaves number a..b-1.  The ranges [a,b) are disjoint and their union is 0..N-1.
"THEOREM n=..: OK" is printed only if every range gives True and the certificate files did not change meanwhile.  Exit code 0 only if everything is proved.
"""
import sys, os, time, hashlib, re, multiprocessing as mp
import check_cover as CC


def digest(n):
    h = hashlib.sha256()
    for z in ('certs.jsonl', 'pre.jsonl', 'state.json'):
        p = os.path.join(CC.DATA, 'n%d_%s' % (n, z))
        for q in (p, p + '.xz'):
            if os.path.exists(q): h.update(open(q, 'rb').read()); break
    return h.hexdigest()


def one(t):
    n, a, b = t; del CC.LOG[:]; sys.stdout = open(os.devnull, 'w')
    try: good = CC.main(n, a, b)
    except BaseException as e: good = False; CC.LOG.append('ERROR %s: %s' % (type(e).__name__, e))
    return a, b, bool(good), list(CC.LOG)


def check(n, k, log=None):
    t0 = time.time(); d0 = digest(n); N = sum(1 for _ in CC.opn(os.path.join(CC.DATA, 'n%d_certs.jsonl' % n))); w = max(4, -(-N // (4 * k))); R = [(n, a, min(a + w, N)) for a in range(0, N, w)]; out = []; got = []
    with mp.Pool(k) as P:
        for a, b, good, L in P.imap_unordered(one, R):
            got.append((a, b, good)); out += [z for z in L if 'NOT' in z or 'FAIL' in z or 'ERROR' in z]; cpu = [float(z) for l in L for z in re.findall(r'cpu (\d+) s', l)]; pc = [int(z) for l in L for z in re.findall(r'radial pieces (\d+)', l)]
            am = [float(z) for l in L for z in re.findall(r'min a ([-\d.e+]+)', l)]; got[-1] += (sum(cpu), sum(pc), min([z for z in am if z] or [9.0]), [l for l in L if 'leaves' in l][:1], [re.findall(r"'(\w+)': (\d+)", l) for l in L if 'not verified' in l][:1], [re.findall(r'local ratio ([\d.]+)', l)[0] for l in L if 'local ratio' in l], [re.findall(r'V0<=([-\d.e+]+)', l)[0] for l in L if 'V0<=' in l])
    got.sort(); whole = [g[0] for g in got] == [r[1] for r in R] and [g[1] for g in got] == [r[2] for r in R] and got[0][0] == 0 and got[-1][1] == N; same = digest(n) == d0; cnt = {}
    for g in got:
        for z in g[7][:1]:
            for u, v in z: cnt[u] = cnt.get(u, 0) + int(v)
    ok = whole and same and all(g[2] for g in got) and sum(cnt.values()) == N
    out += [got[0][6][0] if got[0][6] else 'no output', 'n %d %s radial pieces %d min a %.3g ball boxes: V0<=%s, local ratio %s cpu %.0f s, %d processes, %d ranges, elapsed %.0f s' % (n, cnt, sum(g[4] for g in got), min(g[5] for g in got), max(z for g in got for z in g[9]), max(z for g in got for z in g[8]), sum(g[3] for g in got), k, len(R), time.time() - t0),
            'THEOREM n=%d: %s' % (n, 'OK' if ok else 'NOT PROVED')]
    print('\n'.join(out), flush=True)
    if log: open(log, 'a').write(time.strftime('%Y-%m-%d %H:%M:%S ') + '\n' + '\n'.join(out) + '\n')
    return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'all': ok = [check(n, int(a[3]), a[4] if len(a) > 4 else None) for n in range(int(a[1]), int(a[2]) + 1)]
    else: ok = [check(int(a[0]), int(a[1]), a[2] if len(a) > 2 else None)]
    sys.exit(0 if all(ok) else 1)
