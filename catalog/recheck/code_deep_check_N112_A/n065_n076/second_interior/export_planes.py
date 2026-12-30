# Curated by Paata Ivanisvili
"""writes the numbers (A,B,C) of the rows gapZ (SYSTEM.md 11.3) which the first program finds by linear programming; they are only data for verify2.py, which proves (11.2) again"""
import sys, json; sys.path.insert(0, '/tmp/w65/rel/interior/code')
import model, multiprocessing as mp
from slices import Heat
def f(a):
    n, Q, P = a; d = model.Data(n, Q, P, heat=Heat(n)); model.build(d); return '%s %s' % (Q, P), {'%s|%d' % k: v for k, v in d.cz.items() if v is not None}
if __name__ == '__main__':
    n = int(sys.argv[1]); J = json.load(open(sys.argv[2])); T = [(n, Q, P) for Q, P, _ in J['intervals']+J['open'] if float(Q) > 0]
    with mp.Pool(7) as p: R = dict(p.map(f, T))
    json.dump(R, open(sys.argv[3], 'w')); print(n, len(R), sum(map(len, R.values())))
