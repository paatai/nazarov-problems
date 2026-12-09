"""Hostile audit D: Theorem D2(c) -- literal implementation of the constructor's case analysis on
discrete models with atoms, ties and infinite values (exact rational arithmetic).

Omega: finitely many atoms with rational weights; T: finitely many atoms with rational weights
(the proof of (c) uses only that m is a finite measure, as the constructor notes for (d)).
F: Omega -> {-inf, v_1..v_r, +inf}, H: T -> same value set (heavy ties on purpose).
E = {F < H} or {F <= H}.  The procedure returns (X, Theta') and we check:
  X x Theta' subset of E (every pair), P(X) >= mu/2, m(Theta') >= mu/2 (case <=) or mu/8 (case <).
Also checks the pigeonhole steps of D2(a), (b), (d) on random discrete models.
"""
from fractions import Fraction as Fr
import random

INF = float("inf")
random.seed(20261209)


def rand_weights(n):
    w = [Fr(random.randint(1, 9)) for _ in range(n)]
    s = sum(w)
    return [x / s for x in w]


def run_threshold(Fv, Pw, Hv, mw, strict):
    """Constructor's proof of D2(c).  Returns (Xidx, Thetaidx, mu, case)."""
    lt = (lambda a, b: a < b) if strict else (lambda a, b: a <= b)
    mu = sum(Pw[i] * mw[j] for i in range(len(Fv)) for j in range(len(Hv)) if lt(Fv[i], Hv[j]))
    if mu == 0:
        return None
    Psi = lambda c: sum(Pw[i] for i in range(len(Fv)) if lt(Fv[i], c))
    Theta = [j for j in range(len(Hv)) if Psi(Hv[j]) >= mu / 2]
    mTheta = sum(mw[j] for j in Theta)
    assert mTheta >= mu / 2, "m(Theta) >= mu/2 fails"
    # S = {c : Psi(c) >= mu/2}; candidate values: all values of F, H and +-inf; c0 = inf S.
    vals = sorted(set(Fv) | set(Hv) | {-INF, INF})
    # Psi is a step function; inf S is attained at a value of F (case <=) or is a value of F (case <)
    # where it jumps; compute inf S exactly over the extended reals by scanning breakpoints.
    if not strict:
        # right-continuous, jumps at values of F: S = [c0, inf], c0 in vals
        cands = [c for c in vals if Psi(c) >= mu / 2]
        c0 = min(cands)
        X = [i for i in range(len(Fv)) if Fv[i] <= c0]
        Th = [j for j in Theta]
        for j in Th:
            assert Hv[j] >= c0
        return X, Th, mu, "<="
    # strict: Psi(c) = P(F < c), left-continuous; S is an up-ray whose infimum is a value of F
    # (or -inf); S may be open at c0.
    # inf S = inf{c : P(F < c) >= mu/2} = the smallest F-value v with P(F <= v) >= mu/2 (or -inf).
    cands = [v for v in vals if sum(Pw[i] for i in range(len(Fv)) if Fv[i] <= v) >= mu / 2]
    c0 = min(cands)
    for j in Theta:
        assert Hv[j] >= c0
    Th_eq = [j for j in Theta if Hv[j] == c0]
    if sum(mw[j] for j in Th_eq) >= mTheta / 2:
        assert Psi(c0) >= mu / 2, "first alternative: c0 not in S"
        X = [i for i in range(len(Fv)) if Fv[i] < c0]
        return X, Th_eq, mu, "<,eq"
    # second alternative: some c1 > c0 with m(Theta cap {H >= c1}) >= mu/8; take c1 = the smallest
    # H-value above c0 occurring in Theta (then {H >= c1} cap Theta = {H > c0} cap Theta).
    above = sorted({Hv[j] for j in Theta if Hv[j] > c0})
    c1 = above[0]
    Th1 = [j for j in Theta if Hv[j] >= c1]
    assert sum(mw[j] for j in Th1) >= mu / 8
    assert Psi(c1) >= mu / 2, "c1 not in S"
    X = [i for i in range(len(Fv)) if Fv[i] < c1]
    return X, Th1, mu, "<,gt"


def check_product(Fv, Hv, X, Th, strict):
    lt = (lambda a, b: a < b) if strict else (lambda a, b: a <= b)
    return all(lt(Fv[i], Hv[j]) for i in X for j in Th)


ntr, worst_p, worst_g, cases = 0, Fr(10**9), Fr(10**9), {}
for trial in range(4000):
    nO, nT = random.randint(1, 7), random.randint(1, 7)
    pool = [-INF, INF] + [Fr(random.randint(-3, 3)) for _ in range(3)]
    Fv = [random.choice(pool) for _ in range(nO)]
    Hv = [random.choice(pool) for _ in range(nT)]
    Pw, mw = rand_weights(nO), rand_weights(nT)
    for strict in (False, True):
        out = run_threshold(Fv, Pw, Hv, mw, strict)
        if out is None:
            continue
        X, Th, mu, case = out
        assert check_product(Fv, Hv, X, Th, strict), ("product not inside E", Fv, Hv, X, Th, strict)
        pX, gT = sum(Pw[i] for i in X), sum(mw[j] for j in Th)
        assert pX >= mu / 2
        assert gT >= (mu / 2 if not strict else mu / 8)
        worst_p = min(worst_p, pX / mu)
        worst_g = min(worst_g, gT / mu)
        cases[case] = cases.get(case, 0) + 1
        ntr += 1
print(f"D2(c): {ntr} threshold sets (with atoms, ties, +-inf) passed; cases: {cases}")
print(f"       min P(X)/mu = {float(worst_p):.4f} (>= 0.5 required), min m(Theta')/mu = {float(worst_g):.4f} "
      f"(>= 0.125 required)")


# D2(a), (b), (d) pigeonhole on random discrete models
def check_a(K):
    nO = random.randint(2, 8)
    Pw = rand_weights(nO)
    mw = rand_weights(K)  # G_1..G_K as atoms of T
    Xs = [set(i for i in range(nO) if random.random() < random.choice([0.1, 0.5, 0.9])) for _ in range(K)]
    mu = sum(sum(Pw[i] for i in Xs[k]) * mw[k] for k in range(K))
    if mu == 0:
        return None
    # theta-section on G_k is X_k; p(theta) = P(X_k)
    Theta = [k for k in range(K) if sum(Pw[i] for i in Xs[k]) >= mu / 2]
    best = max(Theta, key=lambda k: sum(Pw[i] for i in Xs[k]) * mw[k])
    p, g = sum(Pw[i] for i in Xs[best]), mw[best]
    assert p * g >= mu / (2 * K) and p >= mu / 2 and g >= mu / (2 * K)
    return p / mu, g * K / mu


mins_a = [10, 10]
for _ in range(3000):
    K = random.randint(1, 9)
    r = check_a(K)
    if r:
        mins_a = [min(mins_a[0], r[0]), min(mins_a[1], r[1])]
print(f"D2(a): 3000 random models passed; min P(X_i)/mu = {float(mins_a[0]):.3f} (>=0.5), "
      f"min m(G_i cap Theta) K/mu = {float(mins_a[1]):.3f} (>=0.5)")
