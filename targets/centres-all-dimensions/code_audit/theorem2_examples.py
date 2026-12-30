# Curated by Paata Ivanisvili
# N121, audit of Theorem 2 (d=4): the reduction 2.1 on sheared bodies {(y,x'): |x'-y a|<=r(y)} in R^4, floating point: (1.2), (1.4)-(1.9) for d=4, (a), (b), (c), Lemma 2.1, and the theorem in both directions.
# Usage: python3 theorem2_examples.py seed seconds
import sys, time, numpy as np
from math import pi, sqrt
seed, Tmax = sys.argv[1], float(sys.argv[2]); sys.argv = ["x", seed, "0"]; src = open(__file__.replace("theorem2_examples", "theorem1_examples")).read(); exec(src[:src.index("for d in (5, 6, 8):")])
P = setup(4); sl = {}; cnt = 0; t0 = time.time(); ph = (np.arange(400)+.5)/400*pi/2; K = (3*pi-9)/2; dnu = 2/pi*(4*np.cos(ph)**3*np.sin(ph)+K*np.cos(ph)**3)*pi/800; th = np.tan(ph); assert abs(P["cs"]-(2-4/pi)) < 1e-12 and abs(P["cs"]+P["Ds"]-(5-4/pi-3*pi/4)) < 1e-12
def low(k, v): sl[k] = min(sl.get(k, 9), float(v))
while time.time()-t0 < Tmax:
    m = rng.integers(2, 7); y = np.r_[0, np.sort(rng.random(m-1)), 1]
    if np.diff(y).min() < 1e-3: continue
    r = conc(y, np.abs(rng.normal(size=m+1))*(rng.random(m+1) < .8)*10**rng.uniform(-2.5, .3)+1e-9); a = rng.choice([0, 1])*10**rng.uniform(-1.5, .7); test(4, P, y, r, a, sl); cnt += 1
    A_, B_ = r[:-1], r[1:]; dy = np.diff(y); R2, R3 = (dy*(A_*A_+A_*B_+B_*B_)/3).sum(), (dy*(A_+B_)*(A_*A_+B_*B_)/4).sum(); rm = r.max(); rr = R3/R2/rm; om = 4*pi/3
    G, W = gl(0, 1, 60); c, wc = P["cc"], P["wc"]; low("Lemma 2.1", 9/8-1/(8*R2/rm**2)-rr); lat = 0.
    for u, v_, ru, rv in zip(y, y[1:], r, r[1:]): X, w_ = gl(u, v_, 16); rx = np.interp(X, y, r); lat += (3*om*rx**2*(np.sqrt(1+(a*c[None]+(rv-ru)/(v_-u))**2) @ wc)*w_).sum()
    S = om*r[0]**3+om*r[-1]**3+lat; Q = om*R3/S; low("(a) (rho/3)r-Q", rm/3*rr-Q)
    base = a*P["Z"][:, None]*y[None]+P["R"][:, None]*r[None]; cm = np.array([P["W"] @ (base-tt*y[None]).max(1) for tt in P["t"]]); AA = (P["wt"]*(P["t"]+P["kp"])*cm).sum(); low("(c) A-int M dnu", AA-(np.maximum((r[None]-th[:, None]*y[None]).max(1), 0)*dnu).sum())
print("d=4: %d bodies; smallest slacks:" % cnt, {k: float("%.3g" % v) for k, v in sl.items()})
