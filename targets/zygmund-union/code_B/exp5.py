"""Experiment 5: explicit upper bounds for the best constant of Question 9.1 from dense clusters, m = 1/4.

By Lemma D of constructor_B.md, the best constant c_91(m) of Question 9.1 equals the infimum of lambda_min(T_F) over all
finite S = J_A u J_B (J_A Sidon, R(J_B) <= 2, disjoint) and all F with mu(F) = m.  (A cluster S placed at x + D*S with D
large, padded as in Lemma D, is a test-case pair; E = {Dx in F} reduces to (F, S) by Step 0 of Theorem 1.5.)
Part 1: L* = largest L such that {0, ..., L-1} splits as Sidon u (R <= 2); prolate constants mu_0(L, m).
Part 2: local search over S in [0, W) minimizing lambda_min(T_J) for the arc J = [0, m), with the splitting checked
exactly; then alternation over all F (grid) for the best S.
Part 3: 50-digit Rayleigh quotients (upper bounds for lambda_min, hence for c_91(m)) at the best configurations.
Usage: python3 exp5.py W1,W2,... seed
"""
import sys, time, math, itertools
from collections import Counter
import numpy as np
import mpmath as mp
from zyg import Grid, alternate, n_arcs


def R_list(S):
    c = Counter()
    for x in S:
        for y in S:
            if x != y:
                c[x - y] += 1
    return max(c.values()) if c else 0


def splits(S, RA=1, RB=2):
    """Exact backtracking: can S be split as J_A u J_B with R(J_A) <= RA, R(J_B) <= RB?  Returns (J_A, J_B) or None."""
    S = sorted(S)
    cA, cB = Counter(), Counter()
    A, B = [], []

    def add(lst, cnt, x, Rm):
        new = Counter()
        for y in lst:
            new[x - y] += 1
            new[y - x] += 1
        if all(cnt[r] + v <= Rm for r, v in new.items()):
            cnt.update(new)
            lst.append(x)
            return new
        return None

    def rem(lst, cnt, new):
        lst.pop()
        cnt.subtract(new)

    def go(i):
        if i == len(S):
            return True
        x = S[i]
        for lst, cnt, Rm in ((A, cA, RA), (B, cB, RB)):
            new = add(lst, cnt, x, Rm)
            if new is not None:
                if go(i + 1):
                    return True
                rem(lst, cnt, new)
        return False

    return (list(A), list(B)) if go(0) else None


def arc_gram(S, m):
    S = np.asarray(S, dtype=float)
    d = S[:, None] - S[None, :]
    with np.errstate(divide="ignore", invalid="ignore"):
        M = np.where(d == 0, m, np.sin(np.pi * d * m) / (np.pi * d))
    return M


def lam_arc(S, m, dps=30):
    """lambda_min(T_J) on L^2_S for an arc J of length m, in dps-digit arithmetic (double precision is not
    enough below ~1e-14)."""
    mp.mp.dps = dps
    mm = mp.mpf(m)
    n = len(S)
    T = mp.matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            r = S[i] - S[j]
            T[i, j] = T[j, i] = mm if r == 0 else mp.sin(mp.pi * r * mm) / (mp.pi * r)
    return float(min(mp.eigsy(T, eigvals_only=True)))


def arb_certificate(S, m):
    """Rigorous upper bound for lambda_min(T_J), J = [-m/2, m/2]: arb enclosure of the Rayleigh quotient of the
    (rounded) bottom eigenvector computed in 40 digits."""
    import flint
    flint.ctx.prec = 200
    mp.mp.dps = 40
    mm = mp.mpf(m)
    n = len(S)
    T = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            r = S[i] - S[j]
            T[i, j] = mm if r == 0 else mp.sin(mp.pi * r * mm) / (mp.pi * r)
    E, Q = mp.eigsy(T)
    k = min(range(n), key=lambda i: E[i])
    v = [flint.arb(mp.nstr(Q[i, k], 35)) for i in range(n)]
    ma = flint.arb(1) / 4 if m == 0.25 else flint.arb(mp.nstr(mm, 30))
    num = flint.arb(0)
    for i in range(n):
        for j in range(n):
            r = S[i] - S[j]
            t = ma if r == 0 else (flint.arb.pi() * r * ma).sin() / (flint.arb.pi() * r)
            num += v[i] * v[j] * t
    den = sum((x * x for x in v), flint.arb(0))
    return num / den


def mp_rayleigh_arc(S, m, v):
    """Rayleigh quotient <T_J v, v>/<v, v> for J = [-m/2, m/2] (real symmetric form), 50 digits."""
    mp.mp.dps = 50
    m = mp.mpf(m)
    n = len(S)
    num = mp.mpf(0)
    for i in range(n):
        for j in range(n):
            r = S[i] - S[j]
            t = m if r == 0 else mp.sin(mp.pi * r * m) / (mp.pi * r)
            num += mp.mpf(v[i]) * mp.mpf(v[j]) * t
    den = mp.fsum(mp.mpf(x) ** 2 for x in v)
    return num / den


def local_search(W, m, rng, iters=3000):
    """Minimize lambda_min(T_J) over S in [0, W) that split; moves: add / remove / move one element."""
    best_S = list(range(min(W, 4)))
    cur = list(best_S)
    cur_val = lam_arc(cur, m)
    best_val = cur_val
    T0 = 0.5
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-3
        cand = set(cur)
        mv = rng.integers(3)
        if mv == 0 or len(cand) < 3:
            x = int(rng.integers(W))
            cand.add(x)
        elif mv == 1:
            cand.discard(int(rng.choice(sorted(cand))))
        else:
            cand.discard(int(rng.choice(sorted(cand))))
            cand.add(int(rng.integers(W)))
        cand = sorted(cand)
        if len(cand) < 2 or cand == cur or splits(cand) is None:
            continue
        val = lam_arc(cand, m)
        # compare on log scale
        if val < cur_val or rng.random() < math.exp(-(math.log(val) - math.log(cur_val)) / T):
            cur, cur_val = cand, val
            if val < best_val:
                best_S, best_val = list(cand), val
    return best_S, best_val


def main():
    Ws = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [12, 16, 24]
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    rng = np.random.default_rng(seed)
    m = 0.25
    print("Part 1: runs {0..L-1} = Sidon u (R<=2)")
    Lstar = 0
    for L in range(2, 24):
        t0 = time.time()
        sp = splits(range(L))
        if sp is None:
            print("  L = %d: no splitting (%.1fs)" % (L, time.time() - t0))
            break
        Lstar = L
        print("  L = %d: J_A = %s, J_B = %s" % (L, sp[0], sp[1]))
    mp.mp.dps = 40
    for L in range(2, Lstar + 1):
        T = mp.matrix(L, L)
        for i in range(L):
            for j in range(L):
                r = i - j
                T[i, j] = mp.mpf(m) if r == 0 else mp.sin(mp.pi * r * m) / (mp.pi * r)
        print("  mu_0(%d, 1/4) = %s" % (L, mp.nstr(min(mp.eigsy(T, eigvals_only=True)), 15)))
    print("Part 2: local search over S in [0, W)")
    for W in Ws:
        t0 = time.time()
        S, val = local_search(W, m, rng)
        sp = splits(S)
        print("  W = %d: lambda_min(arc) = %.6e, #S = %d, S = %s, J_A = %s, J_B = %s, R(J_A) = %d, R(J_B) = %d (%.1fs)" % (
            W, val, len(S), S, sp[0], sp[1], R_list(sp[0]), R_list(sp[1]), time.time() - t0))
        G = 1 << int(math.ceil(math.log2(8 * W)) + 6)
        grid = Grid(G)
        mc = G // 4
        Sa = np.array(S, dtype=np.int64)
        arc = np.zeros(G, dtype=bool)
        arc[:mc] = True
        v1, mask, w, V = alternate(grid, Sa, arc, mc, k=1, iters=80)
        print("      alternation over all F (G = %d): %.6e, arcs %d" % (G, v1, n_arcs(mask)))
        q = arb_certificate(S, m)
        print("      certified (arb) Rayleigh quotient, an upper bound for c_91(1/4): %s" % q.str(12, radius=True))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
