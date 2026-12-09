"""Diagnostics for the two-cluster GS basis of two_cluster_flint.py that are not dominated by the endpoint size
b_L of the Chebyshev block: sup over the central half x in [1/4, 3/4] of I (all functions, block 2), and the
pointwise ratio rho = max_{m, x in I} |u_m(x)| / (K(x,x)/N)^{1/2}.
Usage: python3 two_cluster_centre.py L prec n1,n2 r1,r2,... [tag].  Evidence only."""
import os, sys, time
from two_cluster_flint import gs_values

def diag(n, D, L, prec, ngrid=241):
    fl, rad = gs_values(n, D, L, prec, ngrid)
    N = 2 * n
    cen = [i for i in range(ngrid) if ngrid // 4 <= i <= 3 * (ngrid - 1) // 4]
    c_all = max(fl[m][i] for m in range(N) for i in cen)
    c_2 = max(fl[m][i] for m in range(n, N) for i in cen)
    rho = 0.0
    for i in range(ngrid):
        k = (sum(fl[m][i] ** 2 for m in range(N)) / N) ** 0.5
        rho = max(rho, max(fl[m][i] for m in range(N)) / k)
    return c_all, c_2, rho, rad

if __name__ == "__main__":
    L = float(sys.argv[1]); prec = int(sys.argv[2])
    ns = [int(s) for s in sys.argv[3].split(",")]
    rs = [float(s) for s in sys.argv[4].split(",")]
    tag = sys.argv[5] if len(sys.argv) > 5 else ""
    out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"two_cluster_centre_L{L:g}{tag}.txt"), "a")
    def say(s=""):
        print(s, flush=True); out.write(s + "\n"); out.flush()
    say(f"# L = {L}, prec = {prec}; n, D/n, central sup (all, block 2), pointwise sup/barrier rho, radius, time")
    for n in ns:
        for r in rs:
            t0 = time.time()
            a, b, rho, rad = diag(n, r * n, L, prec)
            say(f"n={n:4d} D/n={r:5.2f}  centre={a:7.4f}  centre2={b:7.4f}  rho={rho:6.4f}  rad={rad:.1e}  "
                f"{time.time() - t0:6.1f}s")
    out.close()
