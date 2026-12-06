"""Negative controls for alib.py: each line must print False (predicate correctly refuses),
except the last-but-one, which is a true statement (see the paper)."""
import numpy as np
from flint import arb, acb
import alib
from alib import Pert, box, cover_box, cover_segment
from cert_D import gD, DX, YT, YB, EPS
M = Pert(gD, EPS, 2.0)
print("Ux_neg on x=-dx (left side of Q+):", cover_segment(M.Ux_neg, complex(-DX, YB), complex(-DX, YT), maxdepth=8))
print("Re w<-1 near max at 0:", cover_box(M.Rew_lt_m1, -0.01, 0.01, -0.01, 0.01, maxdepth=8))
print("grad!=0 on box containing saddle s+:", cover_box(M.grad_nonzero, -0.01, 0.01, 0.26, 0.275, maxdepth=8))
print("grad!=0 on box containing max 0:", cover_box(M.grad_nonzero, -0.005, 0.005, -0.005, 0.005, maxdepth=8))
A = np.loadtxt("../walls/wall_D.txt"); W = A[:, 0] + 1j * A[:, 1]
k = 100; a, b = W[k], W[k + 1]
d = acb(float(b.real), float(b.imag)) - acb(float(a.real), float(a.imag))
print("W+ seg with LEFT normal (wrong side):", cover_segment(lambda z: M.flux(z, acb(0, 1) * d, -1), a, b, maxdepth=8))
print("W+ seg ascending inflow (wrong flow):", cover_segment(lambda z: M.flux(z, acb(0, -1) * d, +1), a, b, maxdepth=8))
# huge perturbation must break the saddle box
M2 = Pert(gD, arb("1e-2"), 2.0)
print("Re w<-1 on Q+ with eps=1e-2:", cover_box(M2.Rew_lt_m1, -DX, DX, YB, YT, maxdepth=8))
print("U_y>0 top of Q+ with eps=1e-2:", cover_segment(M2.Uy_pos, complex(-DX, YT), complex(DX, YT), maxdepth=8))
