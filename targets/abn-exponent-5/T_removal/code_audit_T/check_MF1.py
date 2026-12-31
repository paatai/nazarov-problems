# Curated by Paata Ivanisvili
# Fix MF1: w#(x) = (pi g/log 2) int_{e1}^{e2} (s^2-x^2)_+^{1/2} ds/s, e2 = e1 exp(c log 2/(pi g)).  Claim: Lambda w# = c on [-e1,e1], Lambda w# >= -pi g outside.  Direct discretisation of Lambda (not the formula used in the proof).
import numpy as np, math
from numpy.fft import rfft, irfft
for c, pg in ((1.5, 1.), (4., 1.), (3., .7)):
    e1 = 1.; e2 = e1*math.exp(c*math.log(2)/pg); L = 3*e2; n = 2**18; h = 2*L/n; x = -L+h*(np.arange(n)+.5); a = np.abs(x)
    def prim(s, y): r = np.sqrt(np.maximum(s*s-y*y, 0)); return r-y*np.arccos(np.minimum(1, y/np.maximum(s, 1e-300)))      # int (s^2-y^2)^{1/2} ds/s
    w = (pg/math.log(2))*(np.where(a < e2, prim(e2, a), 0)-np.where(a < e1, prim(e1, a), 0)); w = np.maximum(w, 0)
    d = np.arange(-n+1, n).astype(float); k = -1/(h*(d*d-.25))/np.pi; N = 2**20; W = rfft(w, N); K = rfft(np.roll(np.pad(k, (0, N-len(k))), -(n-1)), N); Lw = irfft(W*K, N)[:n]
    inn = a < .98*e1; out = a > 1.02*e1; print(f'c = {c}, pi g = {pg}, e2/e1 = {e2:.2f}: Lambda w# on [-e1,e1]: {Lw[inn].min():.4f} ... {Lw[inn].max():.4f} (claim {c}); minimum outside: {Lw[out].min():.4f} at |x|/e2 = {a[out][Lw[out].argmin()]/e2:.3f} (claim >= {-pg})')
