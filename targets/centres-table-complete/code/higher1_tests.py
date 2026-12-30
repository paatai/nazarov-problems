# Curated by Paata Ivanisvili
#
# Tests of the statements in HIGHER_1.md with random bodies.  NOT a part of the proof (floating point numbers, random samples).
# Run:  python3 higher1_tests.py [seed] [seconds per test]        needs numpy and scipy
# Every printed "smallest difference" must be >= 0 up to the grid error that is named in the line.
import numpy as np, sys, time
from math import pi, sqrt, exp, acos, atan2, gamma
from scipy.spatial import ConvexHull
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1; TL = float(sys.argv[2]) if len(sys.argv) > 2 else 20.; rng = np.random.default_rng(seed)
e = lambda b: b*(.5/np.sqrt(1+b*b)-pi/12-np.arctan(b)/6)
e1 = lambda b: .5/(1+b*b)**1.5-pi/12-(np.arctan(b)+b/(1+b*b))/6
e2 = lambda b: -(1.5*b/np.sqrt(1+b*b)+1/3)/(1+b*b)**2
BC = -.2279; bg = np.concatenate([np.linspace(BC, 3, 3000), np.geomspace(3.001, 1e5, 1500)]); qg = -e1(bg)
def EE(q, s):                                              # sup{e(b)+q*b : b >= -s}; e+q*b is convex to the left of BC and concave to the right
    q, s = np.broadcast_arrays(np.asarray(q, float), np.asarray(s, float)); b = np.interp(q, qg, bg)
    for _ in range(3): b = np.clip(b-(e1(b)+q)/e2(b), BC, 1e6)
    Ep = np.where(q >= pi/6-1e-12, 2/3, e(b)+q*b); end = e(-s)-q*s
    return np.where(q > pi/6+1e-12, np.inf, np.where(s >= -BC, np.maximum(Ep, end), np.where(b >= -s, Ep, end)))
def solid(a, b, c): return 2*atan2(abs(np.dot(a, np.cross(b, c))), 1+a @ b+b @ c+c @ a)
def body(P):                                               # normalised polytope with facets, normals, S, c, s_u (normal cones) and mean width (dihedral angles)
    P = P.copy(); P[:, 2] -= P[:, 2].min(); P /= P[:, 2].max(); H = ConvexHull(P); n = H.equations[:, :3]; d = -H.equations[:, 3]
    A = P[H.simplices]; ar = .5*np.linalg.norm(np.cross(A[:, 1]-A[:, 0], A[:, 2]-A[:, 0]), axis=1); S = ar.sum(); c = (ar*A[:, :, 2].mean(1)).sum()/S; W = 0; adj = {}
    for f, s in enumerate(H.simplices):
        for k, nb in enumerate(H.neighbors[f]):
            i, j = [s[x] for x in range(3) if x != k]
            if nb > f: W += np.linalg.norm(P[i]-P[j])*acos(max(-1, min(1, n[f] @ n[nb])))
            for v in (i, j): adj.setdefault(v, {}).setdefault(f, []).append(nb)
    su = tot = 0
    for v, dd in adj.items():
        f0 = next(iter(dd)); cyc = [f0]; prev = -1; cur = f0
        while True:
            g = [g for g in dd[cur] if g != prev][0]
            if g == f0: break
            cyc.append(g); prev, cur = cur, g
            if len(cyc) > len(dd): return None
        m = n[cyc].sum(0); m /= np.linalg.norm(m); o = sum(solid(m, n[cyc[i]], n[cyc[(i+1) % len(cyc)]]) for i in range(len(cyc))); su += o*P[v, 2]; tot += o
    return None if abs(tot-4*pi) > 1e-6 else (P, A, n, d, ar, S, c, su/(4*pi), W/(4*pi), H.volume)
def randbody():
    r = exp(rng.uniform(-6, .8)); k = rng.integers(3, 8); t = rng.random(); th = np.sort(rng.random(k))*2*pi; base = np.stack([r*np.cos(th)*rng.uniform(.05, 1), r*np.sin(th), 0*th], 1); sh = rng.choice([0, .1, 1, 3])*rng.normal(size=2)
    if t < .35: return np.vstack([base, [*sh, 1.]])
    if t < .55: return np.vstack([base+np.array([0, 0, rng.uniform(0, .3)]), [*sh, 1.], [*(rng.normal(size=2)*r), 0.]])
    if t < .7: return np.vstack([base, base*np.array([rng.random(), rng.random(), 0])+np.array([*sh, 1.])])
    P = rng.normal(size=(rng.integers(5, 11), 3))*np.array([r, r, 1]); P[:, :2] += np.outer(P[:, 2], sh); return P
def steiner(Q): w = 2*pi*(np.arange(720)+.5)/720; O = np.stack([np.cos(w), np.sin(w)]); return 2*((Q @ O).max(0)[None]*O).mean(1) if len(Q) > 1 else Q[0]
def lens(A, y):                                            # length of (triangle) cap {x_u=y}
    B = np.take_along_axis(A, np.argsort(A[:, :, 2], 1)[:, :, None], 1); y0, y1, y2 = B[:, 0, 2], B[:, 1, 2], B[:, 2, 2]; M = B[:, 0]+((y1-y0)/np.maximum(y2-y0, 1e-300))[:, None]*(B[:, 2]-B[:, 0]); L = np.linalg.norm(B[:, 1]-M, axis=1)
    Y = y[None, :]; up = np.where((Y >= y0[:, None]) & (Y <= y1[:, None]) & ((y1-y0)[:, None] > 1e-14), (Y-y0[:, None])/np.maximum((y1-y0)[:, None], 1e-300), 0); dn = np.where((Y > y1[:, None]) & (Y <= y2[:, None]) & ((y2-y1)[:, None] > 1e-14), (y2[:, None]-Y)/np.maximum((y2-y1)[:, None], 1e-300), 0)
    return L[:, None]*np.maximum(up, dn)
def plus(A, ar, z):                                        # integral of (z-x_u)^+ over the triangles
    s = np.sort(A[:, :, 2], 1); y0, y1, y2 = s.T; mean = s.mean(1); G = np.maximum(y2-y0, 1e-300); r = np.zeros(len(ar))
    with np.errstate(all='ignore'):
        r = np.where((z > y0) & (z <= y1), ar*(z-y0)**3/(3*(y1-y0)*G), r); r = np.where((z > y1) & (z < y2), ar*(z-mean)+ar*(y2-z)**3/(3*(y2-y1)*G), r)
    return np.where(z >= y2, ar*(z-mean), r)
GX, GW = np.polynomial.legendre.leggauss(8); NO = 48; om = 2*pi*(np.arange(NO)+.5)/NO; O = np.stack([np.cos(om), np.sin(om)])
def bfun(P, yn):                                           # b_omega(y) at the nodes yn (sup over segments between vertices)
    I, J = np.array([(i, j) for i in range(len(P)) for j in range(len(P)) if P[i, 2] < P[j, 2]-1e-12]).T; s = (yn[:, None]-P[I, 2][None])/(P[J, 2]-P[I, 2])[None]
    X = (P[I, :2][None]+s[:, :, None]*(P[J, :2]-P[I, :2])[None]) @ O; X[~((s >= -1e-12) & (s <= 1+1e-12))] = -1e18; return X.max(1)
def tests12():                                             # (2.1); (2.4), (2.5), (2.6), S(c-z) >= 2 pi A_lambda for arbitrary z; the theorem itself
    m1 = 0; mn = [9.]*5; t0 = time.time(); n = 0
    while time.time()-t0 < TL:
        try: B = body(randbody())
        except Exception: continue
        if B is None: continue
        P, A, nu, d, ar, S, c, su, W, vol = B; n += 1; yn = np.linspace(0, 1, 801); b = bfun(P, yn); zf = 1/3+e(np.diff(b, axis=0)*800).mean()-pi/6*b[0].mean(); m1 = max(m1, abs(zf-(su-W/3))); mn[4] = min(mn[4], (c-su+W/3)/W)
        hor = np.hypot(nu[:, 0], nu[:, 1]); lat = hor > 1e-7; Al = A[lat]; tau = -nu[lat, 2]/hor[lat]; w = nu[lat, :2]/hor[lat][:, None]; q0 = steiner(P[P[:, 2] < 1e-12, :2]); av = steiner(P[P[:, 2] > 1-1e-12, :2])-q0; a = np.hypot(*av)
        for _ in range(4):
            z = rng.uniform(.02, 1/3) if rng.random() < .7 else rng.uniform(.02, .95); lam = 1. if z > 1/3 else float(rng.choice([1, rng.uniform(.05, 1)])); e0 = 1-sqrt(1-lam*lam); rt = sqrt(1-lam*lam)
            eps = np.where(hor < lam, 1-lam*hor-rt*abs(nu[:, 2]), 0.); J = (eps*plus(A, ar, z)).sum(); r24 = lam*(hor*ar*(A[:, :, 2].mean(1)-z)).sum()-(1-e0)*vol-J
            bk = np.unique(np.concatenate([P[:, 2], [z]])); bk = bk[np.concatenate([[True], np.diff(bk) > 1e-13])]; y = (((bk[1:]+bk[:-1])/2)[:, None]+np.diff(bk)[:, None]/2*GX[None]).ravel(); gw = (np.diff(bk)[:, None]/2*GW[None]).ravel()
            ln = lens(Al, y); p = ln.sum(0); r = (d[lat]/hor[lat])[:, None]+tau[:, None]*y[None]-(w @ q0)[:, None]-(w @ av)[:, None]*y[None]; v = .5*(ln*r).sum(0); vp = (ln*tau[:, None]).sum(0); g5 = ((vp+4*v/(1-y)-(ln*abs(tau-w @ av)[:, None]).sum(0))/p).min()
            te = max(0, sqrt(1+a*a)-lam-rt*a) if a > rt/lam else 0.; br = np.where(y < z, 1+4*(z-y)/(1-y), 0); zp = np.maximum(z-y, 0); ph = p/2/pi; u = 2*pi*ph.max()**2
            Aq = lam*((y-z)*ph*gw).sum()-.5*((1-e0+e0*br)*ph**2*gw).sum()-te*(zp*ph*gw).sum()
            for i, x in enumerate([(S*(c-z)-r24)/u, g5, (e0*(br*v*gw).sum()+te*(zp*p*gw).sum()-J)/u, (S*(c-z)-2*pi*Aq)/u]): mn[i] = min(mn[i], x)
    print("Test 1, formula (2.1), %d polytopes: largest difference %.1e (grid error)" % (n, m1))
    print("Test 2, smallest differences: (2.4) %.1e, (2.5) %.1e, (2.6) %.1e, S(c-z)-2 pi A %.1e; smallest (c-z)/mean width for the true z: %.4f" % tuple(mn))
def majorant_slope(x, F):                                  # derivative of the least concave majorant on the cells
    P = [0]
    for i in range(1, len(x)):
        while len(P) >= 2 and (F[P[-1]]-F[P[-2]])*(x[i]-x[P[-2]]) <= (F[i]-F[P[-2]])*(x[P[-1]]-x[P[-2]]): P.pop()
        P.append(i)
    P = np.array(P); return np.repeat(np.diff(F[P])/np.diff(x[P]), np.diff(P))
def test3(My=400):                                         # Proposition 4: random boxes around the four numbers, random parameters
    t0 = time.time(); w0 = 9.; n = [0, 0]; yn = np.linspace(0, 1, My+1); y = (yn[1:]+yn[:-1])/2; dy = 1/My; co = O[0]
    while time.time()-t0 < TL:
        P = randbody(); P[:, 2] -= P[:, 2].min(); P /= P[:, 2].max(); b = bfun(P, yn); av = 2*((b[-1]-b[0])[None]*O).mean(1); a = np.hypot(*av); ph = b.mean(1); m = ph.max(); iT = int(ph.argmax()); T = yn[iT]; bp = np.diff(b, axis=0)/dy; z = 1/3+e(bp).mean()-pi/6*ph[0]
        if a > 4.9 or m > 3 or not .01 < z < .95: continue
        pm = (ph[1:]+ph[:-1])/2; p2 = (ph[1:]**2+ph[1:]*ph[:-1]+ph[:-1]**2)/3
        for _ in range(4):
            m1, m2 = m*rng.uniform(.93, 1), m*rng.uniform(1, 1.06); a1, a2 = a*rng.uniform(.9, 1), a*rng.uniform(1, 1.1)+rng.choice([0, .02]); z1, z2 = max(.005, z-rng.uniform(0, .02)), min(.98, z+rng.uniform(0, .02)); last = bool(T > .97 or rng.random() < .2)
            if last: T1, T2 = yn[int(rng.uniform(.8, 1)*min(iT, My-8))], 1.
            else: T1, T2 = max(0, T-rng.uniform(0, .05)), yn[min(My-4, int(np.ceil((T+rng.uniform(0, .05))*My)))]
            if T2 <= T1 or (last and T1 < .02) or not T1 <= T <= T2: continue
            Th = T1 if last else T2; iH = int(round(Th*My)); V = 1-Th; De = 0 if last else (T2-T1)/(1-T1); mu1 = m1*T1 if last else m1*(1-De); Dd = 1/T1 if last else 1.
            if iH == 0: continue
            lam = 1. if z2 > 1/3 else float(rng.choice([1, rng.uniform(.2, 1)])); e0 = 1-sqrt(1-lam*lam); rt = sqrt(1-lam*lam); te = lambda t: max(0., sqrt(1+t*t)-lam-rt*t) if t > rt/lam else 0.; rho = lambda s: 1-e0+e0*np.where(y < s, 1+4*(s-y)/(1-y), 0)
            A = lam*((y-z)*pm).sum()*dy-.5*(rho(z)*p2).sum()*dy-te(a)*(np.maximum(z-y, 0)*pm).sum()*dy; rh = rho(z2); zp = np.maximum(z2-y, 0); eh = te(a2); sg = m2*exp(rng.uniform(-1.5, .7)); h = (1-y[iH:])/V; H = np.inf
            r2 = .5*(rh[iH:]*h*h).sum()*dy; r1 = (rh[iH:]*(1+h)*h).sum()*dy; r0 = (zp[iH:]*h).sum()*dy; ac = np.where(co < 0, a2, a1)*co
            for ze in (z1, z2):
                k0 = rng.uniform(0, .35); xi = float(rng.choice([0, rng.uniform(0, .1)])); th = min(rng.uniform(0, .55), pi/6-xi); Lam = np.concatenate([[0], np.cumsum((lam*(y[:iH]-ze)-.5*m2*rh[:iH]-eh*zp[:iH])*dy)]); F = np.concatenate([[0], np.cumsum((Lam[1:]+Lam[:-1])/2*dy)])
                sl = majorant_slope(yn[:iH+1], F)/sg; th = min(th, pi/6-xi-sl.max()-1e-9); q = np.maximum(th+sl, -rng.uniform(0, .5)); I1 = EE(q[:, None]+xi*co, np.maximum(0, pi*m2/(1-y[:iH])[:, None]-ac)).mean()*Th; I2 = EE(-k0+xi*co, np.maximum(0, pi*m2/V-ac)).mean()
                g = sg*q-sg*th-np.minimum(Lam[1:], Lam[:-1]); loss = 0 if last else m2*De*max(0, g[yn[1:iH+1] > T1-1e-12].max()); L0 = lam*V/2*((1+2*Th)/3-ze); al = -L0+.5*m2*r1+eh*r0+sg*(k0+xi)
                for mu in (mu1, m2): H = min(H, mu*(sg*th+Lam[-1])-sg*I1-loss+mu*(L0-eh*r0)-mu*mu*r2+sg*k0*mu-sg*V*I2-Dd*3*m2*max(al, 0)**2/(2*lam*V*V)+.5*sg*xi*a1+sg*(ze-1/3))
            w0 = min(w0, (A-H)/m**2); n[last] += 1
    print("Test 3, Proposition 4, %d boxes in case A, %d in case B: smallest (A_lambda-min H)/m^2 = %.1e" % (n[0], n[1], w0))
def test4():                                               # Section 2.9: families b0_omega on the whole circle (48 directions, b0 concave in y, 0 <= b0 <= pi*phi, b0_omega=b0_{-omega}); small m, a^2 < 203m, T < 1/2; z from (2.18)
    t0 = time.time(); w0 = 9.; n = 0; co = O[0]; HN = NO//2
    while time.time()-t0 < TL:
        N = rng.choice([1, 2, 3, 4]); fs = []
        for _ in range(N):
            k = rng.integers(0, 4); x = np.concatenate([[0], np.sort(rng.random(k))**rng.choice([1, 3]), [1]]); s = np.sort(rng.normal(size=k+1)*np.exp(rng.normal(size=k+1)))[::-1]; f = np.concatenate([[0], np.cumsum(s*np.diff(x))]); fs.append((x, f-min(f[0], f[-1])+rng.choice([0, 1])*rng.random()))
        kn = np.unique(np.concatenate([x for x, _ in fs]+[[1/3]])); own = rng.integers(0, N, HN) if rng.random() < .5 else np.searchsorted(np.sort(rng.random(N-1)), np.arange(HN)/HN); own = np.concatenate([own, own]); b = np.array([np.interp(kn, *f) for f in fs])[own]; ph = b.mean(0); m = 10**rng.uniform(-6, -5); s = m/ph.max(); b = b*s; ph = ph*s
        if np.diff(kn).min() < 1e-9 or kn[int(ph.argmax())] >= .5 or (b > pi*ph*(1+1e-12)).any(): continue
        a = sqrt(203*m)*rng.choice([0, rng.random(), 1]); t = a*co; sl = np.diff(b, axis=1)/np.diff(kn); dk = np.diff(kn); z = 1/3+(e(t[:, None]+sl)*dk).sum(1).mean()-pi/6*ph[0]; psi = sqrt(1+a*a)-1
        bk = np.unique(np.concatenate([kn, [z]])); y = (((bk[1:]+bk[:-1])/2)[:, None]+np.diff(bk)[:, None]/2*GX[None]).ravel(); gw = (np.diff(bk)[:, None]/2*GW[None]).ravel(); f = np.interp(y, kn, ph); zp = np.maximum(z-y, 0)
        A = ((y-z)*f*gw).sum()-.5*(np.where(y < z, 1+4*(z-y)/(1-y), 0)*f*f*gw).sum()-psi*(zp*f*gw).sum(); w0 = min(w0, A/m**2-(.0514-240*m)); n += 1
    print("Test 4, Section 2.9, %d families with 1e-6 < m < 1e-5: smallest A_1/m^2-(0.0514-240m) = %.4f" % (n, w0))
    print("        thin cone with a rounded bottom: A_1/m^2 = %.4f for m=1e-3, %.4f for m=1e-5 (T/m = %.4f); limit pi/12-(3/4)I_2+E_0/2-35/162 = %.4f" % (rounded(1e-3)[0], *rounded(1e-5), pi/12-.75*(1/18+31*pi/1152)+.25-pi/24-35/162))
def rounded(m):                                            # thin cone with a rounded bottom: phi(0)=0, phi'=min(beta(q_0(y)),C) on [0,T], e'(beta(q))=-q, linear on [T,1], phi(1)=0; a=0
    k = lambda b: .5/(1+b*b)**1.5+(np.arctan(1/np.maximum(b, 1e-9))-b/(1+b*b))/6; yb = lambda b: 1/3-np.sqrt(1/9-m*k(b)); grid = lambda C: np.concatenate([[0], np.geomspace(1e-6, C, 40001)]); lo, hi = .1, 1e6
    for _ in range(80):                                    # C is determined by phi(T)=m
        C = sqrt(lo*hi); b = grid(C); y = yb(b); lo, hi = (lo, C) if C*y[-1]-((b[1:]+b[:-1])/2*np.diff(y)).sum() > m else (C, hi)
    b = grid(C)[::-1]; y = np.concatenate([[0], yb(b)]); sl = np.concatenate([[C], (b[1:]+b[:-1])/2]); T = y[-1]; y = np.concatenate([y, np.linspace(T, 1, 100001)[1:]]); sl = np.concatenate([sl, -m/(1-T)*np.ones(100000)]); dy = np.diff(y); f = np.concatenate([[0], np.cumsum(sl*dy)])
    z = 1/3+(e(sl)*dy).sum(); t = (y[1:]+y[:-1])/2; g = (f[1:]+f[:-1])/2; return (((y[1:]-z)*f[1:]+(y[:-1]-z)*f[:-1]+4*(t-z)*g)/6*dy).sum()/m**2-.5*(np.where(t < z, 1+4*(z-t)/(1-t), 0)*(f[1:]**2+f[1:]*f[:-1]+f[:-1]**2)/3*dy).sum()/m**2, T/m
def test5():                                               # Part B: bodies of revolution in dimension d, profile r(y) concave
    t0 = time.time(); mn = [9.]*5; n = 0
    while time.time()-t0 < TL:
        d = int(rng.integers(6, 13)); N = d-1; gN = sqrt(2)*gamma((N+1)/2)/gamma(N/2); ka = sqrt(2*pi)*(.5-1/d); c1 = (ka/2+1/sqrt(2*pi))*gN; lam = (d-2)/(2*d)/(gamma(d/2)/(sqrt(pi)*gamma((d+1)/2)))
        k = rng.integers(0, 4); x = np.concatenate([[0], np.sort(rng.random(k)), [1]]); s = np.sort(rng.normal(size=k+1)*np.exp(rng.normal(size=k+1)))[::-1]; r = np.concatenate([[0], np.cumsum(s*np.diff(x))]); r = r-min(r[0], r[-1])+rng.choice([0, 1])*rng.random(); r = r/r.max()*exp(rng.uniform(-6, .5))
        al = (np.arange(4000)+.5)*pi/4000; we = np.sin(al)**(d-2); we /= we.sum(); h = (x[None]*np.cos(al)[:, None]+r[None]*np.sin(al)[:, None]).max(1); L = 1/d-(d*(h*np.cos(al)*we).sum()-2*lam*(h*we).sum())
        yn = np.unique(np.concatenate([x, np.linspace(0, 1, 401)])); rn = np.interp(yn, x, r); y = (((yn[1:]+yn[:-1])/2)[:, None]+np.diff(yn)[:, None]/2*GX[None]); gw = np.diff(yn)[:, None]/2*GW[None]; ry = np.interp(y, x, r); sl = (np.diff(rn)/np.diff(yn))[:, None]
        lat = (N*ry**(N-1)*np.sqrt(1+sl*sl)*gw).sum(1); S = lat.sum()+r[0]**N+r[-1]**N; c = ((N*ry**(N-1)*np.sqrt(1+sl*sl)*gw*y).sum()+r[-1]**N)/S; vol = (ry**N*gw).sum(); i = int(rng.integers(1, len(yn)-1)); hh = yn[i]; Sh = lat[i:].sum()+r[-1]**N+rn[i]**N; f = (Sh/S)**(1/N)
        Dh = (hh*sum(f**j for j in range(N))-(1-f**N))/d; r14 = ((N*ry**(N-1)+2*N*ry**N/(1-y))*gw)[:i].sum()
        for j, v in enumerate([c-(1/d-L), (L-(c1*rn-N/d*yn)).min(), c-(1/d-vol/S+Dh), (r14-(S-Sh))/S, L]): mn[j] = min(mn[j], v)
        n += 1
    print("Test 5, Part B, %d bodies of revolution, 6 <= d <= 12, smallest differences: theorem %.1e, (1.2) %.1e, (1.3) %.1e, (1.4) %.1e, L %.1e" % ((n,)+tuple(mn)))
tests12(); test3(); test4(); test5()
