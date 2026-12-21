# Evidence for claim L5 (not a proof). Run: nice -n 10 python3 l5_check.py
# u_n(x) = c J_0(|x|) + (c/10) J_n(|x|) cos(n theta), c = l / J_0(j_{1,2}), z = (j_{1,2}, 0).
# By linearity we take c = 1, l = J_0(j_{1,2}).
import mpmath as mp

mp.mp.dps = 30
j = mp.besseljzero(1, 2)          # second positive zero of J_1
l = mp.besselj(0, j)
print("j_{1,2} =", mp.nstr(j, 12), " J_0(j_{1,2}) =", mp.nstr(l, 12))

delta = mp.mpf("0.1")
gap = min(l - mp.besselj(0, j - delta), l - mp.besselj(0, j + delta))
print("min over r = j +- 0.1 of J_0(j) - J_0(r) =", mp.nstr(gap, 8))

ok = True
for n in [20, 21, 25, 30, 40, 60, 100, 200]:
    # upper bound |J_n(r)| <= (r/2)^n / n! on [j-0.1, j+0.1]
    jn_bound = (j + delta) ** n / 2 ** n / mp.factorial(n)
    jn_center = mp.besselj(n, j)
    side_ok = jn_bound / 10 < gap
    center_ok = jn_center > 0
    # annulus point x = z - (3,0): r = j - 3, theta = 0
    r0 = j - 3
    ann = abs(mp.besselj(0, r0) - l + mp.besselj(n, r0) / 10)
    # boxes B_k with |theta_k| + pi/n < phi_max, B_k closure inside D(z,2)
    phi_max = 2 * mp.asin(mp.sqrt((4 - delta ** 2) / (4 * j * (j + delta))))
    A = (phi_max - mp.pi / n) * n / (2 * mp.pi)
    count = 2 * int(mp.ceil(A)) - 1 if A > 0 else 0
    # count integers k with |k| < A
    count = sum(1 for k in range(-n, n + 1) if abs(k) < A)
    need = n / 17 - 2
    ok &= side_ok and center_ok and ann >= mp.mpf("0.6") and count >= need
    print(f"n={n:4d}  (r/2)^n/n!/10={mp.nstr(jn_bound/10,3):>10}  J_n(j)={mp.nstr(jn_center,3):>10}"
          f"  |u-l| at z-(3,0)={mp.nstr(ann,5)}  boxes in D(z,2)={count:3d}  n/17-2={float(need):.2f}"
          f"  {'OK' if (side_ok and center_ok and ann >= 0.6 and count >= need) else 'FAIL'}")
print("phi_max =", mp.nstr(phi_max, 8))
print("ALL OK" if ok else "SOME FAIL")
