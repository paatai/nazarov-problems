"""Sample uniform configurations and tabulate skeleton types.

usage: python3 run.py N n seed out.json [mode]
mode 'uniform' (default): a_i i.i.d. uniform on S^2.
mode 'cluster': a_1..a_k (k random in 2..N) uniform in a spherical cap of random small radius, the rest
uniform (an absolutely continuous law, used only to explore rare types; frequencies are not those of
the uniform model).
"""
import sys, json, time
import numpy as np
from skel import random_config, skeleton


def cluster_config(N, rng):
    A = random_config(N, rng)
    k = int(rng.integers(2, N + 1))
    c = A[0]
    rad = 10 ** rng.uniform(-2, -0.3)
    for i in range(1, k):
        v = rng.standard_normal(3); v -= c * np.dot(v, c); v /= np.linalg.norm(v)
        t = rad * np.sqrt(rng.uniform())
        A[i] = np.cos(t) * c + np.sin(t) * v
    return A


def main():
    N, n, seed, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    mode = sys.argv[5] if len(sys.argv) > 5 else 'uniform'
    types = {}
    fails = []
    Mhist = {}
    nls = 0
    nd2 = 0
    namb = 0
    t0 = time.time()
    for it in range(n):
        rng = np.random.default_rng([seed, it])
        A = random_config(N, rng) if mode == 'uniform' else cluster_config(N, rng)
        try:
            r = skeleton(A, rng)
        except Exception as e:  # numerical failure
            r = None
        if r is None or not r['labels_ok']:
            fails.append(it)
            continue
        key = str(list(r['code']))
        if r['ambiguous']:
            namb += 1
        Mhist[r['M']] = Mhist.get(r['M'], 0) + 1
        d2 = int((r['deg'] == 2).sum())
        nls += r['loop_saddles'] > 0
        nd2 += d2 > 0
        if key not in types:
            types[key] = dict(count=0, M=int(r['M']), deg=sorted(int(x) for x in r['deg']),
                              face_deg=[int(x) for x in r['face_deg']], loops=int(r['loops']),
                              loop_saddles=int(r['loop_saddles']), deg2=d2, example=[seed, it],
                              min_margin=1.0, A=np.round(A, 12).tolist())
        T = types[key]
        T['count'] += 1
        margin = float(np.min(np.abs(r['rps'] - 1.0)))
        if margin > T['min_margin'] or T['count'] == 1:
            # keep the most robust example (largest distance of all |R'| from 1)
            if margin >= T.get('best_margin', -1):
                T['best_margin'] = margin
                T['example'] = [seed, it]
                T['A'] = np.round(A, 12).tolist()
        T['min_margin'] = min(T['min_margin'], margin)
        if (it + 1) % 1000 == 0:
            print(N, it + 1, len(types), len(fails), round(time.time() - t0, 1), flush=True)
    res = dict(N=N, n=n, seed=seed, mode=mode, fails=len(fails), fail_ids=fails[:50], Mhist=Mhist,
               n_loop_saddle=int(nls), n_deg2=int(nd2), n_ambiguous=namb, time=time.time() - t0,
               types=dict(sorted(types.items(), key=lambda kv: -kv[1]['count'])))
    json.dump(res, open(out, 'w'), indent=0)


if __name__ == '__main__':
    main()
