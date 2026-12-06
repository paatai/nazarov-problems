"""Sweep all free k-iamonds: corner test W(P, r) (wedge_test.py, Lemma 8.2), then the triangle tiling SAT for the
survivors on the triangles of side L in the given list.

usage: python3 sweep_k.py k r L1 [L2 ...] [--tl SECONDS]
"""
import sys
import json
import time
from polyiamond_all import free_polyiamonds
from polyiamond_tiling import cell_verts, region_tri, solve_tile
from wedge_test import wedge

if __name__ == "__main__":
    args = sys.argv[1:]
    tl = None
    if "--tl" in args:
        i = args.index("--tl")
        tl = float(args[i + 1])
        args = args[:i] + args[i + 2:]
    k, r = int(args[0]), int(args[1])
    Ls = [int(a) for a in args[2:]]
    t0 = time.time()
    polys = free_polyiamonds(k)
    print(f"{len(polys)} free {k}-iamonds ({time.time()-t0:.1f}s)", flush=True)
    survivors = []
    for pi, P in enumerate(polys):
        ok, _ = wedge(P, r)
        if ok:
            survivors.append(pi)
    print(f"corner test r={r}: {len(survivors)} survivors: {survivors}", flush=True)
    log = open(f"sweep{k}_log.txt", "a")
    log.write(f"{len(polys)} free {k}-iamonds; corner test r={r}: {len(survivors)} survivors {survivors}\n")
    for L in Ls:
        region = region_tri(L)
        for pi in survivors:
            P = polys[pi]
            label = f"poly{k}#{pi} tri L={L}"
            ok, chosen = solve_tile([cell_verts(c) for c in P], region, label, tl, quiet=True)
            log.write(f"{label}: {ok}\n")
            log.flush()
            if ok:
                fn = f"polyiamond{k}_{pi}_tri_{L}.json"
                json.dump({"k": k, "poly": P, "L": L, "cells": region, "tiles": chosen}, open(fn, "w"))
                print("FOUND, saved", fn, flush=True)
    for pi in survivors:
        log.write(f"survivor poly{k}#{pi}: {polys[pi]}\n")
    log.close()
