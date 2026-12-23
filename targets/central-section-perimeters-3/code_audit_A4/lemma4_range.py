# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md, Lemma 4 with P inside the parameter range of 6.3: slope bound t0 = min(sqrt(rho0^2/mu^2-1), rho0/rho_e), |P| = beta(R) (left arc) or |P| in [R-.03, R] (right arc).
# Exceptional chain A0, V, V2 (V interior critical point on the line V2 P).  Quick comparison with simple chains on dR + {P}; survivors are compared by continuous optimization.
import numpy as np, sys
from lemma4_counterexample import best_boundary, chainval, bd
MU, MS = .56, np.sqrt(np.pi ** 2 / 4 - 1)
def beta(v):
    b = np.sqrt(np.maximum(np.pi ** 2 / 4 - v * v, 1.)); K = np.pi / 2 * (1 - 1 / b); lo = np.zeros_like(b); hi = np.full_like(b, np.pi / 2)
    for _ in range(50): m = (lo + hi) / 2; f = m - np.sin(m) < K; lo = np.where(f, m, lo); hi = np.where(f, hi, m)
    return b * np.cos(hi)
seed, T, mode = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(seed)
def Iv(z1, s1, z2, s2): return (s1 * z2 - s2 * z1) / (z2 - z1) * np.log(z2 / z1)
tot = surv = 0; worst = -9
for rep in range(T):
    n = 400000; r0 = rng.uniform(.79, MS, n); re = MU + (np.minimum(1.0 * r0, np.sqrt(np.pi ** 2 / 4 - r0 ** 2)) - MU) * rng.random(n); lam = rng.uniform(.4, 2.5, n); t0 = np.minimum(np.sqrt(r0 ** 2 / MU ** 2 - 1), r0 / re)
    R = r0 + (MS - r0) * rng.random(n); tm = np.minimum(np.sqrt(np.maximum(re ** 2 / MU ** 2 - 1, 0)), re / r0); te = tm * rng.uniform(-1, 1, n)
    rad = beta(R) if mode == 0 else R - .03 * rng.random(n); ang = np.pi / 2 * rng.random(n) ** 2; P = rad * np.sin(ang), rad * np.cos(ang)
    th2 = np.where(rng.random(n) < .5, np.pi / 2, ang + (np.pi / 2 - ang) * rng.random(n)); S, C = np.sin(th2), np.cos(th2); A, B = C - t0 * S, S - te * C
    r = np.minimum(R, np.minimum(np.where(A > 1e-9, r0 / np.maximum(A, 1e-9), 9), np.where(B > 1e-9, re / np.maximum(B, 1e-9), 9))); z2, s2 = r * S, r * C
    ok = (rad >= MU) & (t0 > 1) & (beta(r0) <= re) & (P[1] < r0 + t0 * P[0]) & (P[0] < re + te * P[1]) & (z2 > P[0] + 1e-6)
    tb = (P[1] - s2) / (z2 - P[0]); sig = s2 + z2 * tb; ok &= (sig > r0) & (tb > 0); r0, re, lam, t0, R, te, P0, P1, z2, s2, tb, sig = (q[ok] for q in (r0, re, lam, t0, R, te, P[0], P[1], z2, s2, tb, sig))
    b = np.arctan(tb); amax = np.arctan(t0); aP = np.arctan((P1 - r0) / P0); lo = np.maximum(np.pi / 4, aP); hi = np.minimum(amax, np.pi - b - 1e-6); g = lambda a: lam * np.cos(a) * np.tan((a + b) / 2) - 1
    # root of g on its decreasing branch: tan a sin(a+b) > 1
    G = np.linspace(0, 1, 60)[:, None]; aa = lo + (hi - lo) * G; va = g(aa); dn = (va[:-1] > 0) & (va[1:] <= 0) & (hi > lo); has = dn.any(0); k = dn.argmax(0); j = np.arange(len(b)); l, h = aa[k, j], aa[np.minimum(k + 1, 59), j]
    for _ in range(40): m = (l + h) / 2; f = g(m) > 0; l = np.where(f, m, l); h = np.where(f, h, m)
    a = h; zV = (sig - r0) / (np.tan(a) + tb); sV = r0 + zV * np.tan(a); has &= (np.hypot(zV, sV) < R) & (zV < P0) & (zV > 0)
    if not has.any(): continue
    r0, re, lam, t0, R, te, P0, P1, z2, s2, zV, sV, tb, sig, a, b = (q[has] for q in (r0, re, lam, t0, R, te, P0, P1, z2, s2, zV, sV, tb, sig, a, b)); tot += len(r0)
    first = lambda z, s: -r0 * np.log(z / (2 * r0)) + lam * np.hypot(z, s - r0); ed = lambda z1, s1, z, s: -Iv(z1, s1, z, s) + lam * np.hypot(z - z1, s - s1)
    m2 = first(zV, sV) + ed(zV, sV, z2, s2); c1 = first(P0, P1) + ed(P0, P1, z2, s2)
    zl = (sig - r0) / (t0 + tb); sl = r0 + t0 * zl; A = 1 + tb ** 2; Bq = -2 * sig * tb; q = Bq ** 2 - 4 * A * (sig ** 2 - R ** 2); zc = np.where(q > 0, (-Bq - np.sqrt(np.maximum(q, 0))) / (2 * A), -1); ze = np.maximum(zl, zc); se = sig - tb * ze   # exit point of the line
    m1 = np.maximum(c1, first(ze, se) + ed(ze, se, z2, s2))
    A = 1 + t0 ** 2; zco = (-r0 * t0 + np.sqrt(r0 ** 2 * t0 ** 2 - A * (r0 ** 2 - R ** 2))) / A
    for f in np.linspace(.05, 1, 12):    # one vertex on the support line at A0, beyond the exit point (above P)
        z = ze + (zco - ze) * f; m1 = np.where(zco > ze, np.maximum(m1, first(z, r0 + t0 * z) + ed(z, r0 + t0 * z, z2, s2)), m1)
    for f in np.linspace(.02, .98, 12): z = ze * f; m1 = np.maximum(m1, first(z, r0 + t0 * z) + ed(z, r0 + t0 * z, P0, P1) + ed(P0, P1, z2, s2)) # before it, with P
    idx = np.where((m2 > m1) & (z2 < 1e9))[0]
    for i in idx[np.argsort(-(m2 - m1)[idx])][:25]:
        if s2[i] > 1e-9:      # tail beyond V2 is common to both chains: compare chains ending at V2 by the same optimization with E replaced by V2 only if V2=E
            continue
        surv += 1; par = (r0[i], re[i], t0[i], te[i], R[i]); bb = best_boundary(par, lam[i], np.array([P0[i], P1[i]]), rng, starts=int(sys.argv[4]) if len(sys.argv) > 4 else 12); ex = m2[i] - bb[0]
        if ex > worst: worst = ex; print('excess %.6f  rho0 %.4f rho_e %.4f slope bound %.3f tilt %.3f R %.4f lam %.3f P (%.4f,%.4f) V (%.4f,%.4f)' % (ex, *par[:4], R[i], lam[i], P0[i], P1[i], zV[i], sV[i]), flush=True)
print('mode', mode, ': exceptional critical chains', tot, ', not beaten by simple chains (V2=E)', surv, ', largest excess over all chains on dR+{P}: %.6f' % worst)
