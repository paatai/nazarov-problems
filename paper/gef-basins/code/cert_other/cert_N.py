"""Certificate for the N-configuration (two distinct saddles joining the same two zeros).

g_N(z) = (z^2 - d^2)(z^4 + r^4),  d = 287/200,  r = 3/2.
Claim: for every entire f with sup_{|z| <= R0+1} |f - g_N| <= eps, that is sup_{|z| <= 7/2} |f - g_N| <= 2^-30
(R0 = 5/2, eps = 2^-30; every enclosure lies in the certified region |z| < R0 = 5/2),
  * U_f has exactly one critical point sigma_f in the square X (centre i*y_s, radius rho_s), a saddle;
  * the disk D(d, r_T) is trapping, contains no critical point, and exactly one zero b_f;
  * the closed tube T bounded by the entrance segment T0, the two walls and the chord T_K inside D(d, r_T)
    is a simple polygon; the flow crosses T0 and the walls into T; f != 0 on the boundary of T and its winding
    number there is 0; and f != 0, grad U_f != 0 on every grid square that meets T and is not contained in the
    open disk D(d, r_T);
  * hence the descending separatrix of sigma_f leaving through the right exit enters T, stays in
    T u D(d, r_T), a compact set without critical points whose only zero is b_f, and terminates at b_f.
By the symmetries z -> -conj(z) and z -> conj(z) of g_N (which map F_eps to itself), the same holds for
the left branch (ending at a_f in D(-d, r_T)) and for the conjugate saddle conj-sigma.
Usage: python3 cert_N.py [alpha beta kappa alpha_w r_T wall_margin [h]]  (defaults 0.03 0.03 0.5 0.04 0.1 0.002 2^-7)
"""
import sys
import time
import json
from cert_core import *

d = Fraction(287, 200)
r = Fraction(3, 2)
coeffs = [-d ** 2 * r ** 4, 0, r ** 4, 0, -d ** 2, 0, 1]
import os
EPS = 2.0 ** -int(os.environ.get("CERT_EPS_EXP", "30"))
F = Fam(coeffs, eps=EPS, R0=2.5, name='g_N')

alpha = float(sys.argv[1]) if len(sys.argv) > 1 else 0.03
beta = float(sys.argv[2]) if len(sys.argv) > 2 else 0.03
kappa = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
alpha_w = float(sys.argv[4]) if len(sys.argv) > 4 else 0.04
rT = float(sys.argv[5]) if len(sys.argv) > 5 else 0.1
wmargin = float(sys.argv[6]) if len(sys.argv) > 6 else 0.002
HC = float(sys.argv[7]) if len(sys.argv) > 7 else 2.0 ** -7

log = {}
t0 = time.time()
# --- the saddle sigma on the imaginary axis
ys = F.newton_crit(0.29j).imag
s_t = 1j * ys
rho_s = max(1e-6, 1000 * EPS)
ok, kind, ps = krawczyk(F, s_t, rho_s)
print('sigma ~ %.12f i  krawczyk ok=%s kind=%s  |psi| in [%.6f, %.6f]' % (ys, ok, kind, float(ps.abs_lower()), float(ps.abs_upper())))
log['sigma'] = dict(y=ys, rho=rho_s, ok=ok, kind=kind, abspsi=[float(ps.abs_lower()), float(ps.abs_upper())])
assert ok and kind == 'saddle'
# --- the maximum at 0 (reported, not needed)
okm, kindm, psm = krawczyk(F, 0j, 1e-6)
print('m0 = 0: krawczyk ok=%s kind=%s |psi|<=%.6f' % (okm, kindm, float(psm.abs_upper())))
log['m0'] = dict(ok=okm, kind=kindm)
# --- frame: theta0 = pi exactly (psi(sigma) real negative for g_N); rot = -i, e_a = -i, e_d = 1
fr = Frame(s_t, math.pi)
assert fr.t == -1, fr.t
okc, minre, worst = cone_block(F, fr, alpha, beta, kappa, 24, 24)
print('cone block alpha=%.4f beta=%.4f kappa=%.3f: ok=%s  min(Re psi~ - 1)=%.5f  worst cond=%.3e' % (alpha, beta, kappa, okc, minre, worst))
log['block'] = dict(alpha=alpha, beta=beta, kappa=kappa, ok=okc, minre=minre, worst=worst)
assert okc
sig_u = sig_v = rho_s * math.sqrt(2)
wJ = sig_u + kappa * (beta + sig_v)
print('exit half-width wJ = %.6f  (< alpha: %s)' % (wJ, wJ < alpha))
assert wJ < alpha
wT = wJ + wmargin
assert wT < alpha
# exit side v = +beta: z = s + rot (u + i beta) = s - i u + beta ; left endpoint = u = -wT (upper)
PL = fr.z(-wT, beta)
PR = fr.z(wT, beta)
o = acb(0, -1) * acb(0, 1)  # o = i * rot = i * (-i) = 1
okT, wT0 = certify_entrance(F, PL, PR, fr.rot * acb(0, 1), +1)
print('entrance T0 = [%s, %s]: V.o > 0: %s (worst %.3e)' % (PL, PR, okT, wT0))
log['T0'] = dict(PL=[PL.real, PL.imag], PR=[PR.real, PR.imag], ok=okT, worst=wT0)
assert okT
# --- target disk at b = d
bt = float(d)
okR, err, lin = rouche_disk(F, bt, rT)
print('Rouche D(%.3f, %.3f): ok=%s  (%.3e < %.3e)' % (bt, rT, okR, err, lin))
okTr, wtr = trap_disk(F, bt, rT, 256, inward=True)
print('trapping (V inward on circle): ok=%s worst %.3e' % (okTr, wtr))
okCl = clean_disk(F, bt, rT, 20)
print('no critical point in D(b, rT): %s' % okCl)
log['target'] = dict(b=bt, rT=rT, rouche=okR, trap=okTr, clean=okCl)
assert okR and okTr and okCl
# --- walls
Lw, okL = build_wall(F, PL, +1, +1, alpha_w, bt, rT)
Rw, okRr = build_wall(F, PR, +1, -1, alpha_w, bt, rT)
print('walls built: left %d pts reached=%s, right %d pts reached=%s  (%.1fs)' % (len(Lw), okL, len(Rw), okRr, time.time() - t0))
assert okL and okRr
cL = certify_wall(F, Lw, +1, +1)
print('left wall inward: ok=%s checks=%d worst V.n/|seg| = %.3e  fail_at=%s  (%.1fs)' % (cL[0], cL[1], cL[2], cL[3], time.time() - t0))
cR = certify_wall(F, Rw, +1, -1)
print('right wall inward: ok=%s checks=%d worst = %.3e fail_at=%s  (%.1fs)' % (cR[0], cR[1], cR[2], cR[3], time.time() - t0))
assert cL[0] and cR[0]
# closing segment inside D(b, rT)
inK = abs(Lw[-1] - bt) < rT and abs(Rw[-1] - bt) < rT
print('T_K endpoints in D(b, rT): %s  (|L_K-b|=%.4f, |R_K-b|=%.4f)' % (inK, abs(Lw[-1] - bt), abs(Rw[-1] - bt)))
# exact check of the endpoint condition
def in_disk_exact(z, c, rr):
    x, y = Fraction(z.real) - Fraction(c), Fraction(z.imag)
    return x * x + y * y < Fraction(rr) ** 2
inK = in_disk_exact(Lw[-1], bt, rT) and in_disk_exact(Rw[-1], bt, rT)
assert inK
# polygon: T0 (PL -> PR), right wall forward, T_K (R_K -> L_K), left wall backward
poly = [PL] + Rw + list(reversed(Lw))[:-1]
# (Rw[0] == PR, Lw[0] == PL; drop duplicate PL at the end)
assert Rw[0] == PR and Lw[0] == PL
area = signed_area(poly)
print('polygon: %d vertices, signed area %.5f (positive = counterclockwise)' % (len(poly), float(area)))
assert area > 0
okS, info = polygon_simple(poly)
print('polygon simple (exact): %s  (%s candidate pairs)  (%.1fs)' % (okS, info, time.time() - t0))
assert okS
okW, tot, npc = winding_zero(F, poly)
print('winding number of f along the polygon = 0: %s  (arg change in [%.3e, %.3e], %d pieces)  (%.1fs)' % (
    okW, float(tot.lower()), float(tot.upper()), npc, time.time() - t0))
assert okW
# grad U != 0 and f != 0 on the closed tube outside the open target disk (inside it: clean_disk above)
assert HC > 0 and math.frexp(HC)[0] == 0.5, 'grid h must be a power of 2'
Ec, Ic = polygon_cells(poly, HC)
cells = [(k, j) for k, j in Ec + Ic
         if not all(in_disk_exact(complex(x, y), bt, rT) for x in (k * HC, (k + 1) * HC) for y in (j * HC, (j + 1) * HC))]
print('tube cover: grid h = 2^%d, %d squares meet an edge, %d interior squares, %d inside the open disk D(b, rT) omitted' % (
    math.frexp(HC)[1] - 1, len(Ec), len(Ic), len(Ec) + len(Ic) - len(cells)))
okV, npieces, badc = cover_cells(F, cells, HC)
print('grad U != 0 and f != 0 on every square meeting the tube outside int D(b, rT): %s  (%d squares, %d pieces, fail_at=%s)  (%.1fs)' % (
    okV, len(cells), npieces, badc, time.time() - t0))
log['cover'] = dict(h=HC, edge=len(Ec), interior=len(Ic), certified=len(cells), pieces=npieces, ok=okV)
assert okV
# block-disjointness of walls (not needed for the argument, reported)
mind = min(abs(z - s_t) for z in Lw + Rw)
print('min distance of wall vertices to sigma: %.4f' % mind)
log['walls'] = dict(alpha_w=alpha_w, nL=len(Lw), nR=len(Rw), left=cL[:3], right=cR[:3], poly_n=len(poly),
                    area=float(area), simple=okS, winding_ok=okW, arg_change=[float(tot.lower()), float(tot.upper())])
log['enclosure_calls'] = F.calls
log['time_s'] = time.time() - t0
print('ALL N-CHECKS PASSED  (enclosure calls %d, %.1fs)' % (F.calls, time.time() - t0))
json.dump(log, open('cert_N_log.json', 'w'), indent=1, default=str)
np.save('cert_N_walls.npy', np.array([np.array(Lw), np.array(Rw)], dtype=object), allow_pickle=True)
