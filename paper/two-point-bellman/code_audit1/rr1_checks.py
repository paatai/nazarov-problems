"""Re-review (round 1), audit 1: independent checks of the two strengthened statements.

(S1) Section 7.1(1): trees started at (x, y) instead of (x, 0).
  - T_t(m,k) built move by move from rule (29), tracking (X, Y^2) exactly (Fractions):
    E|X_N|, the law of Y_N, hence E Y_N = sqrt(m t^2 + y^2), and value >= tV - |x| - Lambda*y.
  - Theorem A(b): the Corollary 2.3 tree of g = p + R(2^k 1_{A_k} - 1) started at (p, y)
    has value E[c g_+^2 - S(g)^2] - y^2 exactly.
(S2) Remark 6.4: E[sqrt(f^2+eta^2) - (pi/2)|grad f|] <= sqrt((E f)^2 + eta^2), random and
    hill-climbed f on {-1,1}^n (floating point; a sanity check of a proved inequality).
"""
from fractions import Fraction as Fr
from itertools import product
import math
import random


def split_tree_leaves(m, k, t, x, y):
    """Leaves (prob, X, Y^2) of T_t(m,k) started at (x, y), moves applied via rule (29)."""
    alpha = [2 ** (k * j) for j in range(m)]
    leaves = []

    def rec(prob, X, Y2, j, alive):
        # j = index of the next dyadic move (0-based); before move j >= 1 come k splits
        if j == m or not alive:
            leaves.append((prob, X, Y2))
            return
        if j == 0:
            a = t * alpha[0]
            for s in (1, -1):
                rec(prob / 2, X + s * a, a * a + Y2, 1, True)
            return

        def splits(prob, Y2, i):
            if i == k:
                a = t * alpha[j]
                for s in (1, -1):
                    rec(prob / 2, X + s * a, a * a + Y2, j + 1, True)
                return
            # split (a, b) = (0, Y): children sqrt((Y +- Y)^2) = 2Y or 0
            splits(prob / 2, 4 * Y2, i + 1)
            leaves.append((prob / 2, X, Fr(0)))  # dead branch: stops (a = b = 0) keep the state

        splits(prob, Y2, 0)

    rec(Fr(1), Fr(x), Fr(y) ** 2, 0, True)
    return leaves


def check_S1():
    lam = math.pi / 2
    out = []
    for (m, k) in [(1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (3, 3), (6, 2)]:
        for (t, x, y) in [(Fr(1), Fr(0), Fr(0)), (Fr(1), Fr(0), Fr(3)), (Fr(1, 3), Fr(-2), Fr(5, 7)),
                          (Fr(2), Fr(7, 2), Fr(1, 9))]:
            L = split_tree_leaves(m, k, t, x, y)
            assert sum(p for p, _, _ in L) == 1
            # law of Y_N: zero, or the single value 4^{k(m-1)} (m t^2 + y^2) with prob 2^{-k(m-1)}
            nz = {Y2 for p, _, Y2 in L if Y2 != 0}
            pnz = sum(p for p, _, Y2 in L if Y2 != 0)
            target = Fr(4) ** (k * (m - 1)) * (m * t * t + y * y)
            assert nz == {target}, (m, k, nz, target)
            assert pnz == Fr(1, 2 ** (k * (m - 1)))
            EY = float(pnz) * math.sqrt(float(target))
            assert abs(EY - math.sqrt(float(m * t * t + y * y))) < 1e-9
            EabsX = sum(p * abs(X) for p, X, _ in L)
            if x == 0:
                assert EabsX == t * ((m - 1) * (1 - Fr(1, 2 ** k)) + 1)
            assert EabsX >= t * ((m - 1) * (1 - Fr(1, 2 ** k)) + 1) - abs(x)
            value = float(EabsX) - lam * EY
            V = (m - 1) * (1 - 2 ** -k) + 1 - lam * math.sqrt(m)
            assert value >= float(t) * V - abs(float(x)) - lam * float(y) - 1e-12
        out.append(f"(m,k)=({m},{k}): from (x,y), law of Y_N and E Y_N = sqrt(m t^2+y^2) exact; "
                   f"value >= tV-|x|-Lambda*y (Lambda=pi/2): ok")
    # Theorem A(b) from (p, y)
    for c in (Fr(5, 4), Fr(4, 3)):
        for p in (Fr(-1), Fr(0), Fr(1, 2), Fr(2)):
            for y in (Fr(0), Fr(1, 2), Fr(3)):
                R = abs(p) + 1
                for k in range(2, 7):
                    pts = list(product((1, -1), repeat=k))
                    g = {z: p + R * ((2 ** k if all(v == 1 for v in z) else 0) - 1) for z in pts}

                    def X(prefix):
                        sub = [z for z in pts if z[:len(prefix)] == prefix]
                        return sum(g[z] for z in sub) / len(sub)

                    # tree with moves (a_j, 0): Y^2 accumulates a_j^2 starting from y^2
                    total = Fr(0)
                    tot_S2 = Fr(0)
                    for z in pts:
                        Y2 = y * y
                        S2 = Fr(0)
                        for j in range(k):
                            a = (X(z[:j] + (1,)) - X(z[:j] + (-1,))) / 2
                            Y2 += a * a
                            S2 += a * a
                        assert X(z) == g[z]
                        total += c * max(g[z], 0) ** 2 - Y2
                        tot_S2 += c * max(g[z], 0) ** 2 - S2
                    assert total / len(pts) == tot_S2 / len(pts) - y * y
    out.append("Theorem A(b) from (p,y): tree value = E[c g_+^2 - S(g)^2] - y^2 exactly "
               "(c in {5/4,4/3}, p in {-1,0,1/2,2}, y in {0,1/2,3}, k=2..6)")
    return out


def check_S2(seed=1):
    rnd = random.Random(seed)
    worst = -1e9
    worst_nc = -1e9
    trials = 0

    def gap(vals, n, eta):
        N = len(vals)
        Ef = sum(vals) / N
        Eu = sum(math.sqrt(v * v + eta * eta) for v in vals) / N
        Eg = 0.0
        for i in range(N):
            s = 0.0
            for j in range(n):
                d = (vals[i] - vals[i ^ (1 << j)]) / 2
                s += d * d
            Eg += math.sqrt(s)
        Eg /= N
        return Eu - (math.pi / 2) * Eg - math.sqrt(Ef * Ef + eta * eta)

    for n in range(1, 6):
        N = 2 ** n
        for eta in (0.01, 0.3, 1.0, 4.0):
            for _ in range(300):
                kind = rnd.random()
                if kind < 0.4:
                    vals = [rnd.gauss(0, 1) for _ in range(N)]
                elif kind < 0.7:
                    vals = [rnd.choice((0.0, 1.0)) * rnd.uniform(0, 10) for _ in range(N)]
                else:
                    c0 = rnd.uniform(-5, 5)
                    vals = [c0 + 0.01 * rnd.gauss(0, 1) for _ in range(N)]
                g = gap(vals, n, eta)
                # short hill climb towards larger gap
                for _ in range(40):
                    i = rnd.randrange(N)
                    old = vals[i]
                    vals[i] = old + rnd.gauss(0, 0.3)
                    g2 = gap(vals, n, eta)
                    if g2 >= g:
                        g = g2
                    else:
                        vals[i] = old
                worst = max(worst, g)
                if max(vals) - min(vals) > 1e-6:
                    worst_nc = max(worst_nc, g)
                trials += 1
    assert worst <= 1e-12, worst
    return [f"Remark 6.4: {trials} random+hill-climbed f (n<=5, eta in {{0.01,0.3,1,4}}): "
            f"max of E[sqrt(f^2+eta^2)-(pi/2)|grad f|] - sqrt((Ef)^2+eta^2) = {worst:.3e} (<= 0; "
            f"0 is attained by constants); max over non-constant f = {worst_nc:.3e}"]


if __name__ == "__main__":
    for s in check_S1() + check_S2():
        print(s)
    print("all assertions passed")
