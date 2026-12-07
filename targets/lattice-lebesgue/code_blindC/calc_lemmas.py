"""Numerical checks (evidence only) of the elementary sum lemmas used in blind_reconstruction_C.md.

Lemma A: for lam > 0, J >= 1:  sum_{i=1}^J ln+(lam*i)/i >= (1/2)[ln+^2(lam*(J+1)) - ln^2(e+lam)].
Lemma B: for lam > 0, integer q >= 1, J >= 1:
         sum_{i=1}^J ln+(lam*i - q + 1)/i >= (1/2)[ln+^2(lam*(J+1)/2) - ln^2(q+e+lam)].
Right angle chain: for r > 4, with I+1 = floor((r-4)/3):
         (1/4) sum_{i=1}^{I} ln+(i)/(i+1) >= (1/16)[ln+^2(floor((r-4)/3)) - ln^2(e+1)]
                                          >= (1/16)[ln+^2(0.0318 r) - 2.41]   (claimed form).
"""
import math
import numpy as np

E = math.e


def lnp(x):
    return np.log(np.maximum(x, 1.0))


def check_A():
    worst = np.inf
    for lam in np.concatenate([np.geomspace(1e-3, 1e3, 400), [1.0, 2.0, E, E - 1e-9, 2 * E]]):
        i = np.arange(1, 20001, dtype=float)
        partial = np.cumsum(lnp(lam * i) / i)
        J = i
        rhs = 0.5 * (lnp(lam * (J + 1)) ** 2 - math.log(E + lam) ** 2)
        worst = min(worst, float(np.min(partial - rhs)))
    return worst


def check_B():
    worst = np.inf
    arg = None
    for q in range(1, 40):
        for lam in np.concatenate([np.geomspace(1e-3, 1e3, 300), [2 * E, 2 * E - 1e-9, 2 * (q - 1) + 1e-9]]):
            i = np.arange(1, 20001, dtype=float)
            partial = np.cumsum(lnp(lam * i - q + 1) / i)
            rhs = 0.5 * (lnp(lam * (i + 1) / 2) ** 2 - math.log(q + E + lam) ** 2)
            d = float(np.min(partial - rhs))
            if d < worst:
                worst, arg = d, (q, lam, int(np.argmin(partial - rhs)) + 1)
    return worst, arg


def check_right_angle(rmax=2.0e6):
    worst_claim = np.inf
    worst_mid = np.inf
    i = np.arange(1, int(rmax) // 3 + 5, dtype=float)
    partial = np.concatenate([[0.0], np.cumsum(lnp(i) / (i + 1))])
    for r in np.concatenate([np.arange(4.01, 3000, 0.37), np.geomspace(3000, rmax, 2000)]):
        Ip1 = math.floor((r - 4) / 3)
        I = Ip1 - 1
        if I < 0:
            continue
        lhs = 0.25 * partial[I]
        mid = (1 / 16) * (max(math.log(max(Ip1, 1)), 0) ** 2 - math.log(E + 1) ** 2)
        claim = (1 / 16) * (max(math.log(0.0318 * r), 0) ** 2 - 2.41)
        worst_mid = min(worst_mid, lhs - mid)
        worst_claim = min(worst_claim, mid - claim)
    return worst_mid, worst_claim


if __name__ == "__main__":
    print("Lemma A: min(LHS-RHS) =", check_A())
    print("Lemma B: min(LHS-RHS), (q, lam, J) =", check_B())
    print("Right angle: min(lhs-mid), min(mid-claim) =", check_right_angle())
    print("ln^2(2+e) =", math.log(2 + E) ** 2, " ln^2(1+e) =", math.log(1 + E) ** 2)
    print("0.0318*(1/2-1/e) =", 0.0318 * (0.5 - 1 / E), " 45/(1/2-1/e) =", 45 / (0.5 - 1 / E))
