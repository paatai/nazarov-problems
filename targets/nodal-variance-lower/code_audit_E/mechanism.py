# Curated by Paata Ivanisvili
# Audit E, end-to-end test of Section 8 on the sphere (own code for spherical harmonics, critical points, loops, counts).
# usage: mechanism.py n c1 seed samples [grid step [factor for tau [all]]].  samples=0: no grid counts, only the conditional means of the gain and of the
# number of the other events (at all near-critical points outside I and -I), from Gaussian sampling of the values.
# f1 is sampled once. I = saddles p in the upper half sphere with delta/2<=alpha|f1(p)|<=delta at which a level arc through p
# returns to p inside the disc of radius 12 and has no second near-critical point (|f1|<=4 delta) on it (this replaces the fixed pattern of Lemma 4.1, which is far too rare for small n;
# the sign rule and the second law are used exactly as in the text). Then f2 is sampled many times and
#   D = N(U_1)-N(U_0)  is measured on a triangulated grid of the sphere and compared with  2 sum_p J_p.
# runs in this folder (nice -n 10, one core):
#   mechanism.out:         30 1.5 3 250 .09 4 ;  30 1.5 5 250 .09 4 ;  30 1.5 3 250 .09 1
#   mechanism_relaxed.out: RELAXED=1 ... 24 2 1 300      (without the condition on a second near-critical point; interrupted after the first f1)
#   scaling.out:           n 1 s 0 .2 1 all (n=24,48; s=1..6) ;  96 c s 0 .2 1 all (c=.25,.5,1,2; s=1,2,3)
import os, sys, time
import numpy as np
from scipy.ndimage import label
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from scipy.special import eval_legendre
from math import erf, sqrt, pi
n, c1, seed, NS = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(seed); nu = sqrt(n * (n + 1)); delta = c1 / n; alpha = sqrt(1 - delta**2); tau = (delta * n * n)**-.5 * (float(sys.argv[6]) if len(sys.argv) > 6 else 1)
mm = np.arange(n + 2); s = np.sqrt((n + mm) * (n - mm + 1.0))

def leg(th):
    """p[m]=sqrt((n-m)!/(n+m)!)P_n^m(cos th) for m=0..n (downward recursion, normalised by p_0^2+2 sum p_m^2=1) and dp/dth"""
    p = np.zeros((n + 2, len(th))); p[n] = 1e-100; cot = np.cos(th) / np.sin(th)
    for m in range(n, 0, -1):
        p[m - 1] = (2 * m * cot * p[m] - s[m + 1] * p[m + 1]) / s[m]
        big = np.abs(p[m - 1]) > 1e100
        if big.any(): p[:, big] *= 1e-150
    p /= np.sqrt(p[0]**2 + 2 * (p[1:]**2).sum(0)); d = np.zeros((n + 1, len(th)))
    d[1:] = .5 * (s[1:n + 1, None] * p[:n] - s[2:n + 2, None] * p[2:n + 2]); d[0] = -s[1] * p[1]
    return p[:n + 1], d
def basis(x):
    """rows: values, e_theta- and e_phi-derivatives (unit 1/nu) of the 2n+1 basis functions at unit vectors x"""
    th = np.arccos(np.clip(x[:, 2], -1, 1)); ph = np.arctan2(x[:, 1], x[:, 0]); p, d = leg(th); m = np.arange(1, n + 1)
    C, S = np.cos(np.outer(ph, m)), np.sin(np.outer(ph, m)); r2 = sqrt(2); sn = np.sin(th)[:, None]
    B = np.c_[p[0], r2 * p[1:].T * C, r2 * p[1:].T * S]; Bt = np.c_[d[0], r2 * d[1:].T * C, r2 * d[1:].T * S] / nu
    Bp = np.c_[0 * th, -r2 * m * p[1:].T * S, r2 * m * p[1:].T * C] / sn / nu
    ct = np.cos(th)[:, None] / sn
    Bpp = np.c_[0 * th, -r2 * m**2 * p[1:].T * C, -r2 * m**2 * p[1:].T * S] / sn**2 / nu**2 + ct * Bt / nu
    Btp = np.c_[0 * th, -r2 * m * d[1:].T * S, r2 * m * d[1:].T * C] / sn / nu**2 - ct * Bp / nu
    et = np.c_[np.cos(th) * np.cos(ph), np.cos(th) * np.sin(ph), -np.sin(th)]; ep = np.c_[-np.sin(ph), np.cos(ph), 0 * ph]
    return B, Bt, Bp, Bpp, Btp, et, ep
def move(x, v):                       # exponential map, v tangent vector in units 1/nu
    r = np.linalg.norm(v, axis=1)[:, None] / nu
    y = np.cos(r) * x + np.where(r > 0, np.sin(r) / np.maximum(r, 1e-30), 1) * v / nu; return y / np.linalg.norm(y, axis=1)[:, None]

# --- self test of the basis: addition theorem and eigenvalue equation
x = rng.normal(size=(6, 3)); x /= np.linalg.norm(x, axis=1)[:, None]; B, Bt, Bp, Bpp, Btp, et, ep = basis(x)
assert np.abs(B @ B.T - eval_legendre(n, np.clip(x @ x.T, -1, 1))).max() < 1e-9
assert np.abs(Bt @ Bt.T - .5 * np.eye(6) * 1).diagonal().max() < 1e-9 and np.abs((Bp**2).sum(1) - .5).max() < 1e-9
q = rng.normal(size=2 * n + 1); e = 1e-4
for i in range(6):
    v = np.array([et[i], ep[i]]); fx = lambda a, b: (basis(move(x[i:i + 1], (a * v[0] + b * v[1])[None]))[0] @ q)[0]
    assert abs((fx(e, 0) - fx(-e, 0)) / (2 * e) - (Bt[i] @ q)) < 1e-5 and abs((fx(0, e) - fx(0, -e)) / (2 * e) - (Bp[i] @ q)) < 1e-5
    assert abs((fx(0, e) - 2 * fx(0, 0) + fx(0, -e)) / e**2 - Bpp[i] @ q) < 1e-4
    assert abs((fx(e, e) - fx(e, -e) - fx(-e, e) + fx(-e, -e)) / (4 * e * e) - Btp[i] @ q) < 1e-4

# --- grid synthesis and count
Nt = int(np.ceil(pi * nu / (float(sys.argv[5]) if len(sys.argv) > 5 else .09))); Np = 2 * Nt; tg = (np.arange(Nt) + .5) * pi / Nt; pg, dg = leg(tg)
def synth(a, q=None):
    q = pg if q is None else q; c = np.zeros((Nt, Np // 2 + 1), complex); c[:, 0] = q[0] * a[0]
    c[:, 1:n + 1] = (q[1:] * (a[1:n + 1] - 1j * a[n + 1:])[:, None]).T / sqrt(2); return np.fft.irfft(c * Np, Np, axis=1)
S6 = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]])
def count(f):
    f = np.c_[f, f[:, 0]]; tot = 0
    for sg in (1, -1):
        L, k = label(sg * f > 0, structure=S6); a, b = L[:, 0], L[:, -1]; m = a > 0
        tot += connected_components(coo_matrix((np.ones(m.sum()), (a[m] - 1, b[m] - 1)), shape=(k, k)), directed=False)[0]
    return tot - 1

# --- f1, its near-critical points in the upper half sphere
a1 = rng.normal(size=2 * n + 1); vmax = 6 * delta
f = synth(a1); ft = synth(a1, dg) / nu; ma = np.r_[0, np.arange(1, n + 1)]
b1 = np.r_[0.0, ma[1:] * a1[n + 1:], -ma[1:] * a1[1:n + 1]]; fp = synth(b1) / np.sin(tg)[:, None] / nu
c = (np.hypot(ft, fp) < .15) & (np.abs(f) < vmax + .05) & (tg[:, None] < pi / 2 + .5 / nu); i, j = np.nonzero(c)
sub = slice(None, None, 1 if len(i) < 6000 else 2); th, ph = tg[i][sub], 2 * pi * j[sub] / Np
x = np.c_[np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)]
for _ in range(12):
    B, Bt, Bp, Bpp, Btp, et, ep = basis(x); g1, g2 = Bt @ a1, Bp @ a1; H22, H12 = Bpp @ a1, Btp @ a1; H11 = -B @ a1 - H22
    det = H11 * H22 - H12**2; det = np.where(np.abs(det) < 1e-9, 1e-9, det); u, v = -(H22 * g1 - H12 * g2) / det, -(-H12 * g1 + H11 * g2) / det
    r = np.hypot(u, v); k = np.minimum(1, .3 / np.maximum(r, 1e-30)); x = move(x, (u * k)[:, None] * et + (v * k)[:, None] * ep)
B, Bt, Bp, Bpp, Btp, et, ep = basis(x); ok = (np.hypot(Bt @ a1, Bp @ a1) < 1e-9) & (np.abs(B @ a1) < vmax) & (x[:, 2] > 0); x = x[ok]
keep = []; T = cKDTree(x)
for a in range(len(x)):
    if min(T.query_ball_point(x[a], 1e-3 / nu)) == a: keep.append(a)
x = x[keep]; B, Bt, Bp, Bpp, Btp, et, ep = basis(x); val = B @ a1; H22, H12 = Bpp @ a1, Btp @ a1; H11 = -val - H22; det = H11 * H22 - H12**2

# --- loops at the saddles with delta/2<=alpha|f1|<=delta
cand = np.flatnonzero((det < 0) & (alpha * np.abs(val) >= delta / 2) & (alpha * np.abs(val) <= delta)); r0, st = .12, .05
ALL = len(sys.argv) > 7      # scaling test only: all saddles of the window, random signs instead of loops
if ALL: I, vs, excl = cand, rng.choice([-1., 1.], len(cand)), 0; k = len(I)
else:
    dirs, own = [], []
    for a in cand:
        lam, V = np.linalg.eigh([[H11[a], H12[a]], [H12[a], H22[a]]]); sl = sqrt(-lam[0] / lam[1])
        for s1, s2 in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
            w = V[:, 0] * s1 + sl * V[:, 1] * s2; w /= np.hypot(*w); dirs.append(w[0] * et[a] + w[1] * ep[a]); own.append(a)
    dirs, own = np.array(dirs), np.array(own); p = x[own]; lev = val[own]
    def fg(y): B, Bt, Bp, _, _, et, ep = basis(y); return B @ a1 - lev, (Bt @ a1)[:, None] * et + (Bp @ a1)[:, None] * ep
    y = move(p, r0 * dirs); F_, g = fg(y); y = move(y, -(F_ / (g**2).sum(1))[:, None] * g); F_, g = fg(y); sg = np.sign((np.cross(y, g) * dirs).sum(1))
    alive = np.ones(len(y), bool); hit = -np.ones(len(y), int); path = [y.copy()]
    for k in range(1400):
        F_, g = fg(y); t = np.cross(y, g); t *= (sg / np.linalg.norm(t, axis=1))[:, None]; ym = move(y, st / 2 * t); _, g = fg(ym)
        t = np.cross(ym, g); t *= (sg / np.linalg.norm(t, axis=1))[:, None]; yn = move(y, st * t); F_, g = fg(yn); yn = move(yn, -(F_ / (g**2).sum(1))[:, None] * g)
        y = np.where(alive[:, None], yn, y); dist = nu * np.linalg.norm(y - p, axis=1); alive &= dist < 12; path.append(y.copy())
        if k > 6:
            for a in np.flatnonzero(alive & (dist < 1.2 * r0)):
                fam = np.flatnonzero(own == own[a]); hit[a] = fam[np.argmax(dirs[fam] @ (y[a] - p[a]))]; alive[a] = False
        if not alive.any(): break
    I, vs, path, excl = [], [], np.array(path), 0
    for q_, a in enumerate(cand):
        fam = np.arange(4 * q_, 4 * q_ + 4); h = [b for b in fam if hit[b] >= 0 and (b - hit[b]) % 4 != 2 and b != hit[b]]
        if h:
            # as in Lemma 4.1 no second near-critical point may sit on the loop: exclude p if some q!=p with alpha|f1(q)|<=4 delta is within 1.5 of it
            dd = nu * np.linalg.norm(x[:, None] - path[None, :, h[0]], axis=2).min(1); dd[a] = 9
            if not os.environ.get('RELAXED') and ((dd < 1.5) & (alpha * np.abs(val) <= 4 * delta)).any(): excl += 1; continue
            w = dirs[h[0]] + dirs[hit[h[0]]]; u, v = w @ et[a], w @ ep[a]; I.append(a); vs.append(np.sign(H11[a] * u * u + 2 * H12[a] * u * v + H22[a] * v * v))
    I, vs = np.array(I, int), np.array(vs); k = len(I)
    if k == 0: print(f'n={n} c1={c1} seed={seed}: no marked saddle, G=0'); sys.exit()

# --- the second law (6.1)
th_ = -alpha * val / delta; BI = B[I]; Gam = BI @ BI.T; ev, U = np.linalg.eigh(Gam); kp = (ev >= .5) & (ev <= 1.5); P = U[:, kp] @ U[:, kp].T
beta = -vs; d = np.sign(beta * th_[I]); PDP = P @ np.diag(d) @ P; A = (U[:, kp] / ev[kp]) @ U[:, kp].T @ PDP
v1 = np.diag((np.eye(k) + tau * PDP) @ Gam @ (np.eye(k) + tau * PDP)); Phi = lambda z: .5 * (1 + erf(z / sqrt(2)))
gain = 2 * sum(Phi(-b * t / sqrt(v)) - Phi(-b * t) for b, t, v in zip(beta, th_[I], v1)); lead = 2 * tau * (np.abs(th_[I]) * np.exp(-th_[I]**2 / 2) / sqrt(2 * pi)).sum()
oth = np.setdiff1d(np.arange(len(x)), I)
print(f'n={n} c1={c1} delta={delta:.4f} tau={tau:.3f} seed={seed}: near-critical points (|f1|<6 delta, half sphere) {len(x)}, saddles in the window {len(cand)}, loops with a second near-critical point {excl}, marked k={k} (signs {vs.astype(int).tolist()}), rank P={kp.sum()}')
print(f'   predicted gain 2 sum(pi_p(1)-pi_p(0)) = {gain:.3f}; leading term 2 tau sum|theta|phi(theta) = {lead:.3f}', flush=True)
# critical value of U_t near q up to O(delta^3): U_t(q) - (1/2) grad^T Hess^{-1} grad, grad U_t(q) = delta grad g_t(q)
def crv(a): g1, g2 = Bt @ a, Bp @ a; return alpha * val + delta * (B @ a), .5 * delta**2 * (H22 * g1**2 - 2 * H12 * g1 * g2 + H11 * g2**2) / det / alpha
if NS == 0:
    M = 4000; Z = rng.normal(size=(2 * n + 1, M)); W0 = B @ Z; W1 = W0 + tau * B @ (BI.T @ (A @ (BI @ Z))); T_ = th_[:, None]
    ev_ = (np.sign(W0 - T_) != np.sign(W1 - T_)).mean(1); num = 2 * ev_[oth].sum(); far = 2 * ev_[np.setdiff1d(np.arange(len(x)), cand)].sum()
    print(f'SCALING {n} {c1:g} {seed} k={k} gain={gain:.4f} other={num:.4f} gain/sqrt(n)={gain/sqrt(n):.4f} other/sqrt(n)={num/sqrt(n):.4f} chi2-exponent 5tau^2|G|^2={5*tau**2*np.trace(A.T@Gam@A@Gam):.2f}'); sys.exit()
F1 = synth(a1); D, J2, OT, RES = [], [], [], []; t0 = time.time()
for it in range(NS):
    a2 = rng.normal(size=2 * n + 1); g2 = BI.T @ (A @ (BI @ a2)); U0 = alpha * F1 + delta * synth(a2); U1 = U0 + delta * tau * synth(g2)
    D.append(count(U1) - count(U0)); (u0, r0_), (u1, r1_) = crv(a2), crv(a2 + tau * g2); u0 = u0 - r0_; u1 = u1 - r1_
    RES.append(min(np.abs(u0).min(), np.abs(u1).min()) > .002 and max(np.abs(r0_[np.abs(u0) < .05]).max(initial=0), np.abs(r1_[np.abs(u1) < .05]).max(initial=0)) < .02)
    J2.append(2 * ((beta * u1[I] > 0).sum() - (beta * u0[I] > 0).sum())); OT.append(2 * (np.sign(u0[oth]) != np.sign(u1[oth])).sum())
    if it == 20: print(f'   ({(time.time()-t0)/21:.2f} s per sample)', flush=True)
D, J2, OT, RES = map(np.array, (D, J2, OT, RES)); se = lambda z: z.std() / sqrt(max(len(z), 1)); ok = np.abs(D - J2) <= OT
print(f'   {NS} samples: mean 2 sum J_p = {J2.mean():.3f} +- {se(J2):.3f}; mean D = {D.mean():.3f} +- {se(D):.3f}; mean number of other events {OT.mean():.3f} +- {se(OT):.3f}')
q0 = RES & (OT == 0)
print(f'   samples in which the grid resolves all critical values (|c|>0.002): {RES.sum()}; |D-2 sum J|<=number of other events in {(ok & RES).sum()} of them; no other event in {q0.sum()} of them, D=2 sum J in {(q0 & (D == J2)).sum()}; of these with sum J != 0: {(q0 & (J2 != 0)).sum()}, D=2 sum J in {(q0 & (J2 != 0) & (D == J2)).sum()}')
np.savetxt(f'mech_{n}_{c1:g}_{seed}_tau{tau:.3f}.txt', np.c_[D, J2, OT, RES], fmt='%d', header='D  2sumJ  other_events  resolved')
