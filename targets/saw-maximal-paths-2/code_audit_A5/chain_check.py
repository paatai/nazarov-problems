# Curated by Paata Ivanisvili
# Audit A5: the chain y_0,...,y_J in the proof of Lemma 5.2 of constructor_A_part5.md (own program).
# Random nearest-neighbour walks from b to the first site at maximum distance < 10 from the complement of b*; many of them wind and return.
# Checked: |y_{j+1}-y_j|_1 = 19, all mutual l^1-distances >= 19, J >= M/5, and all sites x_0,...,x_h have distance >= 10 from the complement of b*.
import random
import numpy as np

random.seed(7)
tests = 0
smallest = None
for d in (2, 3, 4, 6):
    for M in (150, 200, 260):
        for rep in range(12):
            lo, hi = -4 * M, 5 * M - 1                       # b* = [lo,hi]^d, b = [0,M-1]^d
            dist = lambda x: min(min(c - lo, hi - c) for c in x) + 1   # maximum distance from the complement of b*
            x = [random.randrange(M) for _ in range(d)]
            assert dist(x) >= 4 * M + 1
            drift = random.choice([0.03, 0.05, 0.2, 0.6, 1.0])
            axis, sign = random.randrange(d), random.choice([1, -1])
            path = [tuple(x)]
            while dist(x) >= 10:
                if random.random() < drift:
                    i, s = axis, sign
                else:
                    i, s = random.randrange(d), random.choice([1, -1])
                x[i] += s
                path.append(tuple(x))
            h = len(path) - 2                                # x_{h+1} is the first site at distance < 10
            assert all(dist(z) >= 10 for z in path[: h + 1]) and dist(path[h + 1]) == 9
            l1 = lambda a, b: sum(abs(p - q) for p, q in zip(a, b))
            arr = np.array(path[:h], dtype=np.int64)             # x_0,...,x_{h-1}
            y, k = [path[0]], 0
            while True:
                last = int(np.nonzero(np.abs(arr - np.array(y[-1])).sum(axis=1) <= 18)[0].max())   # largest index <= h-1
                assert last >= k
                if last < h - 1:
                    k = last + 1
                    y.append(path[k])
                else:
                    break
            J = len(y) - 1
            assert all(l1(y[j], y[j + 1]) == 19 for j in range(J))
            Y = np.array(y, dtype=np.int64)
            assert all(np.abs(Y[:i] - Y[i]).sum(axis=1).min() >= 19 for i in range(1, J + 1))
            assert 19 * J + 20 >= l1(path[h + 1], path[0]) >= 4 * M - 9
            assert J >= M / 5
            smallest = min(smallest, J * 5 / M) if smallest else J * 5 / M
            tests += 1
print("walks tested:", tests, " all statements on the chain hold; smallest value of 5J/M:", round(smallest, 3))
