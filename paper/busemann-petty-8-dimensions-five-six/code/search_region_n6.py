# Curated by Paata Ivanisvili
"""n = 6, the cell 1 <= lambda <= 1.003 (Proposition 6.3 of the paper): the routine region_one of search_n5.py (ball arithmetic) with the parameters
x0 = 1.3, eps = 0.34, eps' = 0.29, c = 0.033, c' = 0.374, kappa = 1/4.  The record (multipliers, constants) goes to region_n6.json."""
import json, os, sys
sys.argv = [sys.argv[0], "6"]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
import search_n5 as P
P.region_one(1.003, 1.30, 0.34, 0.29, 0.033, 0.374, 0.25)
json.dump(P.LOG[0], open("region_n6.json", "w")); print("VERIFIED: n = 6, 1 <= lambda <= 1.003, F >= (x-1)^2/4")
