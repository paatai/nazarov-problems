"""Numerical sanity checks of Theorems 1-3 of constructor_B.md on random dyadic weights (root R=[0,1), depth n).
Checks: Facts (a),(c) of Theorem 2, its final inequality, and both inequalities of Theorem 1
(upper bound tested against random and adversarial b_Q; lower bound via the explicit b_Q of the proof)."""
import numpy as np
from conds import averages

rng = np.random.default_rng(7)


def cascade(n, s):
    u = np.ones(1)
    for l in range(n):
        t = np.tanh(s * rng.standard_normal(2 ** l))
        new = np.empty(2 ** (l + 1)); new[0::2] = u * (1 + t); new[1::2] = u * (1 - t)
        u = new
    return u


def thm2_check(v, p):
    """Returns (LHS, RHS bound, factsOK) for root R, using level-n intervals as Q_m."""
    n = int(np.log2(len(v))); N = 2 ** n; pp = p / (p - 1)
    X = averages(v)                       # X[l][i]
    # principal intervals: gen, and pi(Q) generation for every (l,i)
    gen = {}                              # (l,i) -> generation for principal intervals
    pig = [np.zeros(2 ** l, dtype=int) for l in range(n + 1)]   # generation of pi(Q)
    piX = [np.zeros(2 ** l) for l in range(n + 1)]              # X_{pi(Q)}
    gen[(0, 0)] = 0; pig[0][0] = 0; piX[0][0] = X[0][0]
    for l in range(1, n + 1):
        for i in range(2 ** l):
            par = i // 2
            g, xF = pig[l - 1][par], piX[l - 1][par]
            if X[l][i] > 2 * xF:          # new principal interval (maximal since parent is not)
                pig[l][i], piX[l][i] = g + 1, X[l][i]
            else:
                pig[l][i], piX[l][i] = g, xF
    # maximal function (levels 0..n)
    Mv = np.zeros(N)
    for l in range(n + 1):
        Mv = np.maximum(Mv, np.repeat(X[l], 2 ** (n - l)))
    # multiplier L: sum over non-leaf Q of eps_Q (v,h_Q)h_Q ; (v,h_Q)h_Q(x)=X_{child(x)}-X_Q
    L = np.zeros(N)
    for l in range(n):
        eps = (-1.0) ** pig[l]
        child = np.repeat(X[l + 1], 2 ** (n - l - 1))
        L += np.repeat(eps * X[l], 2 ** (n - l)) * 0 + np.repeat(eps, 2 ** (n - l)) * (child - np.repeat(X[l], 2 ** (n - l)))
    XF = piX[n]                            # X_F for F = pi(leaf) i.e. the F with leaf in E_F
    leafX = X[n]
    okA = np.all(Mv <= 2 * XF * (1 + 1e-12))
    D = leafX < XF / 4
    okC = np.all(np.abs(L[D]) > 0.75 * XF[D] * (1 - 1e-12))
    return Mv, L, okA, okC


def run(p=3.0, n=10, trials=50):
    pp = p / (p - 1); r = p / 2; rp = p / (p - 2)
    worst2, worst1u, worst1l = 0.0, 0.0, 0.0
    allok = True
    for tr in range(trials):
        s = rng.uniform(0.3, 3.0)
        v = cascade(n, s); w = cascade(n, s) if tr % 2 else 1.0 / np.maximum(v, 1e-300) ** (1 / (p - 1)) * cascade(n, 0.5)
        N = len(v)
        X = averages(v); Y = averages(w)
        B1 = max(np.max(X[l] * Y[l] ** (p - 1)) for l in range(n + 1))
        Mv, L, okA, okC = thm2_check(v, p)
        allok &= okA and okC
        lhs = np.mean(Mv ** pp * w)
        rhs = 2 ** pp * (4 ** pp * B1 ** (1 / (p - 1)) * np.mean(v) + (4 / 3) ** pp * np.mean(np.abs(L) ** pp * w))
        worst2 = max(worst2, lhs / rhs)
        # Theorem 1: C_MT over all R (all levels) ; quadratic form ratio for b
        # C_MT
        CMT = 0.0
        T = X[n] * Y[n]
        for l in range(n - 1, -1, -1):
            T = np.maximum(T, np.repeat(X[l] * Y[l], 2 ** (n - l)))
            vals = (T ** rp * w).reshape(2 ** l, -1).sum(axis=1) / N
            CMT = max(CMT, float(np.max(vals / (X[l] * 2.0 ** -l))))
        # random b
        for k in range(5):
            b = [rng.exponential(1.0, 2 ** l) * rng.random() ** 4 for l in range(n + 1)]
            if k == 4:  # adversarial-ish: b_Q ~ (X_Q Y_Q)^{r'-1}
                b = [(X[l] * Y[l]) ** (rp - 1) for l in range(n + 1)]
            Bf = sum(np.repeat(b[l], 2 ** (n - l)) for l in range(n + 1))
            G = sum(np.repeat(b[l] * Y[l] ** 2, 2 ** (n - l)) for l in range(n + 1))
            ratio = np.mean(G ** r * v) ** (1 / r) / np.mean(Bf ** r * w) ** (1 / r)
            worst1u = max(worst1u, ratio / (r * CMT ** (1 / rp)))
        # lower bound: explicit b from the proof on root R gives [w,v]^2 >= ratio, check ratio^{r'} >= c*int M^{r'} w / v(R)
        Mt = np.zeros(N)
        for l in range(n + 1):
            Mt = np.maximum(Mt, np.repeat(X[l] * Y[l], 2 ** (n - l)))
        I_root = np.mean(Mt ** rp * w) / np.mean(v)
        bQ = [np.zeros(2 ** l) for l in range(n + 1)]
        kmin = int(np.floor(np.log2(X[0][0] * Y[0][0]))) - 60
        kmax = int(np.ceil(np.log2(Mt.max()))) + 1
        for kk in range(kmin, kmax):
            thr = 2.0 ** kk
            covered = np.zeros(N, dtype=bool)
            for l in range(n + 1):
                sel = X[l] * Y[l] > thr
                blk = covered.reshape(2 ** l, -1).any(axis=1)
                newmax = sel & ~blk
                bQ[l][newmax] += 2.0 ** (kk * (rp - 1))
                covered |= np.repeat(newmax, 2 ** (n - l))
        Bf = sum(np.repeat(bQ[l], 2 ** (n - l)) for l in range(n + 1))
        G = sum(np.repeat(bQ[l] * Y[l] ** 2, 2 ** (n - l)) for l in range(n + 1))
        ratio = np.mean(G ** r * v) ** (1 / r) / np.mean(Bf ** r * w) ** (1 / r)   # <= [w,v]^2
        c = ((1 - 2 ** (1 - rp)) / 2 ** rp) ** rp
        worst1l = max(worst1l, c * I_root / ratio ** rp)   # must be <= 1
    print(f"p={p} n={n}: facts(a),(c) ok={allok}; max LHS/RHS Thm2={worst2:.3f} (<=1); "
          f"max ratio/(r C_MT^(1/r')) Thm1 upper={worst1u:.3f} (<=1); max c*I/[test]^{{r'}} Thm1 lower={worst1l:.3f} (<=1)")


if __name__ == "__main__":
    for p in [2.5, 3.0, 4.0, 6.0]:
        run(p=p, n=10, trials=40)
