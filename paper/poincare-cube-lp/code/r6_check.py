"""R6 sanity check (exhaustive, floating point): all f:{-1,1}^n -> {-1,1}, n<=4.
(a) Kahn-Park: E[h_A^beta 1_A] >= 2 mu (1-mu), beta = log2(3/2), A = {f=1};
(b) R6:  E|grad f|^p >= 1 - |E f|^p  for p on a grid of [2 beta, 2];
(c) how far below 2*beta the Boolean inequality survives on these small cubes."""
import itertools
import math
import numpy as np

beta = math.log2(1.5)


def run(n):
    N = 2 ** n
    X = np.array(list(itertools.product([0, 1], repeat=n)))
    nb = np.array([[int("".join(map(str, np.where(np.arange(n) == j, 1 - x, x))), 2) for j in range(n)] for x in X])
    ids = np.array([int("".join(map(str, x)), 2) for x in X])
    order = np.argsort(ids)
    nb = nb[order]  # row i = vertex with integer label i
    worst_kp, worst_r6 = np.inf, np.inf
    ps = np.linspace(2 * beta, 2, 41)
    pmin_ok = 2 * beta
    lowp = np.linspace(0.8, 2 * beta, 80)
    fail_low = []
    for mask in range(1, 2 ** N - 1):
        A = np.array([(mask >> i) & 1 for i in range(N)], dtype=bool)
        h = np.sum(A[nb] != A[:, None], axis=1)
        mu = A.mean()
        kp = np.mean(np.where(A, h, 0) ** beta) - 2 * mu * (1 - mu)
        worst_kp = min(worst_kp, kp)
        Ef = 2 * mu - 1
        vals = np.array([np.mean(h ** (p / 2)) - (1 - abs(Ef) ** p) for p in ps])
        worst_r6 = min(worst_r6, vals.min())
        lv = np.array([np.mean(h ** (p / 2)) - (1 - abs(Ef) ** p) for p in lowp])
        if (lv < -1e-12).any():
            fail_low.append(lowp[np.where(lv < -1e-12)[0].max()])
    return worst_kp, worst_r6, (max(fail_low) if fail_low else None)


if __name__ == "__main__":
    for n in [1, 2, 3, 4]:
        a, b, c = run(n)
        print(f"n={n}: min KP slack = {a:+.3e}; min over f, p in [2beta,2] of E|grad f|^p-(1-|Ef|^p) = {b:+.3e}; "
              f"largest grid p<2beta with a Boolean violation: {c}", flush=True)
