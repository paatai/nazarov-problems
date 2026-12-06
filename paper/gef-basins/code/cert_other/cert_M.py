"""Certificate for the M-configuration (a saddle whose two ascending separatrices end at the same maximum).

g_M(z) = (z - 3/10) ((2z/5)^12 - 1).
Claim: for every entire f with sup_{|z| <= R0+1} |f - g_M| <= eps, that is sup_{|z| <= 4} |f - g_M| <= 2^-30
(R0 = 3, eps = 2^-30; every enclosure lies in the certified region |z| < R0 = 3):
  (i)   U_f has exactly one critical point m_f in D(m~, R_m); it is a strict local maximum;
  (ii)  U_f has exactly one critical point sigma_f in the block R_sigma; it is a saddle;
  (iii) the connected component of {U_f > c} containing sigma_f (c < U_f(sigma_f)) is covered by the
        flooded squares, which contain no critical point except sigma_f and m_f.
Hence both ascending separatrices of sigma_f (on which U > U(sigma_f) > c) end at m_f.
"""
import sys
import time
import json
from cert_core import *

c12 = Fraction(5, 2) ** 12
coeffs = [Fraction(3, 10), Fraction(-1)] + [0] * 10 + [Fraction(-3, 10) / c12, 1 / c12]
import os
EPS = 2.0 ** -int(os.environ.get("CERT_EPS_EXP", "30"))
F = Fam(coeffs, eps=EPS, R0=3.0, name='g_M')
H = float(sys.argv[1]) if len(sys.argv) > 1 else 0.01
DELTA = float(sys.argv[2]) if len(sys.argv) > 2 else 0.1
log = {'h': H, 'delta': DELTA, 'eps': EPS}
t0 = time.time()
RHO = max(1e-6, 1000 * EPS)


def rect_region(fr, alpha, beta, kind, margin=1e-9):
    def contains(c, half):
        for dx in (-half, half):
            for dy in (-half, half):
                w = (complex(c) + complex(dx, dy) - fr.s) / fr.rotf
                if abs(w.real) > alpha - margin or abs(w.imag) > beta - margin:
                    return False
        return True
    return {'kind': kind, 'contains': contains}


def disk_region(c0, R, kind, margin=1e-9):
    def contains(c, half):
        return abs(complex(c) - c0) + half * math.sqrt(2) < R - margin
    return {'kind': kind, 'contains': contains}


# ---- (i) the maximum m
mt = F.newton_crit(-0.86 + 0j).real
okm, kindm, psm = krawczyk(F, complex(mt, 0), RHO)
print('m ~ %.12f: krawczyk ok=%s kind=%s' % (mt, okm, kindm))
assert okm and kindm == 'max'
Rm = 0.15
oku, worstpsi = max_disk_unique(F, complex(mt, 0), Rm, 30)
print('   |psi| < 1 on D(m~, %.3f): %s (sup|psi| <= %.4f)  => unique critical point there' % (Rm, oku, worstpsi))
assert oku
log['m'] = dict(x=mt, Rm=Rm, sup_psi=worstpsi, krawczyk=okm)
Dm = disk_region(complex(mt, 0), Rm, 'max')

# ---- (ii) sigma on the real axis; psi(sigma) < 0 so theta0 = pi, rot = -i;
# uniqueness region: Re(psi * rot^2) > 1 on the block (cone condition with kappa = 1)
st = complex(F.newton_crit(1.16 + 0j).real, 0)
oks, kinds, pss = krawczyk(F, st, RHO)
print('sigma ~ %.12f: krawczyk ok=%s kind=%s |psi| in [%.5f, %.5f]' % (st.real, oks, kinds, float(pss.abs_lower()), float(pss.abs_upper())))
assert oks and kinds == 'saddle'
fr_s = Frame(st, math.pi)
assert fr_s.t == -1
al, be = 0.12, 0.08
okc, minre, worst = cone_block(F, fr_s, al, be, 1.0, 24, 16)
print('   Re(psi rot^2) > 1 on block |u|<=%.2f, |v|<=%.2f: %s (min Re psi~ - 1 = %.4f)' % (al, be, okc, minre))
assert okc
Rs = rect_region(fr_s, al, be, 'saddle')
Us_b = F.U_point(C(st))
# U(sigma_f) >= U(st) - (|G(st)| r + (1+|psi|) r^2 / 2), r = 1e-6 sqrt2: take level well below
Us = float(Us_b.mid())
level = Us - DELTA
okl = bool((F.U_disk(C(st), RHO * 1.5)).lower() > level)
print('   U(sigma~) = %.8f ; flood level c = U - %.3f = %.6f ; U(sigma_f) > c certified: %s' % (Us, DELTA, level, okl))
assert okl
log['sigma'] = dict(x=st.real, krawczyk=oks, block=[al, be], min_repsi_minus_1=minre, U=Us, level=level)

# ---- (iii) flood
box = (-2.75, 2.75, -2.75, 2.75)
seeds = [st + complex(dx, dy) for dx in (-2 * RHO, 0, 2 * RHO) for dy in (-2 * RHO, 0, 2 * RHO)]
print('flood at level c from sigma (h=%.4f) ...' % H)
R = flood(F, level, seeds, H, box, [Dm, Rs], maxcells=10**6)
print('   status=%s flooded=%s met=%s cells examined=%s (%.0fs)' % (R['status'], R.get('nflood'), R.get('met'), R.get('ncells'), time.time() - t0))
assert R['status'] == 'ok' and R['met'] == {0, 1}
log['flood'] = dict(status=R['status'], nflood=R['nflood'], ncells=R['ncells'], met=sorted(R['met']))
fl = np.array(R['flooded'])
xs, ys = (fl[:, 0] + .5) * H, (fl[:, 1] + .5) * H
print('   flooded region: x in [%.3f, %.3f], y in [%.3f, %.3f], max |z| = %.3f' % (xs.min(), xs.max(), ys.min(), ys.max(), np.max(np.hypot(xs, ys))))
log['flood'].update(xrange=[xs.min(), xs.max()], yrange=[ys.min(), ys.max()], maxabs=float(np.max(np.hypot(xs, ys))))
log['enclosure_calls'] = F.calls
log['time_s'] = time.time() - t0
print('ALL M-CHECKS PASSED (enclosure calls %d, %.0fs)' % (F.calls, time.time() - t0))
json.dump(log, open('cert_M_log.json', 'w'), indent=1, default=str)

