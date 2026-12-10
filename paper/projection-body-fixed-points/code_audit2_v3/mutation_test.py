"""Paper audit 2 (version 3): mutation tests showing that the certificate checks are sensitive.

Each mutation changes one typeset ingredient; the check must then FAIL (Q not equal to the stored Q for
(P_3); a negative or non-integer coefficient for (P_4)).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pn_check as pc  # noqa: E402
from spoly import Ring  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, "..", "code")
th1 = {(l, m): 1 for l in range(1, 4) for m in range(1, 4) if l != m}
R = Ring(pc.ring_names(3, True))
P, aux = pc.build_system(R, 3, th1, None)
cert, lam, nterms, maxabs = pc.load_multipliers(os.path.join(CODE, "cert_P4.json"), R)


def positive(Pd):
    Q = R.zero()
    for key in Pd:
        Q = Q + lam[key] * Pd[key]
    return len(Q) > 0 and all(isinstance(c, int) and c > 0 for c in Q.t.values())


print("unmutated (P_4):", positive(P))
g = R.gens()
muts = {
    "D residuals as right side minus left side": {kk: (-v if kk.startswith("D") else v) for kk, v in P.items()},
    "Le1 with an extra +4 s0 x1": {**P, "Le1": P["Le1"] + 4 * g["s0"] * g["x1"]},
    "At2 with 15 s2^2 zeta2 instead of 16": {**P, "At2": P["At2"] + g["s2"] ** 2 * aux["zeta"][2]},
    "L0_3 with theta-term dropped for m = 1": {**P, "L0_3": P["L0_3"] - (aux["A"][1] + 4 * g["s1"] * aux["eta"][1])},
    "C2 written A_2 sigma_2 - A_0 sigma_0": {**P, "C2": -P["C2"]},
}
for name, Pm in muts.items():
    r = positive(Pm)
    print("mutation %-45s -> certificate %s" % (name, "still positive (NOT DETECTED)" if r else "fails (detected)"))
