# Curated by Paata Ivanisvili
# Hostile audit A of N196: driver for ballscan.cpp over all graphs.  usage: python3 run_ballscan.py <binary> <trials> <vmax> [names]
import subprocess, sys, os
from graphs import GRAPHS
from patch import write
if __name__ == "__main__":
    b, T, vmax = sys.argv[1], sys.argv[2], int(sys.argv[3])
    print("contact depth of C = B(o,R): value for the ball / largest value over", T, "random perturbations of the last two layers")
    for name in sys.argv[4:] or list(GRAPHS):
        n, d, R = write(name, int(os.environ.get("RMAX", "22")), "/tmp/audit_n196_A/p/bs2.txt", vmax)
        out = subprocess.run([b, "/tmp/audit_n196_A/p/bs2.txt", "1", T], capture_output=True, text=True)
        print(f"{name:38s} {out.stdout.strip()} {out.stderr.strip()}", flush=True)
