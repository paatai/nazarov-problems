"""Numerical checks of Lemma 4.3 (Carleson constant <= 32 inside Y-coronas), Proposition 4.4 (for R = root),
and the entropy identity used in Corollary 4.5, on random dyadic cascades."""
import numpy as np
from conds import averages, jumps

rng = np.random.default_rng(11)


def cascade(n, s):
    u = np.ones(1)
    for l in range(n):
        t = 0.98 * np.tanh(s * rng.standard_normal(2 ** l))
        new = np.empty(2 ** (l + 1)); new[0::2] = u * (1 + t); new[1::2] = u * (1 - t)
        u = new
    return u


def coronas(Y, n):
    """top[l][i] = (level, index) of the corona top G with I in cor(G); kappa[l][i]."""
    top = [np.zeros((2 ** l, 2), dtype=int) for l in range(n + 1)]
    kap = [np.zeros(2 ** l, dtype=int) for l in range(n + 1)]
    for l in range(1, n + 1):
        for i in range(2 ** l):
            gl, gi = top[l - 1][i // 2]
            YG = Y[gl][gi]
            if Y[l][i] > 2 * YG or Y[l][i] < 0.5 * YG:
                top[l][i] = (l, i)
                kap[l][i] = kap[l - 1][i // 2] + (1 if (Y[l][i] > 2 * YG or not UP_ONLY) else 0)
            else:
                top[l][i] = (gl, gi); kap[l][i] = kap[l - 1][i // 2]
    return top, kap


def check(p=3.0, n=10, theta=0.7):
    v = cascade(n, rng.uniform(0.5, 3)); w = cascade(n, rng.uniform(0.5, 3))
    N = 2 ** n
    X, Y = averages(v), averages(w)
    dY = jumps(Y)
    top, kap = coronas(Y, n)
    # Lemma 4.3: for each I0 in cor(G): sum_{I in cor(G), I subseteq I0} q_I^2 w(I) <= 32 w(I0)
    worst43 = 0.0
    S = [np.zeros(2 ** l) for l in range(n + 1)]   # S[l][i] = sum over I in cor(top(l,i)), I subseteq (l,i)
    for l in range(n - 1, -1, -1):
        for i in range(2 ** l):
            s = (dY[l][i] / Y[l][i]) ** 2 * Y[l][i] * 2.0 ** -l
            for c in (2 * i, 2 * i + 1):
                if tuple(top[l + 1][c]) == tuple(top[l][i]):
                    s += S[l + 1][c]
            S[l][i] = s
            worst43 = max(worst43, s / (Y[l][i] * 2.0 ** -l))
    # Prop 4.4 at R = root
    rp = p / (p - 2)
    Lsum = np.zeros(N); Csup = np.zeros(N)
    for l in range(n):
        Lsum += np.repeat(dY[l] ** 2 * X[l] / Y[l], 2 ** (n - l))
    for l in range(n + 1):
        Csup = np.maximum(Csup, np.repeat(X[l] * Y[l] * theta ** (-kap[l].astype(float)), 2 ** (n - l)))
    const = (96 if UP_ONLY else 32) * rp / (1 - theta)
    lhs = np.mean(Lsum ** rp * w); rhs = const ** rp * np.mean(Csup ** rp * w)
    # Carleson constant of alpha_I = q_I^2 theta^kappa(I) w.r.t. w, at every J (finite depth)
    A = [np.zeros(2 ** l) for l in range(n + 1)]
    worstC = 0.0
    for l in range(n - 1, -1, -1):
        own = (dY[l] / Y[l]) ** 2 * Y[l] * 2.0 ** -l * theta ** kap[l].astype(float)
        A[l] = own + A[l + 1][0::2] + A[l + 1][1::2]
        ratio = A[l] / (theta ** kap[l].astype(float) * Y[l] * 2.0 ** -l)
        worstC = max(worstC, float(np.max(ratio)))
    global WORSTC
    WORSTC = max(WORSTC, worstC)
    # entropy identity at root
    ent = np.mean(w * np.log(w / Y[0][0]))
    phi = lambda a: 0.5 * ((1 + a) * np.log1p(a) + (1 - a) * np.log1p(-a))
    ssum = sum(np.sum(Y[l] * 2.0 ** -l * phi(dY[l] / Y[l] / 2)) for l in range(n))
    return worst43, lhs / rhs, abs(ent - ssum) / max(ent, 1e-300), np.max(kap[n])


UP_ONLY = False
WORSTC = 0.0

if __name__ == "__main__":
    for UP_ONLY in (False, True):
        WORSTC = 0.0
        res = [check(p=p) for p in [2.5, 3.0, 4.0] for _ in range(15)]
        bound = (96 if UP_ONLY else 32) / (1 - 0.7)
        print(f"UP_ONLY={UP_ONLY}: max Lemma4.3 ratio (<=32): {max(r[0] for r in res):.3f}; "
              f"max Carleson const of q^2 theta^kappa: {WORSTC:.3f} (<= {bound:.1f} relative to theta^kappa(J) w(J)); "
              f"max Prop LHS/RHS (<=1): {max(r[1] for r in res):.2e}; "
              f"entropy rel.err {max(r[2] for r in res):.1e}; max kappa {max(r[3] for r in res)}")
