# Curated by Paata Ivanisvili
# writes p8_short_n*.json (data only) in the plain input format of verify_audit.cpp; 17 digits, so every double is reproduced exactly
import json, sys
f = lambda L: " ".join("%.17g" % t for t in L); ct = lambda c: f([c[0], c[1], len(c[2])] + list(c[2]))
D = json.load(open(sys.argv[1])); print("N", D["n"], len(D["joint"]))
for p, L in D["joint"].items(): print(p, len(L), " ".join(f(w) for w in L))
for c in D["cells"]:
    la, lb, Na, Nb = c["cell"]; ty = "empty" if "empty" in c else "near" if "near" in c else "cell"
    print("ENTRY", ty, f([la, lb, Na, Nb if Nb else -1.0, c["C"]]))
    if ty == "empty": print(ct(c["empty"])); continue
    print(ct(c["B1"])); print(f(c["near"]) if ty == "near" else f(c["z"] + [c["N0"]]))
    if ty == "cell": print(ct(c["final"]))
