"""P7 scan with l = 0.9 l*(m) kept in high precision (avoids the equality case l = l*)."""
import mpmath as mp
from p7_check import check
mp.mp.dps = 40
for delta in [0.1, 0.5, 0.8, 0.95]:
    for m in [0.001, 0.01, 0.05, 0.2]:
        dm, mm = mp.mpf(delta), mp.mpf(m)
        lstar = mp.findroot(lambda s: dm * mp.log(mp.e ** s + 1 - mm) - s, 0.3)
        rr = check(delta, m, lstar * mp.mpf('0.9'), mp.mpf('1e-3'), jmax=20000)
        print(f"delta={delta} m={m}: l=0.9 l*: mu(B)/chi={mp.nstr(rr['muB_over_chi'],6)} min margin breaks={mp.nstr(rr['min_break'],3)} "
              f"grid={mp.nstr(rr['min_grid'],3)} mu(A)<phi(mu(C)): {rr['muA'] < rr['phiC']}")
