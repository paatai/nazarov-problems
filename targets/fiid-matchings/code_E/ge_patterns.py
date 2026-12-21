"""Evidence only: Gallai-Edmonds level words (D/A/C per level) of the odd slabs that fail, for the hardest examples found by
explore_odd.py; each failing slab is certified by the exact barrier count odd(Slab - A) - |A| > 0."""
import random
import sys

sys.dont_write_bytecode = True
import slabs_E as sl


def show(name, phi_choice, Sgens, lmax, rng):
    D = sl.FiniteGroup(sl.GROUPS[name])
    auts = D.automorphisms()
    phi = auts[phi_choice] if isinstance(phi_choice, int) else phi_choice
    G = sl.TwoEnded(D, phi)
    S = sl.symmetrize(G, Sgens)
    assert sl.generates(G, S)
    print(f"Delta={name} ord(phi)={G.r} S={S} bipartite={sl.is_bipartite(G, S)}")
    for l in range(1, lmax + 1):
        word, nu2, cert, n = sl.ge_levels(G, S, range(1, l + 1), rng)
        deficiency = n - nu2
        w = "".join(word[L] for L in range(1, l + 1))
        tag = "PM" if deficiency == 0 else f"def={deficiency} barrier-cert={cert}"
        # D-level components and their h_J
        extra = ""
        if deficiency:
            Dl = [L for L in range(1, l + 1) if word[L] == 'D']
            steps = sorted({abs(s[0]) for s in S if s[0] != 0})
            comps, seen = [], set()
            for L in Dl:
                if L in seen:
                    continue
                comp, st = [L], [L]
                seen.add(L)
                while st:
                    x = st.pop()
                    for q in steps:
                        for y in (x - q, x + q):
                            if y in Dl and y not in seen:
                                seen.add(y)
                                comp.append(y)
                                st.append(y)
                comps.append(sorted(comp))
            hs = []
            for J in comps:
                stab, size = sl.loop_group(G, S, J, J[0])
                hs.append((J, len(stab)))
            extra = " J,h: " + "; ".join(f"{J}:{h}" for J, h in hs)
        print(f"  l={l:2d} {w:30s} {tag}{extra}")


def main():
    rng = random.Random(5)
    # hardest examples from explore_odd.py (seed 3, R = 5): A4, S = {(+-5, .), (+-4, .)}
    D = sl.FiniteGroup(sl.GROUPS["A4"])
    auts = D.automorphisms()
    # find phi of order 2 and the element indices used in the run are seed-dependent; rebuild an analogous example:
    for k, phi in enumerate(auts):
        G = sl.TwoEnded(D, phi)
        if G.r == 2:
            break
    found = 0
    for a in range(D.n):
        for b in range(D.n):
            S = sl.symmetrize(G, [(5, a), (4, b)])
            if not sl.generates(G, S) or sl.is_bipartite(G, S):
                continue
            P = sl.compute_P(G, S, 21, rng, odd_only=True, stop_at_odd=True)
            if P and P[0] >= 15:
                show("A4", phi, [(5, a), (4, b)], P[0], rng)
                found += 1
            if found >= 2:
                break
        if found >= 2:
            break
    show("C2", 0, [(5, 0), (5, 1), (4, 0)], 9, rng)
    show("C2", 0, [(1, 0), (1, 1), (2, 0)], 3, rng)


if __name__ == "__main__":
    main()
