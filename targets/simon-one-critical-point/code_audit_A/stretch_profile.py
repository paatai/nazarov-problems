# Curated by Paata Ivanisvili
# usage: python3 stretch_profile.py infile outfile
# x(j) -> x(j/2)/4 for a sequence on the line: even and odd sites are interpolated separately (degree-5 splines),
# so that both slowly varying components, x_0 and (-1)^j x_pi, are stretched.  Used for the continuum limit in check4.
import sys
import numpy as np
from scipy.interpolate import make_interp_spline

x = np.loadtxt(sys.argv[1])
L, pad = len(x), 20
X = np.concatenate([np.zeros(pad), x, np.zeros(pad)])
t = np.arange(-pad, L + pad)
ev, od = make_interp_spline(t[0::2], X[0::2], k=5), make_interp_spline(t[1::2], X[1::2], k=5)
j = np.arange(0, 2 * (L + 20))
u = j / 2.0 - 10
x0, xp = (ev(u) + od(u)) / 2, (ev(u) - od(u)) / 2
np.savetxt(sys.argv[2], (x0 + (-1.0) ** j * xp) / 4, fmt="%.17g")
