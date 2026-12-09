"""Mutation tests of code_A/verify_cert.py and of indep_verify.py (hostile audit). Mutated certificates are written to /tmp.
M1: add the forbidden move (0,0) and replace every F_i by the full hull [0, 1 + r_i] (a false claim: K3 says S(1) != [0,2]).
M2: add a component [2.5, 2.6] (outside the hull of S(rho)) to the cell containing rho = 1.
M3: same family, but a = 1/4 (another pair).
M4: drop the move (1,1).
"""
import json, subprocess, sys, copy
src = "../code_A/cert_02826_03755.json"
C = json.load(open(src))
muts = {}
M = copy.deepcopy(C); M["moves"] = [[0, 0]] + M["moves"]; M["cells"] = [[[0.0, 1.0 + M["edges"][i]]] for i in range(len(M["cells"]))]; muts["M1_zero_move_full_hulls"] = M
M = copy.deepcopy(C); M["cells"][830] = M["cells"][830] + [[2.5, 2.6]]; muts["M2_fake_component"] = M
M = copy.deepcopy(C); M["a"] = "1/4"; muts["M3_a_quarter"] = M
M = copy.deepcopy(C); M["moves"] = [m for m in M["moves"] if m != [1, 1]]; muts["M4_drop_move_11"] = M
for name, M in muts.items():
    p = "/tmp/csm_mut_%s.json" % name
    json.dump(M, open(p, "w"))
    r1 = subprocess.run([sys.executable, "verify_cert.py", p], cwd="../code_A", capture_output=True, text=True, timeout=600)
    try:
        o = json.loads(r1.stdout); s1 = "cells_failing_V=%d nonempty=%d" % (o["cells_failing_V"], o["nonempty_cells"])
    except Exception:
        s1 = "ERROR " + (r1.stderr.strip().splitlines() or ["?"])[-1]
    r2 = subprocess.run([sys.executable, "indep_verify.py", p], capture_output=True, text=True, timeout=600)
    try:
        o = json.loads(r2.stdout); s2 = "cells_failing=%d" % o["cells_failing"]
    except Exception:
        s2 = "REJECTED: " + (r2.stderr.strip().splitlines() or ["?"])[-1]
    print("%-26s verify_cert.py: %-40s indep_verify.py: %s" % (name, s1, s2), flush=True)
