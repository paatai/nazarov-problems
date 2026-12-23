# Curated by Paata Ivanisvili
"""Distribution of N(f_n) for small n (Morse count): n=1,2 constant, parity of N equals parity of n."""
from collections import Counter
import numpy as np
from charts import Atlas, Fast

rng = np.random.default_rng(12)
for n, k in ((1, 20), (2, 60), (3, 150), (4, 150), (5, 100), (6, 100), (8, 60), (11, 40)):
    At = Atlas(n)
    L = []; bad = 0
    for _ in range(k):
        N, ok = Fast(At, At.S.random(rng)).count()
        if ok:
            L.append(int(N))
        else:
            bad += 1
    L = np.array(L)
    print("n=%d: mean %.2f (%.4f n^2), var %.3f (%.4f n^2), parity ok %s, not ok %d, values %s" % (
        n, L.mean(), L.mean() / n ** 2, L.var(), L.var() / n ** 2, bool(((L - n) % 2 == 0).all()), bad,
        sorted(Counter(L.tolist()).items())), flush=True)
