# Curated by Paata Ivanisvili
"""Exhaustive check of the algebraic lemma behind Theorem O1.
For sigma in {-1,0,1}^L, P = {sigma = 1}, M = {sigma = -1}, f_0 = sigma, f_D = 1_{P cap (P-D)} - 1_{M cap (M-D)}.
(a) the identity  sigma(z)chi(z+D) + chi(z)sigma(z+D) = 2 f_D(z)  for D >= 1;
(b) for sigma != 0 some D in {0,...,L-1} has (sum f_D, sum z f_D) != (0,0).
Also counts how many sigma need the two-point function (moments of f_0 vanish) and how many need first moments."""
import itertools, sys

def run(L):
    tot = bad = need2 = need1 = 0
    for s in itertools.product((-1, 0, 1), repeat=L):
        if not any(s):
            continue
        tot += 1
        chi = [abs(x) for x in s]
        sP = {z for z in range(L) if s[z] == 1}; sM = {z for z in range(L) if s[z] == -1}
        mom = []
        for D in range(L):
            f = [(z in sP and z + D in sP) - (z in sM and z + D in sM) for z in range(L)]
            if D == 0:
                assert f == list(s)
            else:
                for z in range(-L, L):
                    sv = lambda t: s[t] if 0 <= t < L else 0
                    cv = lambda t: chi[t] if 0 <= t < L else 0
                    fz = f[z] if 0 <= z < L else 0
                    assert sv(z) * cv(z + D) + cv(z) * sv(z + D) == 2 * fz
            mom.append((sum(f), sum(z * f[z] for z in range(L))))
        bad += all(m == (0, 0) for m in mom)
        need2 += mom[0] == (0, 0)
        need1 += all(m[0] == 0 for m in mom)
    return tot, bad, need2, need1

for L in range(1, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 12):
    tot, bad, need2, need1 = run(L)
    print(f"L={L:2d}: nonzero sigma {tot:7d}; identity (a) holds; all moments vanish: {bad}; "
          f"moments of sigma vanish (needs g_2): {need2}; all zeroth moments vanish (needs first moments): {need1}", flush=True)
