"""Recompute one sample with a larger traced radius and report the planar cyclic-consistency checks of graph_stats2
for the window |z| < 12, with the arrivals around each failing node.  Usage: python3 check_cyc.py SEED [R1 R2 ...]"""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
import pipeline as PL

seed = int(sys.argv[1])
Rs = [float(x) for x in sys.argv[2:]] or [19.0, 24.0]
RW = 12.0
for R in Rs:
    S = PL.compute_structure(seed, R, R - 0.5, tracer="c")
    out = PL.graph_stats2(S, RW, RW)
    print(f"seed {seed} R={R}: cyc_bad_zero={out['cyc_bad_zero']} cyc_bad_zero_ms={out['cyc_bad_zero_ms']} "
          f"cyc_bad_max={out['cyc_bad_max']} M_sector_mismatch={out['M_sector_mismatch']}")
    zarr, marr = PL.arrivals(S)
    for kind, arr, pts, rw in (("zero", zarr, S.Z, RW), ("max", marr, S.mx, RW)):
        for i in np.where(np.abs(pts) < rw)[0]:
            lst = arr.get(int(i), [])
            if PL.cycle_multiset_bad(lst) or (kind == "zero" and PL.cycle_violations(lst)):
                print(f"  failing {kind} {i} at {pts[i]:.5f} (|.|={abs(pts[i]):.2f}), {len(lst)} arrivals:")
                for ang, l, r, q in sorted(lst):
                    s = S.sad[S.sidx[q]]
                    print(f"    angle {ang:+.3f} left {l} right {r} saddle {s:.4f} |s|={abs(s):.2f} "
                          f"status {S.st[q].tolist()} lengths {np.round(S.ln[q], 2).tolist()}")
