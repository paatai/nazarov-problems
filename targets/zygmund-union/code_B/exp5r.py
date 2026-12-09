"""Refined search for exp5: greedy growth from a seed cluster, then single-element moves, in [0, W).
Usage: python3 exp5r.py W seed [S0 as comma list]
"""
import sys, time
import numpy as np
from exp5 import splits, lam_arc, arb_certificate, R_list


def greedy(S, W, m):
    S = sorted(S)
    val = lam_arc(S, m)
    improved = True
    while improved:
        improved = False
        best = (val, None, None)
        for x in range(W):
            if x in S:
                continue
            c = sorted(S + [x])
            if splits(c) is None:
                continue
            v = lam_arc(c, m)
            if v < best[0]:
                best = (v, c, ("add", x))
        for i in range(len(S)):
            for x in range(W):
                if x in S:
                    continue
                c = sorted(S[:i] + S[i + 1:] + [x])
                if splits(c) is None:
                    continue
                v = lam_arc(c, m)
                if v < best[0] * (1 - 1e-9):
                    best = (v, c, ("move", S[i], x))
        if best[1] is not None:
            val, S = best[0], best[1]
            improved = True
            print("    %s -> %.6e (#S = %d)" % (best[2], val, len(S)), flush=True)
    return S, val


def main():
    W = int(sys.argv[1])
    m = 0.25
    S0 = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0, 1, 2, 3]
    t0 = time.time()
    S, val = greedy(S0, W, m)
    sp = splits(S)
    q = arb_certificate(S, m)
    print("W = %d: lambda_min = %.6e, #S = %d, S = %s, J_A = %s, J_B = %s, R(J_A) = %d, R(J_B) = %d, R(S) = %d" % (
        W, val, len(S), S, sp[0], sp[1], R_list(sp[0]), R_list(sp[1]), R_list(S)))
    print("certified upper bound for c_91(1/4): %s (%.1fs)" % (q.str(12, radius=True), time.time() - t0))


if __name__ == "__main__":
    main()
