# Curated by Paata Ivanisvili
"""Local search in dimension 3: start near the extremal bodies of the paper, perturb the vertices at random, keep every improvement of the quotient, and see whether a constant is exceeded. Evidence only."""
import sys, math, time, numpy as np
sys.argv = ['x', '3', '0', '11']
exec(open(sys.path[0]+'/random_bodies.py').read().split("if __name__ == '__main__':")[0])
eta = 4/3*cd; a0 = math.acos(eta); e = .06
arc = [[math.sin(x), math.cos(x)] for x in np.linspace(-a0, a0, 9)]
S = {('go', 3): np.array([[1, 0, 0], [-1, 0, 0]]+[[x, y*math.cos(t), y*math.sin(t)] for x, y in arc for t in (-.12, .12)]),
     ('go', 0): np.array([[1, 0, 0], [-1, 0, 0]]+[[s*(1-e), z*e, e*e] for s in (-1, 1) for z in (-1, 1)]), ('bo', 0): None,
     ('sb', 0): np.array([[0, a*6, b*216.] for a in (-1, 1) for b in (-1, 1)]+[[1, 0, b*252.] for b in (-1, 1)]),
     ('gb', 0): np.array([[t, y*e*l, z*e*e*t] for t, l in ((0, 1.), (1, .45)) for y in (-1, 1) for z in (-1, 1)]+[[.02, 0, e*e*.02]]),
     ('gi', 0): np.array([[-e*e, 0, 0], [0, e*e, 0], [0, -e*e, 0]]+[[1, sy*e*e*.9, sz*e] for sy in (-1, 1) for sz in (-1, 1)]), ('bi', 0): None, ('si', 2): None, ('go', 2): None}
S[('bo', 0)] = S[('go', 0)]; S[('bi', 0)] = S[('si', 2)] = S[('gi', 0)]
names = ('width', 'diameter', 'mean width', 'R'); t0 = time.time()
for (pr, k), P in S.items():
    if P is None: continue
    C = T[pr][k]; val = lambda Q: ratios(Q)[0][pr][k]/C; Q = P.copy(); best = first = val(Q); h = .15; n = 0; sc = np.ptp(P, axis=0)+1e-9
    while n < 260 and time.time()-t0 < 60*len(S):
        n += 1; Z = Q+h*sc*rng.normal(size=Q.shape)*(rng.random(Q.shape[0]) < .35)[:, None]
        try: v = val(Z)
        except Exception: continue
        if v > best: best, Q, h = v, Z, h*1.3
        else: h = max(h*.93, 1e-5)
    print("%s,%s %-11s start %.5f, after %d steps %.5f of the constant %.5f"%(pr[0], pr[1], names[k], first, n, best, C), flush=True)
