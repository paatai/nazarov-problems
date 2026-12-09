"""Paper audit 1: constants of Theorem A (Cauchy-disc proof) versus Remark 3.1 (contour proof).

Disc proof:    C = 2,  kappa_p  = (ln 2 / 2) sin(omega_p)
Contour proof: C'_p = max{e, 1/2 + 1/(pi sin(omega_p/2))},  kappa'_p = (1/2) sin(omega_p/2)
with omega_p = pi * min(1/p, 1/p').  kappa_p / kappa'_p = 2 ln 2 cos(omega_p/2), so kappa_p < kappa'_p
exactly when omega_p > omega* = 2 arccos(1/(2 ln 2)).  Also records the Liskevich--Perelmuter rate of
Remark 3.2 and checks phi_p > omega_p on a grid.
Run:  python3 kappa_crossover.py > kappa_crossover.txt
"""
import mpmath as mp

mp.mp.dps = 30
ln2 = mp.log(2)


def omega(p):
    p = mp.mpf(p)
    return mp.pi * min(1 / p, 1 - 1 / p)


def kappa_disc(p):
    return ln2 / 2 * mp.sin(omega(p))


def kappa_contour(p):
    return mp.sin(omega(p) / 2) / 2


def C_contour(p):
    return max(mp.e, mp.mpf(1) / 2 + 1 / (mp.pi * mp.sin(omega(p) / 2)))


def phi_LP(p):
    p = mp.mpf(p)
    return mp.pi / 2 - mp.atan(abs(p - 2) / (2 * mp.sqrt(p - 1)))


wstar = 2 * mp.acos(1 / (2 * ln2))
p_hi = mp.pi / wstar
p_lo = 1 / (1 - wstar / mp.pi)
print("omega* = 2 arccos(1/(2 ln 2)) =", mp.nstr(wstar, 12), " (pi/2 =", mp.nstr(mp.pi / 2, 12), ")")
print("kappa_p < kappa'_p exactly for", mp.nstr(p_lo, 8), "< p <", mp.nstr(p_hi, 8))
for p in [p_lo, p_hi]:
    print("  at p =", mp.nstr(p, 10), ": kappa =", mp.nstr(kappa_disc(p), 10), " kappa' =", mp.nstr(kappa_contour(p), 10))
print()
print("p        omega_p    kappa_p(disc) kappa'_p(contour) C'_p      kappa_LP=ln2*sqrt(p-1)/p  phi_p>omega_p")
for p in ["1.1", "1.25", "1.5", "1.9", "1.95", "1.96", "2", "2.05", "2.06", "2.5", "3", "4", "6", "10", "100"]:
    pp = mp.mpf(p)
    klp = ln2 / 2 * mp.sin(phi_LP(pp))
    assert abs(klp - ln2 * mp.sqrt(pp - 1) / pp) < mp.mpf(10) ** -25
    print(f"{p:7s}  {mp.nstr(omega(pp), 6):9s}  {mp.nstr(kappa_disc(pp), 6):12s}  {mp.nstr(kappa_contour(pp), 6):16s}  "
          f"{mp.nstr(C_contour(pp), 6):8s}  {mp.nstr(klp, 6):24s}  {phi_LP(pp) > omega(pp) or pp == 2}")
bad = [p for p in (mp.mpf(1) + mp.mpf(k) / 1000 for k in range(1, 99000)) if p != 2 and not phi_LP(p) > omega(p)]
print()
print("grid p = 1.001 ... 99.999 (step 0.001), p != 2: points with phi_p <= omega_p:", len(bad))
