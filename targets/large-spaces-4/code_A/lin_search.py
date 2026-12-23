# Curated by Paata Ivanisvili
# LIN: M real m x m, unit diagonal, operator norm <= C.  R(M) = min{ |x|_inf : |(Mx)_j| >= 1 for all j }.
# Duality: 1/R(M) = max_s min_{b in simplex} |M^T (s b)|_1  (s = sign pattern).
# Search for M with large R(M) by monotone alternating minimisation of 1/R.
import sys, itertools, numpy as np, cvxpy as cp, time
from scipy.optimize import linprog

def orth(m):
    return [np.array((1,)+t) for t in itertools.product((1,-1), repeat=m-1)]

def inner(M, s):
    m = M.shape[0]
    A = M.T * s            # A b = M^T (s b)
    # min sum u : -u <= A b <= u, b in simplex
    c = np.r_[np.zeros(m), np.ones(m)]
    Aub = np.block([[A, -np.eye(m)], [-A, -np.eye(m)]])
    r = linprog(c, A_ub=Aub, b_ub=np.zeros(2*m), A_eq=[np.r_[np.ones(m), np.zeros(m)]], b_eq=[1], bounds=[(0, None)]*(2*m), method='highs')
    return r.fun, r.x[:m]

def value(M, S):
    out = [inner(M, s) for s in S]
    return max(o[0] for o in out), out

def step(M0, S, bs, C, rad):
    # joint first-order step in (M, b_s): the bilinear term dM^T s(b-b_s) is dropped
    m = M0.shape[0]; k = len(S)
    D = cp.Variable((m, m)); t = cp.Variable(); B = cp.Variable((m, k), nonneg=True)
    Sg = np.array(S).T.astype(float)
    X0 = Sg*np.array(bs).T
    cons = [cp.diag(D) == 0, cp.sigma_max(M0+D) <= C, cp.sum(B, axis=0) == 1, cp.abs(D) <= rad,
            cp.sum(cp.abs(M0.T @ cp.multiply(Sg, B) + D.T @ X0), axis=0) <= t]
    p = cp.Problem(cp.Minimize(t), cons)
    p.solve(solver=cp.CLARABEL)
    return M0+D.value, t.value

def run(m, C, seed, iters=60):
    rng = np.random.default_rng(seed)
    S = orth(m)
    A = rng.normal(size=(m, m)); np.fill_diagonal(A, 0)
    A = A/np.linalg.norm(A, 2)*(C-1)*rng.uniform(0.5, 1)
    M = np.eye(m)+A
    f, out = value(M, S); rad = 0.5; last = f
    for k in range(iters):
        try:
            M1, t = step(M, S, [o[1] for o in out], C, rad)
        except Exception as e:
            break
        if M1 is None: break
        np.fill_diagonal(M1, 1)
        f1, out1 = value(M1, S)
        if f1 < f-1e-7:
            M, f, out = M1, f1, out1
        else:
            rad /= 3
            if rad < 1e-3: break
    return f, M

if __name__ == '__main__':
    m = int(sys.argv[1]); C = float(sys.argv[2]); n = int(sys.argv[3])
    best = 9; t0 = time.time()
    for sd in range(n):
        f, M = run(m, C, sd)
        if f < best-1e-6:
            best = f; BM = M
            print(f'm={m} C={C} seed={sd} R={1/f:.5f} time={time.time()-t0:.0f}', flush=True)
    np.set_printoptions(precision=4, suppress=True, linewidth=150)
    print(BM); print('norm', np.linalg.norm(BM, 2))
