# Curated by Paata Ivanisvili
# Theorem 1 on small discrete examples.  K = [0,1], C = union of closed intervals (cells), w = density constant on 12 base cells.
# LP(k): sup of int g dw over functions 0 <= g <= 1_{K\C}, constant on the cells of length 1/(12k), with |g-mass of [x,y]| <= delta |x-y| for all x in C, y in K.
# IP(k): the same with g in {0,1}, i.e. honest sets A (unions of cells) in A(C).  DUAL(k): min of delta|m| + (w - lam_m)_+(K\C), m on the segments from C to cell ends, solved as a separate LP.
# Theorem 1: LP = DUAL, and IP increases to the same value for k -> infinity.
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
def setup(rng, base=12):
    inC = np.zeros(base, bool); i = rng.integers(0, base); inC[i] = True
    if rng.random() < .7: inC[rng.integers(0, base)] = True
    return inC, rng.random(base)**2*2, rng.choice([.1, .25, .4, .6, .85])
def rows(inC, k):            # constraints: x = end point of a component of C (or any grid point of C), y = grid point
    base = len(inC); N = base*k; c = np.repeat(inC, k); pts = [j for j in range(N+1) if (j < N and c[j]) or (j > 0 and c[j-1])]; A = []
    for x in pts:
        if 0 < x < N and c[x-1] and c[x]: continue         # interior points of C give weaker conditions than the ends
        for y in range(N+1):
            if y != x: v = np.zeros(N); v[min(x, y):max(x, y)] = 1/abs(x-y); A.append(v)
    return np.array(A), c
if __name__ == '__main__':
    rng = np.random.default_rng(104); worst = 0
    for case in range(12):
        inC, w0, dl = setup(rng); out = []
        for k in (1, 2, 4, 8):
            A, c = rows(inC, k); N = len(c); w = np.repeat(w0, k)/N; ub = (~c).astype(float)
            lp = linprog(-w, A_ub=A, b_ub=np.full(len(A), dl), bounds=list(zip(np.zeros(N), ub))); v = -lp.fun
            # dual: variables m_J >= 0, s_i >= 0 (i outside C): min dl sum m + sum s, s_i + sum_J m_J A_Ji >= w_i outside C
            free = np.where(~c)[0]; du = linprog(np.r_[np.full(len(A), dl), np.ones(len(free))], A_ub=-np.hstack([A[:, free].T, np.eye(len(free))]), b_ub=-w[free], bounds=(0, None))
            ip = milp(-w, constraints=LinearConstraint(A, -np.inf, dl+1e-12), bounds=Bounds(0, ub), integrality=np.ones(N), options=dict(time_limit=6))
            worst = max(worst, abs(v-du.fun)); out.append((v, -ip.fun if ip.fun is not None else np.nan))
        print('case %2d, delta = %.2f, |C| = %.3f:  LP: %s;  sets: %s' % (case, dl, inC.mean(), ' '.join('%.4f' % a for a, b in out), ' '.join('%.4f' % b for a, b in out)), flush=True)
    print('max |LP - DUAL| = %.1e' % worst)
