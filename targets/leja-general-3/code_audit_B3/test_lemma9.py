# Curated by Paata Ivanisvili
# Lemma 9 and (2.1): exact hitting distributions of the chain with the generator -L^{1+s} on finite models.
#   cost_i = E f_{x_i}(Z_{T_{i+1}}) - f_{x_i}(y),  p_i = P(Z_{T_i} = x_i),  r = rho(x_i, E_{i+1}),  t = rho(x_i, y).
# Printed: sum over i of (cost_i + ell p_i)^+ (should grow linearly in the generation m, i.e. like log(1/delta)), and the largest t/r with a
# positive value of cost_i + ell p_i (Lemma 9: bounded independently of m and of the order of the nodes).
import sys
import numpy as np
from cantor import Model, points_line, points_four

rng = np.random.default_rng(3)


def leja(M, start):
    """tau = 1 Leja order on the finite set"""
    s = M.F[:, start].copy(); left = np.ones(M.n, bool); left[start] = False; order = []
    for _ in range(M.n - 1):
        k = np.argmax(np.where(left, s, -np.inf)); order.append(k); left[k] = False; s += M.F[:, k]
    return np.array(order)


def run(M, A, y, order, ell):
    n = len(order)
    tot, worst, wc, cnt = 0.0, 0.0, 0.0, 0
    pi_next = None
    for i in range(n - 1, -1, -1):              # E_i = order[i:]
        E = order[i:]
        U = np.concatenate([[y], order[:i]])
        v = np.linalg.solve(A[np.ix_(U, U)].T, np.eye(len(U))[0])
        pi = -v @ A[np.ix_(U, E)]
        if pi_next is not None:
            X = order[i]; En = order[i + 1:]
            c = pi_next @ M.F[En, X] - M.F[y, X] + ell * pi[0]
            r = M.rho[X, En].min(); t = M.rho[X, y]
            if c > 1e-12:
                tot += c; cnt += 1
                worst = max(worst, t / r)
            wc = max(wc, c)
        pi_next = pi
    return tot, worst, wc, cnt


for name, mk, ms, s in (('line, ratio 1/4', lambda m: points_line(0.25, m), range(3, 9), 0.2),
                        ('line, ratio 1/3', lambda m: points_line(1 / 3, m), range(3, 9), 0.2),
                        ('four corners, ratio 0.20', lambda m: points_four(0.20, m), range(2, 5), 0.05)):
    for ell in (0.0, 1.0):
        print(f'{name}, s = {s}, ell = {ell}:   entries: sum of the positive parts / largest t/r with a positive value / number of them')
        for m in ms:
            M = Model(*mk(m))
            Jm = M.J(s)[~np.eye(M.n, dtype=bool)].min()
            A = M.generator(s)
            y = int(rng.integers(M.n)); oth = np.array([k for k in range(M.n) if k != y])
            d = np.abs(M.x[oth] - M.x[y])
            orders = {'random': rng.permutation(oth), 'lexicographic': oth, 'near first': oth[np.argsort(d)], 'far first': oth[np.argsort(-d)],
                      'Leja': leja(M, y)}
            line = f'  m = {m}, {M.n:4d} points, min J = {Jm:.2f}: '
            for nm, o in orders.items():
                a, b, c, k = run(M, A, y, o, ell)
                line += f' {nm} {a:.2f}/{b:.1f}/{k};'
            print(line); sys.stdout.flush()
