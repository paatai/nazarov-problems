"""Hostile tests of code_A/check_exact.py: positive runs on the calibration records, and mutated records that must be
rejected.  A mutation 'passes' (is a checker bug) if check() returns True."""
import copy
import json
import sys

sys.path.insert(0, "../code_A")
import check_exact as CE

D = "../code_A/"


def run(rec, label, expect_valid):
    try:
        ok = CE.check(rec, verbose=False)
        msg = "accepted"
    except AssertionError as e:
        ok = False
        msg = f"rejected ({e})"
    good = (ok == expect_valid)
    print(f"{'PASS' if good else 'CHECKER BUG'}: {label}: {msg}")
    return good


def piece_area_equal_swap(rec, i, j):
    """swap one triangle of piece i with one of piece j (all tiles have equal area)."""
    r = copy.deepcopy(rec)
    a, b = r["pieces"][i][0], r["pieces"][j][0]
    r["pieces"][i][0], r["pieces"][j][0] = b, a
    return r


if __name__ == "__main__":
    allgood = True
    for fn in ("sol_s5_n5_bary.json", "sol_s5_n10_bary.json", "sol_s5_n15_bary.json", "sol_s5_n30_bary.json",
               "sol_s5_n15_bary_c3_0.json"):
        rec = json.load(open(D + fn))
        assert len(rec["isometries"]) == rec["n"] == len(rec["pieces"])
        allgood &= run(rec, f"{fn} (s={rec['s']}, n={rec['n']})", True)
    rec = json.load(open(D + "sol_s5_n5_bary.json"))
    n = rec["n"]
    # 1. swap one tile between pieces 1 and 2 (areas, disjointness, union unchanged; congruence broken)
    allgood &= run(piece_area_equal_swap(rec, 1, 2), "swap a tile between pieces 1 and 2", False)
    # 2. duplicate a tile (piece 1 gets a copy of a tile of piece 2 instead of its own)
    r = copy.deepcopy(rec)
    r["pieces"][1][0] = copy.deepcopy(r["pieces"][2][0])
    allgood &= run(r, "duplicated tile (overlap + hole)", False)
    # 3. wrong isometry: replace phi_2 by phi_3
    r = copy.deepcopy(rec)
    r["isometries"][2] = list(r["isometries"][3])
    allgood &= run(r, "wrong isometry for piece 2", False)
    # 4. vertex outside Delta
    r = copy.deepcopy(rec)
    r["pieces"][0][0][0] = [-6, 0]
    allgood &= run(r, "triangle with a vertex outside Delta", False)
    # 5. wrong n
    r = copy.deepcopy(rec)
    r["n"] = n + 1
    allgood &= run(r, "declared n differs from number of pieces", False)
    # 6. fewer isometries than pieces, with the unchecked pieces made non-congruent:
    #    swap a tile between the last two pieces, and drop their isometries.
    r = piece_area_equal_swap(rec, n - 2, n - 1)
    r["isometries"] = r["isometries"][: n - 2]
    allgood &= run(r, "last two pieces non-congruent, their isometries omitted from the record", False)
    # 7. same as 6 on the n = 30 record
    rec30 = json.load(open(D + "sol_s5_n30_bary.json"))
    r = piece_area_equal_swap(rec30, 28, 29)
    r["isometries"] = r["isometries"][:28]
    allgood &= run(r, "n=30: pieces 29,30 non-congruent, isometries omitted", False)
    print("ALL TESTS BEHAVE AS EXPECTED" if allgood else "CHECKER ACCEPTS AN INVALID RECORD (see above)")
