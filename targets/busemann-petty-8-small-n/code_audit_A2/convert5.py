# Curated by Paata Ivanisvili
# writes p8_n5_certificates.json (data only) in the plain input format of verify5.cpp; 17 digits, so every double is reproduced exactly
import json, sys
f = lambda L: " ".join("%.17g" % t for t in L); ct = lambda c: f([c[0], c[1], len(c[2])] + list(c[2]))
for c in json.load(open(sys.argv[1])):
    la, lb, Na, Nb = c["cell"]; print("ENTRY", "empty" if "empty" in c else "ntop" if "Ntop" in c else "region" if "region" in c else "cell", f([la, lb, Na, Nb if Nb else -1.0]), f(c["K"]) if "K" in c else "-1")
    if "empty" in c: print(ct(c["empty"])); continue
    print(ct(c["N1"]))
    if "Ntop" in c: print("%.17g" % c["Ntop"]); continue
    print(ct(c["b"])); print(ct(c["b1"]))
    if "region" in c:
        g = c["region"]; print(f([g["x0"], g["s"], g["sj"], g["c"], g["cq"], g["kappa"], g["C"]] + g["g"])); [print(ct(t)) for t in c["far"]]; print(ct(c["v"])); continue
    print(f([c["C"]] + c["g"] + [1.0 if c["steps"] else 0.0, len(c["st"])] + c["st"])); print(f(c["Tp"])); print(ct(c["T"])); print(f(c["D1p"])); print(ct(c["D1"]) if "D1" in c else "none"); assert len(c["final"]) == 1 and c["final"][0][1] == 1.0
    if c["final"][0][0] == "D1>DT": print("D")
    else: q = c["final"][0][2]; print("F", f([q["clog"], q["al"]] + q["sc"] + q["p"])); print(ct([q["m0"], q["m1"], q["eta"]]))
