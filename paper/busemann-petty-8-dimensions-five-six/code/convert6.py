# Curated by Paata Ivanisvili
# writes the records of the certificate file for n = 6 (data only) in the plain input format of verify6.cpp; 17 digits, so every double is reproduced exactly.
# The levels X_j are free parameters (Section 4.3 of the paper); they are not stored in the records and are written here by the rule of the text (1.04, 1.09, ..., then steps 0.1).
import json, sys, math
import numpy as np
f = lambda L: " ".join("%.17g" % t for t in L); ct = lambda c: f([c[0], len(c[1])] + list(c[1]))
def wt(c): return "%d " % (len(c[2]) if len(c) > 2 else 0) + " ".join("%d %d %.17g" % (i, j, x) for i, j, x in (c[2] if len(c) > 2 else []))
L = json.load(open(sys.argv[1])); a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, len(L))
for num, c in enumerate(L):
    if not a <= num < b: continue
    la, lb, Na, Nb, rr, tf = c["cell"]; ty = "range" if "range" in c else "empty" if "empty" in c else "cell"
    print("ENTRY", ty, num, f([la, lb, Na, Nb, rr if rr else .8]))
    if ty == "range": print(ct(c["N1"])); print(ct(c["N0"])); continue
    if ty == "empty": print(ct(c["empty"])); continue
    print(f(c["maj"])); print(f(c["p"]))
    for k in ("N1", "b", "bp"): print(ct(c[k]))
    for k in ("Sw", "Sy"):
        z = [c[k + str(i)] for i in range(9) if k + str(i) in c]; print(len(z)); [print(ct(t)) for t in z]
    R = math.sqrt(3.5 * lb); X = [x for x in np.r_[np.arange(1.04, 1.6, .05), np.arange(1.6, R * (1 + 1e-14) - .02, .1)]]
    if c["broad"]:
        have = [j for j in range(len(X)) if "mx%d" % j in c]; print(len(have)); [print(j, "%.17g" % X[j], ct(c["mx%d" % j])) for j in have]
    else: print(-1)
    print(ct(c["T"])); print(wt(c["T"])); print(ct(c["D"]))
    if "F" in c: print("F", f([c["fin"]["th"], c["fin"]["w0"], c["fin"]["N0"]])); print(ct(c["F"])); print(wt(c["F"]))
    else: print("D")
