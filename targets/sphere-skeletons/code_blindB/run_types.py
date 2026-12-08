"""Skeleton types for random configurations, with emphasis on the two-maxima region (evidence only)."""
import sys
import numpy as np
from core import crit_w, c_of_config, s2_to_chart
from skeleton import skeleton, classify

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 200
mode = sys.argv[3] if len(sys.argv) > 3 else 'omega'
res = {}
examples = {}
done = 0
while done < n:
    if mode == 'uniform':
        X = rng.normal(size=(3, 3)); X /= np.linalg.norm(X, axis=1)[:, None]
        a = np.array([s2_to_chart(x) for x in X])
        zc, t = c_of_config(a)
    else:
        # random parameter in the chamber, biased to small t (degenerate configurations) and to Omega
        th = rng.uniform(0, np.pi / 3); rho = rng.uniform(0, 1); t = np.exp(rng.uniform(np.log(1e-3), 0))
        if rho * rho + t * t >= 1:
            continue
        zc = rho * np.exp(1j * th)
        cw = crit_w(zc, t)
        if sum(1 for (_, m) in cw if m < 1) != 2:
            continue
    sk = skeleton(zc, t)
    typ = classify(sk)
    key = (typ, tuple(sorted(sk['dual'])) if sk else None)
    res[typ] = res.get(typ, 0) + 1
    if typ not in examples:
        examples[typ] = (zc, t)
    done += 1
print(res)
print(examples)
