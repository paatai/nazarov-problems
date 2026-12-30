# Curated by Paata Ivanisvili
"""parallel production of one dimension with main27: separate todo lists and output files.
python3 parts.py start n k   -> data/part_n<n>_<i>/ (i=0..k-1) with disjoint todo lists (root boxes / cells of the warm start), ids of the V-mode certificates shifted by 100000 i
python3 parts.py merge n     -> concatenates certificates and V-mode certificates into data/ and writes the final state (only if all parts are finished)"""
import sys, os, json
import cover as C
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
def start(n, k):
    sf = os.path.join(D, 'n%d_state.json' % n)
    if os.path.exists(sf): S = json.load(open(sf))
    else:
        near = sorted((abs(j - n), j) for j in range(36 if n >= 36 else 27, 90) if j != n and abs(j - n) <= 5 and C.finished(j)); S = (C.warm_leaves if n >= 36 else C.warm_cells)(n, near[0][1]) if near else C.grid_e(n) if n >= 37 else C.grid27(n, C.Q('0.0005'))
    tot = len(S['todo'])
    for i in range(k):
        d = os.path.join(D, 'part_n%d_%d' % (n, i)); os.makedirs(d); T = dict(S, todo=S['todo'][i::k], pre=100000 * (i + 1) + S['pre'])
        for z in ('done', 'empty', 'sdp', 'fail', 'pieces') if i else (): T[z] = 0
        if i: T['cpu'] = 0.0
        for z in ('certs', 'pre'):                                   # certificates which exist already stay in the first part; the V-mode certificates are needed for the areas only
            g = os.path.join(D, 'n%d_%s.jsonl' % (n, z))
            if os.path.exists(g) and i == 0: open(os.path.join(d, 'n%d_%s.jsonl' % (n, z)), 'w').write(open(g).read())
        json.dump(T, open(os.path.join(d, 'n%d_state.json' % n), 'w'))
    print('n', n, 'warm', S.get('warm'), 'entries', tot, 'parts', k)
def merge(n):
    P = []; i = 0
    while os.path.exists(os.path.join(D, 'part_n%d_%d' % (n, i))): P.append(os.path.join(D, 'part_n%d_%d' % (n, i))); i += 1
    S = [json.load(open(os.path.join(p, 'n%d_state.json' % n))) for p in P]
    if not S or any(s['todo'] or s.get('stuck') for s in S): print('parts not finished', [(len(s['todo']), len(s.get('stuck', []))) for s in S]); return 3
    for z in ('certs', 'pre'): open(os.path.join(D, 'n%d_%s.jsonl' % (n, z)), 'w').write(''.join(open(os.path.join(p, 'n%d_%s.jsonl' % (n, z))).read() for p in P if os.path.exists(os.path.join(p, 'n%d_%s.jsonl' % (n, z)))))
    T = dict(S[0])
    for z in ('done', 'empty', 'sdp', 'fail', 'pieces', 'cpu'): T[z] = sum(s[z] for s in S)
    T['amin'] = min(s['amin'] for s in S); json.dump(T, open(os.path.join(D, 'n%d_state.json' % n), 'w')); print('merged', n, len(P)); return 0
if __name__ == '__main__':
    if sys.argv[1] == 'start': start(int(sys.argv[2]), int(sys.argv[3]))
    else: sys.exit(merge(int(sys.argv[2])))
