"""Geometry of the observed double edges: face area of the degree-2 maximum from the flux identity
area = (theta_a + theta_b)/2 (theta = angle between the two separatrix arrivals at a zero), spacings and det Hess of
the saddle-maximum-saddle triple.  Usage: python3 lens_faces.py"""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import numpy as np
import pipeline as PL

CASES = [(201963, complex(-5.641852856919961, -15.525672158799274), complex(-3.522284738778755, -14.039181314128529)),
         (203040, complex(5.6269276829, 9.3464057541), complex(7.1211368641, 11.1839657832))]
out = []
for seed, a0, b0 in CASES:
    S = PL.compute_structure(seed, 19.0, 18.5, tracer="c")
    ia, ib = int(np.argmin(np.abs(S.Z - a0))), int(np.argmin(np.abs(S.Z - b0)))
    qs = [q for q in range(len(S.sidx)) if np.all(S.st[q] == 1) and {int(S.tg[q, 0]), int(S.tg[q, 1])} == {ia, ib}]
    th = {}
    for iz in (ia, ib):
        angs = [float(np.angle(S.fp[q, r] - S.Z[iz])) for q in qs for r in (0, 1) if int(S.tg[q, r]) == iz]
        d = abs(angs[0] - angs[1]) % (2 * np.pi)
        th[iz] = min(d, 2 * np.pi - d)
    m = [int(k) for k in set(S.tg[qs[0], 2:]) & set(S.tg[qs[1], 2:])][0]
    s1, s2 = S.sad[S.sidx[qs[0]]], S.sad[S.sidx[qs[1]]]
    allm = [S.mx[int(k)] for q in qs for k in S.tg[q, 2:] if int(k) != m]
    rec = dict(seed=seed, a=[S.Z[ia].real, S.Z[ia].imag], b=[S.Z[ib].real, S.Z[ib].imag],
               theta_a=th[ia], theta_b=th[ib], face_area=(th[ia] + th[ib]) / 2,
               m=[S.mx[m].real, S.mx[m].imag], D_m=float(S.Dm[m]),
               saddles=[[s.real, s.imag, float(S.Ds[S.sidx[q]])] for s, q in zip((s1, s2), qs)],
               dist_s1_m=abs(s1 - S.mx[m]), dist_s2_m=abs(s2 - S.mx[m]), dist_s1_s2=abs(s1 - s2),
               dist_a_b=abs(S.Z[ia] - S.Z[ib]),
               angle_s1_m_s2_deg=float(np.degrees(abs(np.angle((s1 - S.mx[m]) / (s2 - S.mx[m]))))),
               other_maxima=[[z.real, z.imag] for z in allm])
    out.append(rec)
    print(json.dumps(rec, default=float))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "lens_faces.json"), "w") as fh:
    json.dump(out, fh, indent=1, default=float)
