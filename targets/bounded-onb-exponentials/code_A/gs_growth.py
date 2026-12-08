"""Growth test (constructor_A §7): frequency-ordered Gram-Schmidt basis in L^2(1_{[-1,2]}),
sup over I = [0,1], for the configuration families that gave the largest values in gs_test.py.
Usage: python3 gs_growth.py dps
"""
import sys
import mpmath as mp
from gs_test import onb_sup

mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 300


def cantor(N, ratio, top):
    pts = [mp.mpf(0)]
    s = mp.mpf(top)
    while len(pts) < N:
        pts = pts + [p + s for p in pts]
        s = s * ratio
    return sorted(pts)


def fams(N):
    n = N // 2
    e = mp.mpf('0.05')
    yield f"two clusters gap=0.5n", [e * j for j in range(n)] + [n / 2 + e * j for j in range(n)]
    yield f"two clusters gap=n", [e * j for j in range(n)] + [n + e * j for j in range(n)]
    yield f"two clusters gap=2n", [e * j for j in range(n)] + [2 * n + e * j for j in range(n)]
    yield f"cluster + AP step 4", [e * j for j in range(n)] + [3 + 4 * j for j in range(n)]
    yield f"cluster + AP step 1", [e * j for j in range(n)] + [3 + j for j in range(n)]
    yield f"Cantor ratio 1/4 top N", cantor(N, mp.mpf(1) / 4, N)
    yield f"Cantor ratio 1/3 top N/2", cantor(N, mp.mpf(1) / 3, N / 2)


if __name__ == "__main__":
    for N in [16, 32, 48, 64]:
        for name, xis in fams(N):
            gs, lo, cond = onb_sup(xis, 'leb', ngrid=161)
            print(f"N={len(xis):3d} {name:28s} GS={float(gs):.3f} Loewdin={float(lo):.3f} cond={float(cond):.1e}",
                  flush=True)
