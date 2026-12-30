# Curated by Paata Ivanisvili
# N121, audit 1: exhaustive search over the three contact vertices (up to reflection) for polygons with m fixed normals, cases 2, 3, 4,
# several random starts each; afterwards refinement on finer grids near the best triples.
import numpy as np, sys, itertools, time
import opt_edges as oe
case, m, part, parts, starts = [int(a) for a in sys.argv[1:6]]
F = oe.setup(case, m); rng = np.random.default_rng(100*part+case)
tr = sorted({min(t, tuple(sorted((1-i) % m for i in t))) for t in itertools.combinations(range(m), 3)}); tr = tr[part::parts]
res = []; t0 = time.time()
for t in tr:
    b = (-1, None)
    for s in range(starts):
        try: v = oe.solve(F, case, m, t, rng, it=120)
        except Exception: continue
        if np.isfinite(v[0]) and v[0] > b[0]: b = (v[0], v[1])
    res.append((b[0], t))
res.sort(reverse=True)
print(f'case ({case}) m={m} part {part}/{parts}: {len(tr)} triples, {time.time()-t0:.0f}s; claimed {oe.CLAIM[case]:.6f}; best: '+'; '.join(f'{v:.6f} {t}' for v, t in res[:4]), flush=True)
