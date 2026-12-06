"""Hostile audit: the near-extremal sequence lies in the paper's class and approaches kappa (exact checks).

For rational (s,t) close to (s*,t*), ell = 10^e and delta = 10^-e we build the hexagon of constructor_A section 6.3
   (-1, a ell/2), (-1+delta, 0), (-t, 0), (0, s ell t), (0, s ell t + ell), (-1+delta, a ell + s ell delta),
a = 1 - s(1-t), add the apex (1, s ell t + ell/2 + s ell) and verify with k1_check.check_admissible (own hull, chord,
strip and clipping code, all exact).  c_p - c_a is enclosed with rational square-root bounds and compared with kappa.
"""
import mpmath as mp
from gmpy2 import mpq
from k1_check import check_admissible, cp_minus_ca_bounds, mpf_of

mp.mp.dps = 50
KAPPA = mp.mpf('0.090286582958070280889014091047957348799116978996243')

# rational approximations of (s*, t*) (s* = 1.0500151073625..., t* = 0.2228210516304...)
for (s, t) in [(mpq(21, 20), mpq(11, 50)), (mpq(105001511, 100000000), mpq(222821052, 1000000000))]:
    a = 1 - s * (1 - t)
    print("(s,t) = (%s, %s), a = %s" % (s, t, a))
    for e in (2, 3, 4, 6, 8):
        ell, dl = mpq(10) ** e, mpq(1, 10 ** e)
        Q = [(-1, a * ell / 2), (-1 + dl, 0), (-t, 0), (0, s * ell * t), (0, s * ell * t + ell), (-1 + dl, a * ell + s * ell * dl)]
        apex = (1, s * ell * t + ell / 2 + s * ell)
        ok, HQ = check_admissible("ell=1e%d" % e, Q, apex, verbose=False)
        lo, hi, A, ca = cp_minus_ca_bounds(HQ)
        v = mpf_of(lo)
        print("  ell = 1e%d: admissible in the paper's setting: %s;  c_p - c_a = %s;  kappa - value = %s;  value < kappa: %s"
              % (e, ok, mp.nstr(v, 20), mp.nstr(KAPPA - v, 6), mpf_of(hi) < KAPPA))
