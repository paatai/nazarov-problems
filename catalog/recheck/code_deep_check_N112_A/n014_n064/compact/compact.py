# Curated by Paata Ivanisvili
"""Smaller certificate files.  Every certificate of type sdp is rounded to fewer digits; the rounded certificate is accepted only if checker 1 verifies it (levels below, from coarse to fine; otherwise the certificate stays as it is).
usage:  python3 compact.py CHECKER1 DATA OUT n k [INDEX:LEVEL,INDEX:LEVEL,...]
        CHECKER1 = folder of checker 1;  DATA = folder with n<n>_certs.jsonl[.xz], n<n>_state.json[.xz], n<n>_pre.jsonl[.xz];  OUT = output folder (n<n>.pk);  k = number of processes;  the last argument sets the lowest level 0..5 for single leaves (number of the line, from 0), if checker 2 refuses the coarse version (5 = unchanged)
        python3 compact.py unpack OUT/n<n>.pk DATA2          writes the files n<n>_certs.jsonl.xz, n<n>_state.json.xz, n<n>_pre.jsonl.xz that the two checkers read
Afterwards run BOTH checkers on the unpacked files.  Nothing about the proof depends on this program."""
import sys, os, json, lzma, time, multiprocessing as mp
from fractions import Fraction as F
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from pack import pack, unpack; from slim2 import slim
LEV = [(6, 13, 6), (7, 14, 7), (8, 15, 8), (10, 17, 10), (13, 20, 13)]                    # digits of the multipliers, of the matrices, of the multipliers of the identities
def rd(D, n, z):
    for p in ('%s/n%d_%s' % (D, n, z), '%s/n%d_%s.xz' % (D, n, z)):
        if os.path.exists(p): return (lzma.open(p, 'rt') if p.endswith('.xz') else open(p)).read()
def one(t):
    import verify_cov as V; from flint import fmpq
    i, c, pre, lo = t; n = c['n']
    if c['type'] != 'sdp' or F(c['a']) <= 0: return i, -1, c
    def bound(c):
        best = None
        for k in c.get('pre', []): r = V.verify(pre[k], fmpq(1), V1=bound(pre[k])); w = max(fmpq(0), -r[1]/r[2]); best = w if best is None or w < best else best
        return best
    K = V.box_constants(n, *[V.Q(z) for z in c['box']], fmpq(1), V.Q(c.get('ce', '8')))
    if K[0] == 'empty': return i, -2, c
    r = 1/K[1]['R']; R = F(int(r.p), int(r.q)); B = bound(c)
    for l, (d, D, d2) in enumerate(LEV):
        if l < lo: continue
        try:
            z = slim(c, d, D, d2=d2, R=R); z.pop('_dH'); q = V.verify(z, fmpq(1), V1=B)
            if q[0] == 'ok' and q[1] > 0 and q[2] >= 0: return i, l, z
        except (V.Fail, ValueError, ZeroDivisionError, KeyError, AssertionError): pass
    return i, len(LEV), c
def make(C1, D, O, n, k, fine=''):
    lo = {int(a): int(b) for a, b in (z.split(':') for z in fine.split(',') if z)}
    sys.path.insert(0, C1); t0 = time.time(); L = [json.loads(z) for z in rd(D, n, 'certs.jsonl').splitlines() if z.strip()]; p = rd(D, n, 'pre.jsonl'); P = [json.loads(z) for z in p.splitlines() if z.strip()] if p else []; pre = {z['id']: z for z in P}; S = json.loads(rd(D, n, 'state.json'))
    def need(c):
        o = {}
        for i in c.get('pre', []): o[i] = pre[i]; o.update(need(pre[i]))
        return o
    M = [None]*len(L); cnt = {}
    with mp.Pool(k) as Q:
        for i, l, z in Q.imap_unordered(one, [(i, c, need(c), lo.get(i, 0)) for i, c in enumerate(L)], chunksize=2): M[i] = z; cnt[l] = cnt.get(l, 0)+1
    os.makedirs(O, exist_ok=True); b = pack([dict(curated='Curated by Paata Ivanisvili', n=n, root=S['root'], certs=len(M), pre=len(P))]+M+P); open('%s/n%d.pk' % (O, n), 'wb').write(b)
    print('n=%d: %d leaves, %d auxiliary; levels (number of certificates) %s; %.3f MB; %.0f s' % (n, len(M), len(P), dict(sorted(cnt.items())), len(b)/1e6, time.time()-t0), flush=True)
def expand(f, D):
    A = unpack(open(f, 'rb').read()); h = A[0]; n = h['n']; os.makedirs(D, exist_ok=True); w = lambda z, t: lzma.open('%s/n%d_%s.xz' % (D, n, z), 'wt').write(t); j = lambda c: json.dumps(c, separators=(',', ':'))
    assert len(A) == 1+h['certs']+h['pre']; w('certs.jsonl', '\n'.join(map(j, A[1:1+h['certs']]))+'\n'); w('state.json', j(dict(n=n, root=h['root'])))
    if h['pre']: w('pre.jsonl', '\n'.join(map(j, A[1+h['certs']:]))+'\n')
    print('n=%d: %d leaves, %d auxiliary certificates written to %s' % (n, h['certs'], h['pre'], D))
if __name__ == '__main__':
    if sys.argv[1] == 'unpack': expand(sys.argv[2], sys.argv[3])
    else: make(*sys.argv[1:4], int(sys.argv[4]), int(sys.argv[5]), *sys.argv[6:7])
