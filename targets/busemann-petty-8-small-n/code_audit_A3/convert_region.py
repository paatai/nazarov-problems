# Curated by Paata Ivanisvili
# writes region_n6.json (data only) in the plain input format of region6_check.cpp
import json, sys
f = lambda L: " ".join("%.17g" % t for t in L); ct = lambda c: f([c[0], c[1], len(c[2])] + list(c[2]))
c = json.load(open(sys.argv[1])); print(f(c["cell"][:2])); print(ct(c["N1"])); print(ct(c["b"])); [print(ct(t)) for t in c["far"]]; print(ct(c["v"])); g = c["region"]
print(f([g["x0"], g["s"], g["sj"], g["c"], g["cq"], g["kappa"], g["C"]] + g["g"]))
