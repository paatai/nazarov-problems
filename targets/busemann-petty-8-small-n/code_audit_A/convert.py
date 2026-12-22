# Curated by Paata Ivanisvili
# writes the certificates of the constructor (json) in the input format of verify.cpp; 17 digits, so the doubles are reproduced exactly
import json, sys
D = json.load(open(sys.argv[1])); assert D["p"] == [1, 3, 4, 6, 8, 12, 20, 40]
f = lambda c: " ".join("%.17g" % t for t in c)
e = D["region1"]; assert e["par"][1] == 0 and e["par"][3] == 0
print("R1", "%.17g" % e["l1"], f([e["par"][0], e["par"][2]])); [print(f(c)) for c in e["cert"]]
for e in D["cells"]:
    print("CELL", f([e["la"], e["lb"]] + e["par"])); [print(f(c)) for c in e["cert"]]
for e in D["nolaw"]:
    print("NO", f(e[:2])); print(f([-1.0] + e[2:]))
