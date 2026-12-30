# Curated by Paata Ivanisvili
"""own cover test (PROOF_strip.md, Theorem 6 (B), (C)): python3 cover2.py n [table2_n<n>.json]
For every open window [Q,P] with my bounds [C_lo,C_hi]: the box [C_lo,C_hi]x[Q,P]x[0,2] in (C,a,iota) is covered by the closed cells x iota-intervals of the records (exact rationals).
Method: recursive splitting at faces of records until every piece lies in one record.  Also Lemma 4: the box [L',H']x[u,v] of a record contains {(C,s): C in [L,H], s=exp((a-log C)/n), a in [a0,a1]}."""
import sys, json
from fractions import Fraction as Fr
from consts import arb, fmpq, q, exp
def load(fn): return [json.loads(z) for z in open(fn) if z.strip()]
def lemma4(n, c):
    L, U, a0, a1 = [Fr(x) for x in c['cell']]; l, h, u, v = [Fr(x) for x in c['box']]; A = lambda f: arb(fmpq(f.numerator, f.denominator))
    return l <= L <= U <= h and a0 <= a1 and bool(A(u) <= exp((A(a0)-A(U).log())/n)) and bool(A(v) >= exp((A(a1)-A(L).log())/n))
def covered(box, recs, depth=0):
    """box=[(lo,hi)]*3, recs=list of three closed intervals; returns a point that no record contains, or None"""
    hit = [r for r in recs if all(r[i][0] < box[i][1] and r[i][1] > box[i][0] for i in range(3))]          # interiors meet
    for r in hit:
        if all(r[i][0] <= box[i][0] and box[i][1] <= r[i][1] for i in range(3)): return None
    if not hit: return tuple((b[0]+b[1])/2 for b in box)
    r = max(hit, key=lambda r: min(float((min(r[i][1], box[i][1])-max(r[i][0], box[i][0]))/(box[i][1]-box[i][0])) for i in range(3)))
    for i in range(3):
        for t in r[i]:
            if box[i][0] < t < box[i][1]:
                A, B = list(box), list(box); A[i], B[i] = (box[i][0], t), (t, box[i][1]); return covered(A, hit, depth+1) or covered(B, hit, depth+1)
    raise RuntimeError
def test(n, recs, table):
    R = [[tuple(map(Fr, c['cell'][:2])), tuple(map(Fr, c['cell'][2:])), tuple(map(Fr, c['iota']))] for c in recs]
    for Q, P, a, b in table:
        z = covered([(Fr(a), Fr(b)), (Fr(Q), Fr(P)), (Fr(0), Fr(2))], R)
        if z: return 'HOLE in [%s,%s]: C=%.6f a=%.6f iota=%.4f' % ((Q, P)+tuple(map(float, z)))
    return 'covered'
if __name__ == '__main__':
    for n in map(int, sys.argv[1].split(',')):
        recs = load('/tmp/w65/rel/certs/n%d_strip.jsonl' % n); tab = json.load(open('table2_n%d.json' % n)); assert tab['ok'] and tab['n'] == n; T = tab['open']; I = json.load(open('/tmp/w65/rel/certs/n%d_interior.json' % n)); assert [[z[0], z[1]] for z in T] == [[z[0], z[1]] for z in I['open']]
        l4 = all(lemma4(n, c) and c['n'] == n for c in recs); res = test(n, recs, T); neg = sum(test(n, recs[:i]+recs[i+1:], T) != 'covered' for i in range(len(recs)))
        print('n=%d: %d records, Lemma 4 %s, strip %s; %d of %d records are necessary' % (n, len(recs), l4, res, neg, len(recs)), flush=True)
