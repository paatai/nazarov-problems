# Curated by Paata Ivanisvili
from math import comb
from overlap_float import par
from scipy.optimize import brentq
FAM = {"38/57": (2, 3, 19), "56/70": (4, 5, 14), "45/63": (5, 7, 9), "36/60": (3, 5, 12)}
def qof(j, k): r = brentq(lambda q: comb(k, j) * par(q)[2] ** j - 1, 1.5, 30); return f"{int(r*4000)+1}/4000"
