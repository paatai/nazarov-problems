"""Family counts under the enumeration conventions of the other checkers (consistency check only).
Uses the geometric admissibility of a2v2_verify.py; no weights are needed."""
import numpy as np

from a2v2_verify import PLO, PHI, L, corners, geom_adm

P = np.arange(PLO, PHI + 1)
P1, P2 = np.meshgrid(P, P, indexing="ij")
res = {}


def add(key, val):
    res[key] = res.get(key, 0) + int(val)


for s1 in (1, -1):
    for s2 in (1, -1):
        for m in range(0, 129):
            X0, X1 = corners(P1, s1, m, 2)
            Y0, Y1 = corners(P2, s2, m, 2)
            cr, ins = geom_adm(X0, X1, Y0, Y1)
            in_box = (X0 >= 0) & (X1 <= 4 * L) & (Y0 >= 0) & (Y1 <= 4 * L)
            meets_open_box = (X0 < 4 * L) & (X1 > 0) & (Y0 < 4 * L) & (Y1 > 0)
            # theta = 1 and theta = 0 squares
            a0, b0 = corners(P1, s1, m, 0)
            c0, d0 = corners(P2, s2, m, 0)
            a1, b1 = corners(P1, s1, m, 4)
            c1, d1 = corners(P2, s2, m, 4)
            meets_closed_box_1 = (a1 <= 4 * L) & (b1 >= 0) & (c1 <= 4 * L) & (d1 >= 0)
            cr1, _ = geom_adm(a1, b1, c1, d1)
            if m >= 1:
                cr0, _ = geom_adm(a0, b0, c0, d0)
            else:
                cr0 = np.zeros_like(cr)
            add("m<=128 open, meets open box (0,128)^2", (cr & meets_open_box).sum())
            add("m<=128 open, meets open box, leaving box", (cr & meets_open_box & ~in_box).sum())
            q1_in_pad = (a1 >= -129 * 4) & (b1 <= 257 * 4) & (c1 >= -129 * 4) & (d1 <= 257 * 4)
            add("m<=128 Q_1 in [-129,257]^2: open", (cr & q1_in_pad).sum())
            add("m<=128 Q_1 in [-129,257]^2: open, inside V", (cr & q1_in_pad & ins).sum())
            add("m<=128 Q_1 in [-129,257]^2: open, in box, crossing a hole", (cr & q1_in_pad & in_box & ~ins).sum())
            add("m<=128 Q_1 in [-129,257]^2: open, leaving box", (cr & q1_in_pad & ~in_box).sum())
            if m <= 127:
                add("m<=127 families with Q_1 meeting closed box", meets_closed_box_1.sum())
                add("m<=127 open, Q_1 meets closed box", (cr & meets_closed_box_1).sum())
                add("m<=127 theta=1 adm, Q_1 meets closed box", (cr1 & meets_closed_box_1).sum())
                add("m<=127 theta=0 adm, Q_1 meets closed box", (cr0 & meets_closed_box_1).sum())
                add("m<=127 open, meets open box", (cr & meets_open_box).sum())
for k, v in res.items():
    print(f"{k}: {v}")
