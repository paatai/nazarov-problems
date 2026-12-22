# Curated by Paata Ivanisvili
# Hostile audit A of N196: driver for contact.cpp (attack on Lemma 4) over all graphs of graphs.py.
# usage: python3 run_contact.py <binary> <seeds> <steps> [names...]
import subprocess, sys, os, time
from graphs import GRAPHS, BIPARTITE
from patch import write

# (r0, r1*) from lemma23_cuts.py; r0 = -1 marks bipartite graphs (step (4) is not claimed there)
PAR = {
    "square lattice (bipartite control)": (-1, 2), "Heisenberg <x,y> (bipartite control)": (-1, 3), "p4, <r,t>": (-1, 4),
    "triangular lattice": (1, 2), "king's graph": (1, 2), "Z^2, (1,0),(2,0),(0,1)": (1, 2), "Z^2, (1,0),(0,1),(4,0)": (2, 2),
    "kagome = L(honeycomb), p3": (1, 3), "L(square lattice)": (1, 2), "p3, <r,t>: triangles plus lines": (1, 3),
    "snub square 3.3.4.3.4 (p4)": (1, 2), "3.12.12 (triangles, degree 3)": (1, 9), "Z^2 x Z/3 (triangle fibres)": (1, 2),
    "Z^2 x Z/3, (1,0,1),(0,1,1),(1,1,0)": (4, 2), "Z^2 x K_5": (1, 2), "Z^2 x C_5": (2, 2), "Z^2 x C_7": (3, 2), "Z^2 x C_9": (4, 2), "Z^2 x C_11": (5, 2), "Z^2 x C_15": (7, 2), "Z^2 x Petersen": (2, 2), "Z^2[K_3]": (1, 1),
    "triangular[3K_1]": (1, 1), "Z^3, e1,e2,e3,e1+e2": (1, 2), "Heisenberg x,y,z": (2, 2), "Heisenberg x,y,xy": (1, 3),
    "tricosm group t,e1": (3, 4), "Fabrykowski-Gupta group a,t": (1, 9)}

if __name__ == "__main__":
    binary, seeds, steps = sys.argv[1], sys.argv[2], sys.argv[3]
    names = sys.argv[4:] or list(GRAPHS)
    tmp = "/tmp/audit_n196_A/p/run.txt"
    for name in names:
        r0, r1 = PAR[name]; last = None
        for R in map(int, os.environ.get("RLIST", "4,6,8").split(",")):
            n, d, RR = write(name, R + 1, tmp, 1300)
            if RR < R + 1: break
            t = time.time()
            out = subprocess.run([binary, "climb", tmp, "1", seeds, steps, str(r1), str(r0), str(R)], capture_output=True, text=True, env=dict(os.environ, OPENBLAS_NUM_THREADS="1"))
            print(f"{name:38s} R={R:2d} |patch|={n:5d} | {out.stdout.strip()} {out.stderr.strip()} [{time.time()-t:.0f}s]", flush=True)
