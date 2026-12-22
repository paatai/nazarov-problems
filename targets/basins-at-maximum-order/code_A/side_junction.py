# Curated by Paata Ivanisvili
# Evidence only (the proof does not use it).  Side junction of a crest: J = e^{X/2} + e^{-1-X/2} + p(X), X = z^2.
# Target T = (e^{nX/2} + e^{-n} e^{-nX/2})^{1/n}.  We look for a real polynomial p with J close to T on the line X real
# (x-axis: X = x^2 >= 0, y-axis: X = -y^2 <= 0), relative to e^{|X|/2}: weighted least squares in Laguerre-type scaling.
import numpy as np
from mpmath import mp
mp.dps = 60
def target(X, n):
    m = np.maximum(n*X/2, -n - n*X/2); s = np.minimum(n*X/2, -n - n*X/2)
    return np.exp((m + np.log1p(np.exp(s - m)))/n)
def run(n, deg):
    X = np.concatenate([-np.linspace(0, 90, 3000)[::-1], np.linspace(0, 90, 3000)[1:]])
    w = np.exp(-np.abs(X)/2)
    q = (target(X, n) - np.exp(X/2) - np.exp(-1 - X/2))*w
    # orthonormal polynomials for the weight w^2 on the grid (Stieltjes), values already multiplied by w
    P = [w/np.linalg.norm(w)]; cur = P[0]; prev = 0*cur; b = 0.
    for k in range(deg):
        v = X*cur - b*prev; v = v - (v@cur)*cur
        for _ in range(2):
            for u in P: v = v - (v@u)*u
        b = np.linalg.norm(v); prev, cur = cur, v/b; P.append(cur)
    P = np.array(P); c = P@q; r = c@P - q
    J = (np.exp(X/2) + np.exp(-1 - X/2))*w + c@P          # J e^{-|X|/2}
    pos = X >= 0; U = np.log(np.abs(J)) + np.where(X >= 0, 0, 0)  # |J| e^{-|z|^2/2}: on both axes |z|^2=|X|
    x = np.sqrt(np.abs(X)); Um = U[pos]; Us = U[~pos][::-1]; ys = x[~pos][::-1]
    print('n=%d deg=%d  sup error=%.1e  main crest: U in [%.1e, %.1e]; side crest: U(0)=%.3f, U(1)=%.3f, U(3)=%.3f, U(9)=%.4f, largest rise outward=%.1e'
          % (n, deg, np.abs(r).max(), Um.min(), Um.max(), Us[0], np.interp(1, ys, Us), np.interp(3, ys, Us), np.interp(9, ys, Us), (Us - np.minimum.accumulate(Us)).max()))
for n in (2, 4, 6):
    for deg in (10, 40, 120, 300): run(n, deg)
