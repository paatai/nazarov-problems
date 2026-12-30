# Curated by Paata Ivanisvili
# Hostile audit A of N132 (union-two-spectra-3): Proposition B, exact check with the real integers of the construction.
# Everything in part (a) is integer or rational arithmetic (Python integers, Fraction). Written without the constructor's code.
#   V_l = {(s, l s, l s^2)}, U_l = {(-t, l t, l t^2), t != 0} (residues mod p in {0..p-1}), T = p^2, Q = 10 T,
#   psi(z) = z1 + Q z2 + Q^2 z3, L = max |psi| on |z_j| <= 2T, N_l = 10^(l+1) L,
#   L1 = U_l (N_l + psi(V_l)), L2 = U_l (N_l + psi(U_l)).
# usage: python3 propB_exact.py p [full]      "full": R(L1), R(L2) from ALL pairs of the integers themselves
import sys
from collections import Counter
from fractions import Fraction

def build(p):
    T = p * p
    Q = 10 * T
    psi = lambda z: z[0] + Q * z[1] + Q * Q * z[2]
    L = 2 * T * (1 + Q + Q * Q)
    V = {l: [(s, l * s % p, l * s * s % p) for s in range(p)] for l in range(1, p)}
    U = {l: [((-t) % p, l * t % p, l * t * t % p) for t in range(1, p)] for l in range(1, p)}
    N = {l: 10 ** (l + 1) * L for l in range(1, p)}
    return T, Q, psi, L, V, U, N

def rmax_all_pairs(S):
    """largest number of representations of r > 0 as a difference in S (exact, all pairs)"""
    S = sorted(S)
    seen = set()
    n = len(S)
    for i in range(n):
        si = S[i]
        for j in range(i):
            d = si - S[j]
            if d in seen:
                return 2          # at least 2
            seen.add(d)
    return 1

def main():
    p = int(sys.argv[1])
    full = len(sys.argv) > 2 and sys.argv[2] == "full"
    T, Q, psi, L, V, U, N = build(p)
    L1 = [N[l] + psi(v) for l in V for v in V[l]]
    L2 = [N[l] + psi(u) for l in U for u in U[l]]
    print("p =", p, " |L1| =", len(set(L1)), "= p(p-1):", len(set(L1)) == p * (p - 1),
          " |L2| =", len(set(L2)), "= (p-1)^2:", len(set(L2)) == (p - 1) ** 2,
          " disjoint:", not (set(L1) & set(L2)))
    # gaps used in the transfer to Z
    gaps = sorted(N[l] - N[m] for l in N for m in N if l != m)
    print(" min |N_l-N_m|/L =", min(abs(g) for g in gaps) // L,
          " min distance of two of them / L =", min(b - a for a, b in zip(gaps, gaps[1:])) // L)
    if full:
        print(" R(L1) =", rmax_all_pairs(L1), " R(L2) =", rmax_all_pairs(L2), " (all pairs of the actual integers)")
    # multiplicities of a - b inside the blocks and the numbers D_k
    c = Counter()
    maxblock = 0
    for l in V:
        cl = Counter(psi(v) - psi(u) for v in V[l] for u in U[l])
        maxblock = max(maxblock, max(cl.values()))
        for k in cl:
            c[k] += cl[k]
    # state: rho = (p-1)^{-1} sum_l w_l w_l^T; D_k = c_k / ((p-1) * 2 sqrt(p(p-1)))
    norm_w = p * Fraction(1, 2 * p) + (p - 1) * Fraction(1, 2 * (p - 1))
    S2 = Fraction(sum(x * x for x in c.values()), (p - 1) ** 2 * 4 * p * (p - 1))
    maxD2 = Fraction(max(c.values()) ** 2, (p - 1) ** 2 * 4 * p * (p - 1))
    print(" |w_l|^2 =", norm_w, " multiplicity of k inside one block <=", maxblock, " 0 is a difference:", 0 in c)
    print(" number of k with D_k != 0:", len(c), "<= 8p^2 =", 8 * p * p, ":", len(c) <= 8 * p * p,
          " largest number of blocks sharing one k:", max(c.values()), "of", p - 1)
    print(" sum D_k^2 =", S2 if p < 20 else float(S2), "~", float(S2), "  >= 1/33:", S2 >= Fraction(1, 33),
          "  >= (p-1)^2/(32p^2):", S2 >= Fraction((p - 1) ** 2, 32 * p * p))
    print(" max D_k =", float(maxD2) ** 0.5, " <= 1/p:", maxD2 <= Fraction(1, p * p), "  ||rho|| = 1/(p-1) =", 1 / (p - 1))
    # full multiplicity function M(k) of the pair, cross blocks included (only for small p)
    if p <= 13:
        M = Counter(a - b for a in L1 for b in L2)
        big = {k: m for k, m in M.items() if m > 1}
        pos = sum(1 for k in big if k > 0); neg = sum(1 for k in big if k < 0)
        scp = len({k.bit_length() for k in big if k > 0}); scn = len({(-k).bit_length() for k in big if k < 0})
        print(" M(k) > 1:", pos, "values k > 0 in", scp, "dyadic intervals,", neg, "values k < 0 in", scn, "dyadic intervals; max M =", max(M.values()))

if __name__ == "__main__":
    main()
