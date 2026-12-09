"""Paper audit 1, confirmation round (revision 1): the new statements of Remarks 3.1 and 3.2.

Remark 3.1: kappa_p = (ln2/2) sin(omega_p), kappa'_p = (1/2) sin(omega_p/2), kappa_p = 2 ln2 cos(omega_p/2) kappa'_p;
kappa_p > kappa'_p exactly when omega_p < omega* = 2 arccos(1/(2 ln2)), i.e. p < p_- or p > p_+ with p_+ = pi/omega*,
p_- = p_+'.  Checks every digit printed in the revised remark.
Remark 3.2: invariance of omega_p and varphi_p under p -> p', cos(varphi_p) = 1 - 2/p for p > 2, and
g(x) = sin^2(pi x/2) - x <= 0 on [0, 1/2] with g'' = (pi^2/2) cos(pi x) >= 0 and g < 0 on the open interval.
Run:  python3 r1_crossover_check.py > r1_crossover_check.txt
"""
import mpmath as mp

mp.mp.dps = 50
ln2 = mp.log(2)


def omega(p):
    return mp.pi * min(1 / p, 1 - 1 / p)


def kap(p):
    return ln2 / 2 * mp.sin(omega(p))


def kapc(p):
    return mp.sin(omega(p) / 2) / 2


def phi(p):
    return mp.pi / 2 - mp.atan(abs(p - 2) / (2 * mp.sqrt(p - 1)))


ws = 2 * mp.acos(1 / (2 * ln2))
pp = mp.pi / ws
pm = pp / (pp - 1)
print("omega* =", mp.nstr(ws, 20))
print("p_-    =", mp.nstr(pm, 20), "  check 1/(1-omega*/pi) =", mp.nstr(1 / (1 - ws / mp.pi), 20))
print("p_+    =", mp.nstr(pp, 20))
print("kappa - kappa' at p_-, p_+:", mp.nstr(kap(pm) - kapc(pm), 5), mp.nstr(kap(pp) - kapc(pp), 5))


def trunc_ok(x, s):
    lo = mp.mpf(s)
    return lo <= x < lo + mp.mpf(10) ** (-(len(s.split(".")[1])))


print("printed '1.53010...' is a truncation of omega*:", trunc_ok(ws, "1.53010"))
print("printed '1.94949...' is a truncation of p_-:", trunc_ok(pm, "1.94949"))
print("printed '2.05319...' is a truncation of p_+:", trunc_ok(pp, "2.05319"))
for p, k, kc in [(6, "0.173", "0.129"), (2, "0.3466", "0.3536")]:
    p = mp.mpf(p)
    print(f"p = {mp.nstr(p, 3)}: kappa = {mp.nstr(kap(p), 8)} (printed {k}), kappa' = {mp.nstr(kapc(p), 8)} (printed {kc})")
ident = max(abs(kap(p) - 2 * ln2 * mp.cos(omega(p) / 2) * kapc(p)) for p in (mp.mpf(1) + mp.mpf(k) / 97 for k in range(1, 2000)))
print("max |kappa_p - 2 ln2 cos(omega_p/2) kappa'_p| on a grid of p in (1, 21.6):", mp.nstr(ident, 3))
grid = [mp.mpf(1) + mp.mpf(k) / 10000 for k in range(1, 200000)]
bad = [p for p in grid if (kap(p) > kapc(p)) != (p < pm or p > pp)]
print("grid p = 1.0001 ... 20.9999: points where 'kappa_p > kappa'_p iff p < p_- or p > p_+' fails:", len(bad))
print("C'_p >= e > 2 on the grid:", all(max(mp.e, mp.mpf(1) / 2 + 1 / (mp.pi * mp.sin(omega(p) / 2))) >= mp.e for p in grid[::97]))
print()
inv = max(max(abs(omega(p) - omega(p / (p - 1))), abs(phi(p) - phi(p / (p - 1)))) for p in grid[::50])
cosid = max(abs(mp.cos(phi(p)) - (1 - 2 / p)) for p in grid[::50] if p > 2)
print("max deviation of invariance under p -> p' (omega_p, varphi_p):", mp.nstr(inv, 3))
print("max |cos(varphi_p) - (1 - 2/p)| for p > 2:", mp.nstr(cosid, 3))
xs = [mp.mpf(k) / 20000 for k in range(1, 10000)]
g = lambda x: mp.sin(mp.pi * x / 2) ** 2 - x
print("g(0), g(1/2):", mp.nstr(g(mp.mpf(0)), 3), mp.nstr(g(mp.mpf(1) / 2), 3))
print("g < 0 at all grid points of (0, 1/2):", all(g(x) < 0 for x in xs))
print("g'' = (pi^2/2) cos(pi x) > 0 at all grid points of (0, 1/2):", all(mp.pi ** 2 / 2 * mp.cos(mp.pi * x) > 0 for x in xs),
      "(and g''(1/2) = 0 exactly, so g is strictly convex on [0, 1/2])")
print("varphi_p > omega_p on the grid, p != 2:", all(phi(p) > omega(p) for p in grid if p != 2))
