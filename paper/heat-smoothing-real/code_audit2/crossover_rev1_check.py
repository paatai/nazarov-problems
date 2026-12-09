"""Paper auditor 2, confirmation round (revision 1): Remark 3.1 crossover and Remark 3.2 angle comparison, 40 digits.
kappa_p = (ln2/2) sin(omega_p) (Theorem A), kappa'_p = (1/2) sin(omega_p/2), C'_p = max(e, 1/2 + 1/(pi sin(omega_p/2))),
omega_p = pi*min(1/p, 1/p'), phi_p = pi/2 - arctan(|p-2|/(2 sqrt(p-1))).  Usage: python3 crossover_rev1_check.py"""
import mpmath as mp
mp.mp.dps = 40
om = lambda p: mp.pi * min(1 / p, 1 - 1 / p)
kap = lambda p: mp.log(2) / 2 * mp.sin(om(p))
kapp = lambda p: mp.sin(om(p) / 2) / 2
Cp = lambda p: max(mp.e, mp.mpf(1) / 2 + 1 / (mp.pi * mp.sin(om(p) / 2)))
phi = lambda p: mp.pi / 2 - mp.atan(abs(p - 2) / (2 * mp.sqrt(p - 1)))
ws = 2 * mp.acos(1 / (2 * mp.log(2)))
pp = mp.pi / ws; pm = pp / (pp - 1)
print("omega* = 2 arccos(1/(2 ln2)) =", mp.nstr(ws, 15))
print("p_+ = pi/omega* =", mp.nstr(pp, 15), "  p_- = p_+' =", mp.nstr(pm, 15), "  1 - pi/omega* * ... check pm via omega:", mp.nstr(mp.pi * (pm - 1) / pm - ws, 5))
r1 = mp.findroot(lambda p: kap(p) - kapp(p), 1.95); r2 = mp.findroot(lambda p: kap(p) - kapp(p), 2.05)
print("roots of kappa_p - kappa'_p:", mp.nstr(r1, 15), mp.nstr(r2, 15))
print("identity kappa/kappa' = 2 ln2 cos(omega/2) at p=1.3, 3, 7:", [mp.nstr(kap(p) / kapp(p) - 2 * mp.log(2) * mp.cos(om(p) / 2), 3) for p in (mp.mpf('1.3'), 3, 7)])
grid = [mp.mpf(1) + mp.mpf(k) / 1000 for k in range(1, 20000)]
sg = [mp.sign(kap(p) - kapp(p)) for p in grid]
print("sign changes of kappa - kappa' on p in (1, 21), step 0.001:", sum(1 for a, b in zip(sg, sg[1:]) if a != b))
print("kappa_2 =", mp.nstr(kap(2), 6), " kappa'_2 =", mp.nstr(kapp(2), 6), " kappa_6 =", mp.nstr(kap(6), 6), " kappa'_6 =", mp.nstr(kapp(6), 6))
print("min C'_p over grid =", mp.nstr(min(Cp(p) for p in grid[::50]), 10), "(>= e =", mp.nstr(mp.e, 10), ")")
print("cos(phi_p) - (1 - 2/p) max over p in (2, 21):", mp.nstr(max(abs(mp.cos(phi(p)) - (1 - 2 / p)) for p in grid if p > 2), 3))
print("phi_p invariant under p -> p': max |phi_p - phi_p'| =", mp.nstr(max(abs(phi(p) - phi(p / (p - 1))) for p in grid[::37]), 3))
f = lambda x: mp.sin(mp.pi * x / 2) ** 2 - x
print("f(x)=sin^2(pi x/2)-x: f(0) =", f(0), " f(1/2) =", mp.nstr(f(mp.mpf(1) / 2), 3), " f'' = (pi^2/2)cos(pi x) >= 0 on [0,1/2]; max f on (0,1/2) grid =",
      mp.nstr(max(f(mp.mpf(k) / 10000) for k in range(1, 5000)), 5))
print("phi_p > omega_p on grid p != 2:", all(phi(p) > om(p) for p in grid if p != 2))
