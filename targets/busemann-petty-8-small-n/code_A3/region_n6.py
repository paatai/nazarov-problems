# Curated by Paata Ivanisvili
"""n = 6, the cell 1 <= lambda <= 1.003 (constructor_A3.md, Section 6): the routine region_one of ../code_A2/p8_n.py (ball arithmetic) with the parameters
x0 = 1.3, eps = 0.34, eps' = 0.29, c = 0.033, c' = 0.374, kappa = 1/4.  The record (multipliers, constants) goes to region_n6.json."""
import json, os, sys
sys.argv = [sys.argv[0], "6"]; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_A2"))
sys.dont_write_bytecode = True
import p8_n as P
P.region_one(1.003, 1.30, 0.34, 0.29, 0.033, 0.374, 0.25)
json.dump(P.LOG[0], open("region_n6.json", "w")); print("VERIFIED: n = 6, 1 <= lambda <= 1.003, F >= (x-1)^2/4")
