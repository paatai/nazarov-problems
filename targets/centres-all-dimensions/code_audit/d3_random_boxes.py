# Curated by Paata Ivanisvili
"""N121, d = 3 (HIGHER_1.md, version 3, Part A): test of the function LBI of the unchanged program with random boxes (floating point, not a proof).
For a box and parameters the four numbers H(zeta,mu) of (2.15) are computed here directly from their DEFINITION: numerical integration of rho, ell, Lambda; q = derivative of the least concave
majorant of y -> int_0^y(sigma theta+Lambda) (a convex hull), cut off at -kappa1; the supremum EE(q,s) = sup{e(b)+qb: b >= -s} by Newton's method.  No closed form, table or cell bound of Section 3 is used.
Then LBI <= min H must hold, and H > 0 where LBI > 0.   Usage: python3 d3_random_boxes.py seed seconds libd3.so"""
import sys, time, ctypes, numpy as np
seed, sec, lib = int(sys.argv[1]), float(sys.argv[2]), ctypes.CDLL(sys.argv[3]); rng = np.random.default_rng(seed); pi = np.pi; E0 = .5-pi/12
for f in ("lib_LB", "lib_search", "lib_Eplus"): getattr(lib, f).restype = ctypes.c_double
assert lib.lib_init() == 1; D8, D10 = ctypes.c_double*8, ctypes.c_double*10
e = lambda b: b*(.5/np.sqrt(1+b*b)-pi/12-np.arctan(b)/6); e1 = lambda b: .5/(1+b*b)**1.5-pi/12-(np.arctan(b)+b/(1+b*b))/6; e2 = lambda b: -(1.5*b/np.sqrt(1+b*b)+1/3)/(1+b*b)**2
bs = -2/np.sqrt(77); BG = np.r_[bs, np.linspace(bs+1e-6, 3, 4000), np.geomspace(3.001, 1e6, 4000)]; EG = -e1(BG)                 # -e' increases on [bs, oo)
def EE(q, s):                                                                                                                  # q <= pi/6, s >= 0 (arrays)
    b = np.interp(q, EG, BG)
    for _ in range(4): b = np.where((q > EG[0]) & (b < 1e3), np.maximum(bs, b-(e1(b)+q)/np.where(e2(b) == 0, -1e-9, e2(b))), b)
    top = np.where((q > EG[0]) & (b >= -s), np.where(b > 9e2, np.minimum(2/3, e(b)+q*b+1e-6*(b > 9e5)), e(b)+q*b), -9e9); return np.maximum(top, e(-s)-q*s)
GX, GW = np.polynomial.legendre.leggauss(24); GX, GW = (GX+1)/2, GW/2; X4, W4 = np.polynomial.legendre.leggauss(4); X4, W4 = (X4+1)/2, W4/2
def H(box, par, k, R=1):                                                                                                            # the numbers H(zeta,mu1), H(zeta,m2), zeta = z_{k+1}, and the size of the terms
    CO = np.cos((np.arange(160*R)+.5)*pi/160/R)                                                                               # R = refinement of the integration
    m1, m2, a1, a2, T1, T2, z1, z2 = box; sg, l = par[:2]; th, k0, k1, xi = par[2+k], par[4+k], par[6+k], par[8+k]; ze = (z1, z2)[k]
    if T2 < 1: That, Dl, Dd = T2, (T2-T1)/(1-T1), 1.; mu1 = m1*(1-Dl)
    else: That, Dl, Dd = T1, 0., 1/T1; mu1 = m1*T1
    V = 1-That; r = np.sqrt(max(0, 1-l*l)); e0 = 1-r; eh = np.sqrt(1+a2*a2)-l-r*a2 if a2 > r/l else 0.
    rho = lambda y: 1-e0+np.where(y < z2, e0*(1+4*(z2-y)/(1-y)), 0); zp = lambda y: np.maximum(z2-y, 0); ell = lambda y: l*(y-ze)-.5*m2*rho(y)-eh*zp(y)
    def Q(f): return sum((B-A)*(GW*f(A+(B-A)*GX)).sum() for A, B in ((That, max(That, z2)), (max(That, z2), 1.)) if B > A)
    h = lambda y: (1-y)/V; r2 = .5*Q(lambda y: rho(y)*h(y)**2); r1 = Q(lambda y: rho(y)*(1+h(y))*h(y)); r0 = Q(lambda y: zp(y)*h(y))
    n = np.unique(np.r_[0, np.geomspace(min(That, m2)*1e-3, That, 260*R), np.linspace(0, That, 260*R), min(z2, That), min(T1, That)]); d = np.diff(n)
    La = np.r_[0, np.cumsum(d*(ell(n[:-1, None]+d[:, None]*X4) @ W4))]; mid = n[:-1]+d/2; Lm = La[:-1]+d/2*(ell(n[:-1, None]+d[:, None]/2*X4) @ W4); G = np.r_[0, np.cumsum(d*(La[:-1]+4*Lm+La[1:])/6)]+sg*th*n
    hull = [0]                                                                                                                 # least concave majorant of G: upper convex hull of the points (n,G)
    for i in range(1, len(n)):
        while len(hull) > 1 and (G[hull[-1]]-G[hull[-2]])*(n[i]-n[hull[-1]]) <= (G[i]-G[hull[-1]])*(n[hull[-1]]-n[hull[-2]]): hull.pop()
        hull.append(i)
    q1 = np.repeat([(G[b]-G[a])/(n[b]-n[a]) for a, b in zip(hull, hull[1:])], np.diff(hull)); q = np.maximum(q1/sg, -k1)
    if q.max()+xi > pi/6+1e-9 or -k0+xi > pi/6 or th+xi > pi/6+1e-12: return None
    ac = np.where(CO < 0, a2, a1)*CO; s = np.maximum(pi*m2/(1-mid)[:, None]-ac, 0); I = (d*EE(np.minimum(pi/6, q[:, None]+xi*CO), s).mean(1)).sum(); J = EE(-k0+xi*CO, np.maximum(pi*m2/V-ac, 0)).mean()
    loss = 0. if T2 >= 1 else m2*Dl*max(0, (sg*q-sg*th-Lm)[mid > T1].max()); L0 = l*V/2*((1+2*That)/3-ze); al = max(0, -L0+.5*m2*r1+eh*r0+sg*(k0+xi)); LT = La[-1]
    f = lambda mu: mu*(sg*th+LT)-sg*I-loss+mu*(L0-eh*r0)-mu*mu*r2+sg*k0*mu-sg*V*J-Dd*3*m2*al**2/(2*l*V*V)+.5*sg*xi*a1+sg*(ze-1/3)
    return f(mu1), f(m2), abs(sg*I)+abs(m2*LT)+abs(sg*J)+m2*m2+1e-3*Dd*3*m2*al**2/(2*l*V*V)              # (rounding errors of the last term are about 1e-16/V)
for q in (-.9, -.28, -.2751, -.1, .2, .5, .5235): b = np.linspace(-.2279, 400, 4000001); assert abs((e(b)+q*b).max()-EE(np.array([q]), np.array([.2279]))[0]) < 2e-7 and lib.lib_Eplus(ctypes.c_double(q)) >= EE(np.array([q]), np.array([.2279]))[0]-1e-12
def box():
    m = 10**rng.uniform(-6, .204); t = rng.integers(6); u = 10**rng.uniform(-6, -1); w = lambda: 10**rng.uniform(-4, -1)
    T1, T2 = ((0, u) if t == 0 else (1-u, 1.) if t == 1 else (max(0, u-u*w()), u+u*w()) if t == 2 else (1-u*(1+w()), 1-u*(1-w())) if t == 3 else (lambda c, r: (max(0, c-r), min(.9999, c+r)))(rng.random(), w()))
    a = rng.choice([0, rng.uniform(0, 4.9), min(4.9, abs(rng.normal())*10*np.sqrt(m))]); z = np.clip(rng.choice([rng.uniform(1/6, 1/3+.0558), 1/3+rng.normal()*8*m]), 1/6, 1/3+.0558); r = w()*min(1, 30*m); z1, z2 = z-r/2, z+r/2
    if z1 < 1/3 < z2: z1, z2 = (z1, 1/3-1e-16) if rng.random() < .5 else (1/3, z2)
    return np.array([m, m*(1+rng.uniform(.002, .04)), max(0, a-w()*min(1, 9*np.sqrt(m))), a+w()*min(1, 9*np.sqrt(m)), T1, T2, z1, z2]), t
cnt = {}; worst = 9e9; fine = 0; ratio = []; Hmin = 9e9; bad = 0; t0 = time.time(); names = ["T1=0", "T2=1", "near 0", "near 1", "middle", "middle"]
while time.time()-t0 < sec:
    b, t = box(); B = D8(*b); out = lib.lib_left_out(B); xi = rng.choice([0, rng.uniform(0, .15)]); l = 1. if b[7] > 1/3 else rng.choice([1., rng.uniform(.5, 1)]); u = rng.uniform(.1, pi/6-xi)
    P = D10(b[1]*10**rng.uniform(-1.5, .3), l, u, u, *rng.choice([0, E0, .1], 1).repeat(2), *rng.choice([0, E0, .5], 1).repeat(2), xi, xi)
    if rng.random() < .75 and not out: lib.lib_search(B, P, 150)
    L = lib.lib_LB(B, P); p = np.array(P[:]); key = (names[t], "left out" if out else "accepted" if L > 0 else "not accepted"); cnt[key] = cnt.get(key, 0)+1
    if L < -1e8 or p[0] <= 0: continue
    R = [H(b, p, k) for k in (0, 1)]
    if None in R: continue
    h = min(R[0][0], R[0][1], R[1][0], R[1][1]); d = h-L
    for ref in (4, 16):                                                                                                       # a negative difference: refine the integration
        if d < 0 or (L > 0 and h <= 0): fine += 1; R = [H(b, p, k, ref) for k in (0, 1)]; h = min(R[0][0], R[0][1], R[1][0], R[1][1]); d = h-L
    tol = 1e-7*max(R[0][2], R[1][2]); worst = min(worst, d/max(R[0][2], R[1][2]))
    if d < -tol: bad += 1; print("LBI LARGER THAN H:", list(b), list(p), L, h)
    if L > 0: Hmin = min(Hmin, h/b[1]**2); ratio.append(L/h); bad += h <= 0
print("boxes:", {" / ".join(k): v for k, v in sorted(cnt.items())}); print("violations of LBI <= H: %d (refined integrations: %d) ; smallest (H-LBI)/(size of the terms) = %.1e ; accepted boxes: smallest H/m2^2 = %.5f, LBI/H between %.3f and %.3f, median %.3f"%(bad, fine, worst, Hmin, min(ratio), max(ratio), np.median(ratio)))
