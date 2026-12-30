# Curated by Paata Ivanisvili
"""python3 startfrom.py n k0 parts : like `parts.py start`, but the warm start uses the leaves AND the open boxes of the dimension k0 while k0 is still running (its parts are read, nothing is changed there)"""
import sys, os, json, glob, tempfile
import cover as C
n, k0, k = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); D = C.DATA; T = tempfile.mkdtemp(); out = open('%s/n%d_certs.jsonl' % (T, k0), 'w'); S0 = None; m = 0
for p in sorted(glob.glob('%s/part_n%d_*' % (D, k0))) or [D]:
    S = json.load(open('%s/n%d_state.json' % (p, k0))); S0 = S0 or S
    if os.path.exists('%s/n%d_certs.jsonl' % (p, k0)):
        for z in open('%s/n%d_certs.jsonl' % (p, k0)):
            try: c = json.loads(z)
            except ValueError: continue
            out.write(json.dumps(dict(box=c['box'], iota=c.get('iota', ['0', '2']))) + '\n'); m += 1
    for t in S['todo']: out.write(json.dumps(dict(box=t[0][:4], iota=t[0][4:6])) + '\n'); m += 1
out.close(); json.dump(S0, open('%s/n%d_state.json' % (T, k0), 'w')); C.DATA = T; S = C.warm_leaves(n, k0); C.DATA = D
if os.path.exists('%s/part_n%d_0' % (D, n)): sys.exit('part_n%d_0 exists already' % n)
for i in range(k):
    d = '%s/part_n%d_%d' % (D, n, i); os.makedirs(d); json.dump(dict(S, todo=S['todo'][i::k], pre=100000 * (i + 1)), open('%s/n%d_state.json' % (d, n), 'w'))
print('n', n, 'from', k0, 'boxes read', m, 'entries', len(S['todo']), 'parts', k)
