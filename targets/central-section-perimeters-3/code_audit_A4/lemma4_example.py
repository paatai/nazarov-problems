# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md, Lemma 4 with a point P: explicit examples in which the supremum is NOT attained with vertices on (boundary of R) + {P}.
# M1: dynamic program on the boundary of R (n nodes, refined) with P as an optional vertex; M2: chain A0, V, E with P in the interior of the edge VE.
import numpy as np
from scipy.optimize import minimize_scalar
def I(z1, s1, z2, s2):      # int rho dr/sin r over an edge = (V x V') int_0^1 du/((1-u)z1+u z2); stable for z1 close to z2, also for very small z
    t = (z2 - z1) / z1; return (s1 * z2 - s2 * z1) * (np.log1p(t) / (z2 - z1) if abs(t) > 1e-9 else (1 - t / 2) / z1)
def M1(r0, re, t0, te, R, lam, P, n, graded=False, more=(), corners=True):
    th = np.linspace(0, np.pi / 2, n + 1)[1:-1]
    if graded: th = np.r_[th, np.geomspace(2e-5, .2, n), np.arctan2(P[0], P[1]) * (1 + np.geomspace(1e-4, .3, 40)), np.arctan2(P[0], P[1]) * (1 - np.geomspace(1e-4, .9, 40))]; th = th[th < np.pi / 2 - 1e-9]
    extra = list(more)                                   # corners of R: support line at A0 / circle, circle / line at E
    b = 2 * r0 * t0; a = 1 + t0 ** 2; q = b * b - 4 * a * (r0 ** 2 - R ** 2); zc = (-b + np.sqrt(q)) / (2 * a); extra.append(np.arctan2(zc, r0 + t0 * zc))
    b = 2 * re * te; a = 1 + te ** 2; q = b * b - 4 * a * (re ** 2 - R ** 2); sc = (-b + np.sqrt(q)) / (2 * a); extra.append(np.arctan2(re + te * sc, sc))
    if not corners: extra = list(more)
    th = np.unique(np.r_[th, [e for e in extra if 0 < e < np.pi / 2]]); S, C = np.sin(th), np.cos(th); A, B = C - t0 * S, S - te * C
    rad = np.minimum(R, np.minimum(np.where(A > 1e-12, r0 / np.maximum(A, 1e-12), 9), np.where(B > 1e-12, re / np.maximum(B, 1e-12), 9)))
    z, s, an = np.r_[rad * S, re], np.r_[rad * C, 0.], np.r_[th, np.pi / 2]; a = np.arctan2(P[0], P[1]); rp = np.hypot(*P); us, uc = P / rp; k = len(z)
    zi, si, zj, sj = z[:, None], s[:, None], z[None], s[None]
    with np.errstate(all='ignore'):
        dz = zj - zi; J = np.where(abs(dz) < 1e-10, (si - sj) / zi, (si * zj - sj * zi) / dz * np.log(zj / zi)); W = -J + lam * np.hypot(dz, sj - si)
        rc = (zi * sj - zj * si) / (us * (sj - si) - uc * dz); cross = (an[:, None] <= a) & (an[None] > a) & (rc < rp - 1e-13)
        e1 = np.array([-I(z[i], s[i], *P) + lam * np.hypot(P[0] - z[i], P[1] - s[i]) for i in range(k)]); e2 = np.array([-I(*P, z[i], s[i]) + lam * np.hypot(P[0] - z[i], P[1] - s[i]) for i in range(k)])
        W = np.where(cross, e1[:, None] + e2[None], W); F0 = -r0 * np.log(z / (2 * r0)) + lam * np.hypot(z, s - r0); rc0 = (-z * r0) / (us * (s - r0) - uc * z)
        fP = -r0 * np.log(P[0] / (2 * r0)) + lam * np.hypot(P[0], P[1] - r0); F0 = np.where((an > a) & (rc0 < rp - 1e-13), fP + e2, F0)
    F = F0.copy(); pr = np.full(k, -1)
    for j in range(1, k):
        v = F[:j] + W[:j, j]; i = v.argmax()
        if v[i] > F[j]: F[j] = v[i]; pr[j] = i
    ch = []; j = k - 1
    while j >= 0: ch.append((round(z[j], 4), round(s[j], 4))); j = pr[j]
    return F[-1], ch[::-1]
def M2(r0, re, t0, R, lam, P):
    d = np.array([P[0] - re, P[1]]); d /= np.hypot(*d)
    def val(t):
        V = P + t * d
        if V[0] <= 1e-9 or V[1] > r0 + t0 * V[0] or np.hypot(*V) > R or V[1] < r0 * (1 - V[0] / re): return -9.
        return -r0 * np.log(V[0] / (2 * r0)) + lam * np.hypot(V[0], V[1] - r0) - I(*V, re, 0.) + lam * np.hypot(V[0] - re, V[1])
    ts = np.linspace(0, 1, 20001); v = np.array([val(t) for t in ts]); i = v.argmax(); return v[i], P + ts[i] * d, v[0], v[np.where(v > -8)[0][-1]]
if __name__ == '__main__':
    for lab, (r0, re, t0, te, R, lam, ang, dist) in (('left arc, |P|=beta(R)', (.935, .612, 1.338, -.419, 1.211, 1.312, 6.2, .986)), ('left arc', (1.053, .616, 1.593, -.295, 1.176, 2.218, 21.4, .777)),
                                                    ('right arc', (1.149, .858, 1.339, -.444, 1.192, 1.825, 2.2, 1.172)), ('right arc', (.957, .847, 1.131, .260, 1.006, 1.758, 3.8, .978))):
        P = dist * np.array([np.sin(np.radians(ang)), np.cos(np.radians(ang))]); print(lab, 'rho0 %.3f rho_e %.3f slope %.3f tilt %.3f R %.3f lambda %.3f P=(%.4f,%.4f)' % (r0, re, t0, te, R, lam, *P))
        for n in (90, 360, 1440): m, ch = M1(r0, re, t0, te, R, lam, P, n); print('   n=%4d  M1 = %.6f  chain' % (n, m), ch)
        m2, V, vP, vend = M2(r0, re, t0, R, lam, P); print('   M2 = %.6f with V = (%.4f, %.4f);  V=P gives %.6f, V at the boundary of R %.6f;  line of slope at V: %.4f, |V| = %.4f' % (m2, *V, vP, vend, r0 + t0 * V[0], np.hypot(*V)))
