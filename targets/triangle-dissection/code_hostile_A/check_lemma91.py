"""Special-case check of constructor_A.md Lemma 9.1 on the SAT dissections found by code_A (side 5), with my own
definitions of the tile signs: eps_det(t) = orientation sign of the ordered tile (vertex, midpoint, centre), and
eps_c(t) = +1 / -1 for tiles in up / down cells (up-cell centres are lattice + (2,2) in code_A's scaled coordinates).
Characters of an isometry (m, lx, ly), linear part R^(m%6) F^(m//6): det = (-1)^(m//6), chi_c = (-1)^(m%6 + m//6).
Lemma 9.1: E_chi(Delta) = (p_chi - q_chi) E_chi(S) for chi in {det, chi_c, det*chi_c}."""
import json

D = "../code_A/"


def eps(t):
    V, M, C = t
    cr = (M[0] - V[0]) * (C[1] - V[1]) - (M[1] - V[1]) * (C[0] - V[0])
    e_det = 1 if cr > 0 else -1
    e_c = 1 if (C[0] % 6, C[1] % 6) == (2, 2) else -1
    assert (C[0] % 6, C[1] % 6) in ((2, 2), (4, 4))
    return e_det, e_c


for fn in ("sol_s5_n5_bary.json", "sol_s5_n10_bary.json", "sol_s5_n15_bary.json", "sol_s5_n30_bary.json"):
    rec = json.load(open(D + fn))
    s, n = rec["s"], rec["n"]
    S = rec["pieces"][0]
    Delta = [t for p in rec["pieces"] for t in p]
    chis = {"det": lambda m: (-1) ** (m // 6), "chi_c": lambda m: (-1) ** (m % 6 + m // 6),
            "det*chi_c": lambda m: (-1) ** (m % 6)}
    out = []
    for name, ch in chis.items():
        def E(X):
            tot = 0
            for t in X:
                ed, ec = eps(t)
                tot += {"det": ed, "chi_c": ec, "det*chi_c": ed * ec}[name]
            return tot
        pq = sum(ch(g[0]) for g in rec["isometries"])
        lhs, rhs = E(Delta), pq * E(S)
        out.append(f"{name}: E(Delta)={lhs}, (p-q)={pq}, E(S)={E(S)} -> {'OK' if lhs == rhs else 'FAIL'}")
    rots = [(g[0] % 6) * 60 if g[0] < 6 else None for g in rec["isometries"]]
    print(f"{fn} (s={s}, n={n}): " + "; ".join(out))
    if n == 5:
        print(f"   isometry linear parts: {[g[0] for g in rec['isometries']]}; rotation angles (None = reflection): {rots}; "
              f"chi_c values: {[chis['chi_c'](g[0]) for g in rec['isometries']]}")
        for i, p in enumerate(rec["pieces"]):
            by_cell = {}
            for t in p:
                by_cell.setdefault(tuple(t[2]), []).append(t)
            kinds = sorted(len(ts) for ts in by_cell.values())
            props = [ts for ts in by_cell.values() if len(ts) == 3]
            alternate = all(len({tuple(t[0]) for t in ts}) == 3 and len({eps(t)[0] for t in ts}) == 1 for ts in props)
            print(f"   piece {i}: tiles per cell {kinds}; 3-tile parts are propellers "
                  f"(3 distinct vertices, one handedness): {alternate}")
