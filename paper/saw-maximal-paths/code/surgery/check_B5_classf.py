"""E2: inspect the omega'-maximal walks of class (f) (avoid y, no consecutive (pi_2, y*, pi_4)).

For each such walk sigma we test:
  * whether sigma = tau^y for some omega-maximal tau (switch at the vertex y, with tau's own corner);
  * whether B2's hypotheses hold (detour P inside B between pi_{k-1}, pi_{k+1}, end continuation E)
    and, if so, whether the reconstructed walk sigma~ is omega-maximal and Psi(sigma~) = sigma.
"""
import numpy as np
from saw_tools import SAWSet, box, ystar, free_turns, switch, neutralise, unit_vectors, add


def continuations(start, length, forbidden, d=2):
    """All self-avoiding continuations (e_1..e_length) from `start` avoiding `forbidden`."""
    out = []
    path = []
    seen = set(forbidden)

    def rec(x):
        if len(path) == length:
            out.append(tuple(path))
            return
        for s in unit_vectors(d):
            z = add(x, s)
            if z not in seen:
                seen.add(z)
                path.append(z)
                rec(z)
                path.pop()
                seen.discard(z)

    rec(start)
    return out


def main():
    n = 10
    S = SAWSet(n, 2)
    g = S.grid
    pi = ((0, 0), (1, 0), (2, 0), (3, 0)) + tuple((3, j) for j in range(1, 8))
    ones = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 2), (3, 3)]
    om = np.zeros(g.size)
    for v in ones:
        om[g.idx(v)] = 1.0
    M, imax, W = S.maximal(om)
    maxset = set(imax.tolist())
    k = 3
    y, ys = pi[k], ystar(pi, k)
    B = box(y, 1)
    Bset = set(B)
    piset = set(pi)
    om2 = neutralise(om, g, pi, k, B)
    M2, imax2, W2 = S.maximal(om2)
    # switches at the vertex y of omega-maximal walks (tau's own corner)
    sw = {}
    for i in imax:
        w = S.walks[i]
        if y in w:
            j = w.index(y)
            if j in free_turns(w):
                sw.setdefault(switch(w, j), []).append(w)
    pkm, pkp = pi[k - 1], pi[k + 1]
    nf = 0
    for i in imax2:
        w = S.walks[i]
        ws = set(w)
        if y in ws:
            continue
        if ys in ws:
            j = w.index(ys)
            if 0 < j < n and {w[j - 1], w[j + 1]} == {pkm, pkp}:
                continue
        nf += 1
        print("class (f) walk:", w)
        print("   omega-weight", W[i], " omega'-weight", W2[i], " is switch at y of omega-max walk:", w in sw)
        if w in sw:
            print("   e.g. tau =", sw[w][0])
        # B2 hypotheses
        if pkm in ws and pkp in ws:
            a, b = sorted((w.index(pkm), w.index(pkp)))
            P = w[a:b + 1]
            interior = P[1:-1]
            ok = all(z in Bset and z not in piset and z != ys for z in interior)
            s2 = len(P) - 1 - 2
            print("   detour P:", P, " length", len(P) - 1, " interior in B\\(pi u {y*}):", ok)
            if ok and s2 >= 2 and s2 % 2 == 0:
                forb = (ws - set(interior)) | {y}
                Es = continuations(w[-1], s2, forb)
                good = 0
                for E in Es:
                    rep = (pkm, y, pkp) if w[a] == pkm else (pkp, y, pkm)
                    st = w[:a] + rep + w[b + 1:] + E
                    assert len(st) == n + 1 and len(set(st)) == n + 1
                    if S.pos[st] in maxset:
                        good += 1
                    # Psi(sigma~) = sigma
                    j0 = st.index(y)
                    back = st[:j0 - 1] + P + st[j0 + 2:]
                    assert back[:n + 1] == w
                print("   #end continuations E:", len(Es), " #with sigma~ omega-maximal:", good)
        else:
            print("   does not contain both pi_{k-1} and pi_{k+1}")
    print("total class (f):", nf)


if __name__ == "__main__":
    main()
