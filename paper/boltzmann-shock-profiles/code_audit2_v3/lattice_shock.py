# Curated by Paata Ivanisvili
# Paper audit of "Shock profiles of the Boltzmann equation at every Mach number": a finite system with exact collisions as in Section 3,
# on a coarse lattice in (xi,|v|^2) with different mesh sizes in the two variables, without the relaxation term. Evidence only.
# Tests: collision invariants, retraction of Section 4, an orbit between the two equilibria for a strong shock, constant fluxes,
# entropy balance, monotone entropy flux, size of m_2/P and m_4/(P a^2).   First: gcc -O3 -shared -fPIC -o coll.so coll.c
# Usage: lattice_shock.py Mach a d eps N2 L steps; the output file has the runs "1.5 2.1 0.6 1.5 19 26 3000", "2 2.2 0.6 1.5 14.7 24 3000", "3 2.2 0.6 1.5 12.9 24 3000".
import numpy as np, sys, ctypes, time
from numpy.ctypeslib import ndpointer as ND
Mach, a, d, eps, N2, Lx, steps = [float(t) for t in sys.argv[1:8]]
lib = ctypes.CDLL('./coll.so'); Di, Dd = ND(np.int32, flags='C'), ND(np.float64, flags='C')
lib.gl.argtypes = [ctypes.c_int]*3+[Di]*4+[Dd]*4; lib.bld.argtypes = [ctypes.c_int, Di, Di, Di, ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int), Di, ctypes.c_int]
rng = np.random.default_rng(4)
xs = d*(np.arange(-60, 60)+.5); P = np.array([(x, eps*m) for x in xs for m in range(int(N2/eps)+1) if x*x+.1*eps <= eps*m <= N2]); n = len(P)
ix = np.round(P[:, 0]/d-.5).astype(np.int32)+60; ie = np.round(P[:, 1]/eps).astype(np.int32); wx, we = 121, int(N2/eps)+2
idx = -np.ones(wx*we, np.int32); idx[ix*we+ie] = np.arange(n); cap = 6_000_000; O = np.zeros(4*cap, np.int32); c = ctypes.c_int()
lib.bld(n, ix, ie, idx, wx, we, ctypes.byref(c), O, cap); assert c.value <= cap; I, S, K, L = O[:4*c.value].reshape(-1, 4).T.copy()
def W(z1, z2, zp, nphi=24, nz=12):
    out = np.zeros(len(z1))
    for q in range(nz):
        s = np.r_[rng.uniform(-d/2, d/2), rng.uniform(-eps/2, eps/2), rng.uniform(-d/2, d/2), rng.uniform(-eps/2, eps/2)]
        A = z1+s[:2]; B = z2-s[:2]; C = zp+s[2:]; p1 = np.sqrt(np.maximum(A[:, 1]-A[:, 0]**2, 1e-9)); p2 = np.sqrt(np.maximum(B[:, 1]-B[:, 0]**2, 1e-9)); m = (A[:, 0]+B[:, 0])/2; S2 = (A[:, 1]+B[:, 1])/2
        for f in np.pi*(np.arange(nphi)+rng.random())/nphi:
            g = np.sqrt((A[:, 0]-B[:, 0])**2+p1**2+p2**2-2*p1*p2*np.cos(f))+1e-9; r = g/2; Vp = np.sqrt(p1**2+p2**2+2*p1*p2*np.cos(f))/2+1e-9
            s1 = (C[:, 0]-m)/r; t = 1-s1**2-(((C[:, 1]-S2)/(2*r)-m*s1)/Vp)**2; k = t > 0; out[k] += (g/(2*np.pi*np.sqrt(np.where(k, t, 1))*2*r*r*Vp))[k]
    return out/(nphi*nz)
G1, G2 = W(P[I], P[S], P[K]), W(P[K], P[L], P[I]); G = (G1+G2)/2; k = G > 0; I, S, K, L = [np.ascontiguousarray(q[k], np.int32) for q in (I, S, K, L)]; G = np.ascontiguousarray(G[k])
C = np.zeros((n, 20000)); m = np.arange(20000); pk = rng.choice(len(I), 20000)
for A, sg in ((I, 1), (S, 1), (K, -1), (L, -1)): np.add.at(C, (A[pk], m), sg)
print('Mach %.2f: %d points, %d collisions, correlation of W(w,w\') and W(w\',w) %.3f, collision invariants %d [3]' % (Mach, n, len(I), np.corrcoef(G1, G2)[0, 1], n-np.linalg.matrix_rank(C)), flush=True)
phi = np.c_[np.ones(n), P]; xi = P[:, 0]; pos = xi > 0
th = 1/(Mach**2*5/3); um = a/(1+th); Tm = th*um**2; up = 1.25*a-um; Tp = up*(a-up); J = np.array([1., a, um**2+5*Tm])
def maxw(u, T):
    al = np.array([np.log(np.pi*d*eps/u/(2*np.pi*T)**1.5)-u*u/2/T, u/T, -1/2/T])
    for _ in range(500):
        M = np.exp(phi@al); st = np.linalg.solve((phi*(xi*M)[:, None]).T@phi, (xi*M)@phi-J); al -= st*min(1, .3/abs(st).max())
        if abs(st).max() < 1e-13: break
    return M, abs((xi*M)@phi/J-1).max()
Mm, e1 = maxw(um, Tm); Mp, e2 = maxw(up, Tp); print('  end states: flux defects %.0e %.0e, densities %.3f %.3f (continuum %.3f %.3f), T+/T- = %.3f' % (e1, e2, Mm.sum(), Mp.sum(), 1/um, 1/up, Tp/Tm), flush=True)
if max(e1, e2) > 1e-9: sys.exit('  no discrete Maxwellian with these fluxes on this lattice')
# retraction of Section 4, Step 2: r(F) is the exit point of the segment from F towards y, where xi_i y_i > 0 for all i and y has the fluxes J
al = np.array([-np.log(n), 0., 0.])
for _ in range(3000):
    q = np.exp(phi@al); st = np.linalg.solve((phi*q[:, None]).T@phi, q@phi-J); al -= st*min(1, .3/abs(st).max())
    if abs(st).max() < 1e-13: break
y = q/xi; bad = 0; A = phi*xi[:, None]; Pj = np.eye(n)-A@np.linalg.solve(A.T@A, A.T); neg = ~pos
for _ in range(2000):
    t = rng.random(); F = t*Mm+(1-t)*Mp; z = Pj@(rng.normal(size=n)*F); k = z < 0; F = F+z*rng.random()*min(1, (F[k]/-z[k]).min()); F = np.maximum(F, 0)
    tt = (F[neg]/(F[neg]-y[neg])).min(); R = F+tt*(y-F); bad += (R.min() < -1e-12) or (R[neg].min() > 1e-12) or abs((R*xi)@phi/J-1).max() > 1e-9
print('  retraction r(F): defect of the fluxes of y %.0e, violations %d of 2000 [0]' % (abs(q@phi/J-1).max(), bad), flush=True)
nx = 81; ga = np.zeros((nx, n)); lo = np.zeros((nx, n)); x = np.linspace(-.5, .5, nx)[:, None]; F = np.ascontiguousarray(Mm+(Mp-Mm)*(.5+.5*np.tanh(14*x)))
lib.gl(nx, n, len(I), I, S, K, L, G, F, ga, lo); nu = (lo[-1]*Mp).sum()/Mp.sum(); mfp = a/nu; dx = Lx*mfp/(nx-1); cc = abs(xi)/dx; dt = nu/2.; t0 = time.time(); H = lambda F: (xi*(F*np.log(F)-F)).sum(-1)
for it in range(int(steps)):
    lib.gl(nx, n, len(I), I, S, K, L, G, F, ga, lo); N = np.empty_like(F); N[0] = Mm; N[-1] = Mp
    for j in range(1, nx-1): N[j, pos] = (cc[pos]*N[j-1, pos]+ga[j, pos]+dt*F[j, pos])/(cc[pos]+lo[j, pos]+dt)
    for j in range(nx-2, 0, -1): N[j, ~pos] = (cc[~pos]*N[j+1, ~pos]+ga[j, ~pos]+dt*F[j, ~pos])/(cc[~pos]+lo[j, ~pos]+dt)
    dl = abs(N-F).max()/F.max(); F = np.ascontiguousarray(N)
    if dl < 1e-9 or not np.isfinite(dl): break
fl = (F*xi)@phi; Dx = (G*(F[:, K]*F[:, L]-F[:, I]*F[:, S])*np.log(F[:, K]*F[:, L]/(F[:, I]*F[:, S]))).sum(1); tot = ((Dx[1:]+Dx[:-1])/2*dx).sum(); h = H(F); m2 = F@P[:, 1]; m4 = F@P[:, 1]**2; rho = F.sum(1)
print('  steps %d, change %.0e, %.0f s; flux defect inside %.1e; min F %.1e; total entropy production %.4f, H(M-)-H(M+) = %.4f; largest increase of the entropy flux %.1e' % (it+1, dl, time.time()-t0, abs(fl[2:-2]/J-1).max(), F.min(), tot, h[0]-h[-1], np.diff(h).max()))
print('  sup m2/P = %.3f (ends %.3f %.3f), sup m4/(P a^2) = %.3f, rho from %.3f to %.3f, largest m2/rho / a^2 = %.3f' % (m2.max()/a, m2[0]/a, m2[-1]/a, m4.max()/a**3, rho.min(), rho.max(), (m2/rho).max()/a**2), flush=True)
