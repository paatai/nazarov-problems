"""Negative controls for alib.py: each control must print False (predicate correctly refuses),
except "Re w<-1 on Q+ with eps=1e-2", which is a true statement (see the paper).
The last line compares every printed value with these expected values."""
import numpy as np
from flint import arb, acb
import alib
from alib import Pert, box, cover_box, cover_segment
from cert_D import gD, DX, YT, YB, EPS
RES = []


def show(name, value, expected=False):
    print(name, value)
    RES.append(value == expected)


M = Pert(gD, EPS, 2.0)
show("Ux_neg on x=-dx (left side of Q+):", cover_segment(M.Ux_neg, complex(-DX, YB), complex(-DX, YT), maxdepth=8))
show("Re w<-1 near max at 0:", cover_box(M.Rew_lt_m1, -0.01, 0.01, -0.01, 0.01, maxdepth=8))
show("grad!=0 on box containing saddle s+:", cover_box(M.grad_nonzero, -0.01, 0.01, 0.26, 0.275, maxdepth=8))
show("grad!=0 on box containing max 0:", cover_box(M.grad_nonzero, -0.005, 0.005, -0.005, 0.005, maxdepth=8))
A = np.loadtxt("../walls/wall_D.txt"); W = A[:, 0] + 1j * A[:, 1]
k = 100; a, b = W[k], W[k + 1]
d = acb(float(b.real), float(b.imag)) - acb(float(a.real), float(a.imag))
show("W+ seg with LEFT normal (wrong side):", cover_segment(lambda z: M.flux(z, acb(0, 1) * d, -1), a, b, maxdepth=8))
show("W+ seg ascending inflow (wrong flow):", cover_segment(lambda z: M.flux(z, acb(0, -1) * d, +1), a, b, maxdepth=8))
# huge perturbation: Re w < -1 on Q+ still holds for eps = 1e-2 (expected True), but the top side of Q+ breaks
M2 = Pert(gD, arb("1e-2"), 2.0)
show("Re w<-1 on Q+ with eps=1e-2:", cover_box(M2.Rew_lt_m1, -DX, DX, YB, YT, maxdepth=8), expected=True)
show("U_y>0 top of Q+ with eps=1e-2:", cover_segment(M2.Uy_pos, complex(-DX, YT), complex(DX, YT), maxdepth=8))
print("ALL NEGATIVE CONTROLS BEHAVE AS EXPECTED" if all(RES) else "SOME NEGATIVE CONTROL DID NOT BEHAVE AS EXPECTED")
