"""Evidence only (the identity is proved in constructor_E.md, Lemma 6): for random two-ended Cayley graphs and every slab
without a perfect matching, check exactly

  (C1)  2|Q| (#J - |I_A|) + 2 sum_J eps_J + sum_a beta(a) = sum_{n in I_D} lambda(n)          (an identity)
  (C2)  def/m = sum_J 1/h_J - |I_A|                                                             (Gallai-Edmonds (e))
  (C3)  2|Q| sum_J (1 - 1/h_J) + 2|Q| def/m + 2 sum_J eps_J + sum_a beta(a) <= 2 sigma_Q

with the notation of constructor_E.md: Q = positive levels of S, Lambda = Cay(Z, +-Q) restricted to [1, l], J = components of
I_D in Lambda, h_J = |K cap L_n| for a component K over J, eps_J = sum_q (c_q(J) - 1), beta(a) = 2|Q| - #(D-neighbours of a),
lambda(n) = 2|Q| - deg_Lambda(n), sigma_Q = sum of Q.  Also checks |K| = h_J |J| is odd for every D-component (factor-critical)
and that each barrier is certified exactly (odd(Slab - A) - |A| equals the deficiency).

Usage: python3 check_identity.py [seed] [n_examples] [R] [LMAX]
"""
import random
import sys
import time

sys.dont_write_bytecode = True
import slabs_E as sl
from explore_odd import random_S


def analyse(G, S, l, rng):
    word, nu2, cert, n = sl.ge_levels(G, S, range(1, l + 1), rng)
    deficiency = n - nu2
    if deficiency == 0:
        return None
    assert cert == deficiency, ("barrier certificate mismatch", cert, deficiency)
    Q = sorted({s[0] for s in S if s[0] > 0})
    ID = [L for L in range(1, l + 1) if word[L] == 'D']
    IA = [L for L in range(1, l + 1) if word[L] == 'A']
    IDs = set(ID)
    # J = Lambda-components of I_D
    Js, seen = [], set()
    for L in ID:
        if L in seen:
            continue
        comp, st = [L], [L]
        seen.add(L)
        while st:
            x = st.pop()
            for q in Q:
                for y in (x - q, x + q):
                    if y in IDs and y not in seen:
                        seen.add(y)
                        comp.append(y)
                        st.append(y)
        Js.append(sorted(comp))
    m = G.m
    hs = []
    for J in Js:
        stab, size = sl.loop_group(G, S, J, J[0])
        h = len(stab)
        assert size == h * len(J), "component size must be h_J |J|"
        assert (h * len(J)) % 2 == 1, "D-components must be odd"
        hs.append(h)
    # (C2)
    from fractions import Fraction
    lhs2 = Fraction(deficiency, m)
    rhs2 = sum(Fraction(1, h) for h in hs) - len(IA)
    assert lhs2 == rhs2, ("C2", lhs2, rhs2)
    eps = []
    for J in Js:
        Js_ = set(J)
        eps.append(sum(sum(1 for x in J if x + q not in Js_) - 1 for q in Q))
    beta = []
    for a in IA:
        dD = sum(1 for q in Q for y in (a - q, a + q) if 1 <= y <= l and y in IDs)
        beta.append(2 * len(Q) - dD)
    lam = {x: sum(1 for q in Q if x + q > l) + sum(1 for q in Q if x - q < 1) for x in range(1, l + 1)}
    lhs1 = 2 * len(Q) * (len(Js) - len(IA)) + 2 * sum(eps) + sum(beta)
    rhs1 = sum(lam[x] for x in ID)
    assert lhs1 == rhs1, ("C1", lhs1, rhs1)
    sigma = sum(Q)
    lhs3 = 2 * len(Q) * sum(1 - Fraction(1, h) for h in hs) + 2 * len(Q) * lhs2 + 2 * sum(eps) + sum(beta)
    assert lhs3 <= 2 * sigma, ("C3", lhs3, sigma)
    return dict(word="".join(word[L] for L in range(1, l + 1)), lhs3=lhs3, sigma=sigma)


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    nex = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    R = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    LMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 18
    rng = random.Random(seed)
    names = [k for k in sl.GROUPS if sl.FiniteGroup(sl.GROUPS[k]).n <= 24]
    t0 = time.time()
    checked = slabs = 0
    tight = 0
    while checked < nex:
        name = rng.choice(names)
        D = sl.FiniteGroup(sl.GROUPS[name])
        auts = D.automorphisms()
        G = sl.TwoEnded(D, auts[rng.randrange(len(auts))])
        S = random_S(G, rng, R)
        if not sl.generates(G, S):
            continue
        checked += 1
        for l in range(1, LMAX + 1):
            res = analyse(G, S, l, rng)
            if res is not None:
                slabs += 1
                tight += res["lhs3"] == 2 * res["sigma"]
    print(f"checked {checked} generating sets, {slabs} slabs without a perfect matching: (C1) identity, (C2), (C3) all hold; "
          f"odd D-components with |K| = h_J |J| verified; every barrier certified exactly.  (C3) tight in {tight} slabs.  "
          f"time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
