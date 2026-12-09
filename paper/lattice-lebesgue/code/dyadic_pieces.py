"""Dyadic pieces at theta = 0 for Section 12 (Table 2) of the paper.

For each set R and pair (a, b) it prints max over v in [-N, 2N]^2 of
    Pi_{a,b}(R; v, 0) = int_{D_{a,b}} | sum_{k in R} w_{a,b}(k - v) e(k.t) | dt,
computed by pieces_check.pieces (exact window values, linear FFT convolution, Gauss-Legendre
quadrature with n nodes on each of the two intervals of S_a and of S_b).  Evidence only.

Sets (as in pieces_check.build): square = Q_N; diamond = {|k1-c|+|k2-c| <= N-1}, c = (N-1)/2;
octagon = the square [-(N-1)/4, 5(N-1)/4]^2 cut by |k1-c|+|k2-c| <= 5(N-1)/4.

usage: python3 dyadic_pieces.py > dyadic_pieces.txt   (about 2.5 minutes, FFTs on two threads)
"""
from pieces_check import pieces

N64_PAIRS = [(3, 3), (3, 4), (3, 5), (4, 4), (4, 5), (5, 5)]
CASES = (
    [(kind, 64, n, N64_PAIRS) for n in (10, 20) for kind in ("square", "diamond", "octagon")]
    + [("diamond", 128, 10, [(3, 4), (3, 5), (3, 6)]), ("diamond", 256, 8, [(3, 6), (3, 7)])]
)

if __name__ == "__main__":
    for kind, N, n, pairs in CASES:
        for a, b in pairs:
            acc, vmax = pieces(kind, N, a, b, n)
            print(f"{kind} N={N} (a,b)=({a},{b}) GL n={n}: max_v T = {acc.max():.4f} "
                  f"at v=({int(vmax[0])},{int(vmax[1])})", flush=True)
    print("DONE")
