"""Auditor 1, re-review of version 2 revision 1: checks of the new Appendix A(h) wording against Table 2."""
import mpmath as mp

mp.mp.dps = 40
j11 = mp.besseljzero(1, 1)
j21 = mp.besseljzero(2, 1)
print("j11 =", mp.nstr(j11, 10), " j11-0.03 =", mp.nstr(j11 - 0.03, 8), " j11+0.03 =", mp.nstr(j11 + 0.03, 8))
print("j21 =", mp.nstr(j21, 10), " j21-0.03 =", mp.nstr(j21 - 0.03, 8), " j21+0.03 =", mp.nstr(j21 + 0.03, 8))

table = {
    (1, 600): [(2.00, -1.8717), (3.00, -0.7376), (3.50, -0.2496), (3.75, -0.0455), (3.82, +0.0072), (4.00, +0.1849), (4.30, +0.4847)],
    (1, 2000): [(3.50, -0.2523), (3.80, -0.0190), (3.82, -0.0051), (3.83, +0.0018), (3.90, +0.0817)],
    (2, 600): [(4.00, -2.9082), (5.00, -0.3004), (5.10, -0.1252), (5.20, +0.0450), (5.40, +0.3330), (5.80, +0.7136)],
    (2, 2000): [(4.80, -0.6676), (5.12, -0.0472), (5.16, +0.0235), (5.25, +0.1769)],
}
ok = True
for (k, n), rows in table.items():
    jk = j11 if k == 1 else j21
    for c, m in rows:
        if c <= jk - 0.03:
            status = "claim negative: " + ("OK" if m < 0 else "FAIL")
            ok &= m < 0
        elif c >= jk + 0.03:
            status = "claim positive: " + ("OK" if m > 0 else "FAIL")
            ok &= m > 0
        else:
            status = "no claim (within 0.03 of j_k1)"
        print(f"k={k} n={n} c={c:.2f} max u={m:+.4f}: {status}")
print("first sentence consistent with Table 2:", ok)
print("3.82 < 3.83 < j11:", 3.83 < j11, "; j21 in (5.12, 5.16):", 5.12 < j21 < 5.16)

for n, c in [(2000, 3.83), (600, 3.82)]:
    x = mp.sin(mp.mpf(c) / (2 * n)) ** 2
    F = mp.hyp2f1(-n, n + 1, 2, x)
    print(f"n={n}, c={c}: F_(n,1)(sin^2(c/2n)) = {mp.nstr(F, 6)};  rim |b| <= 2*rho*F = {mp.nstr(2 * 3 * F, 6)} (rho = 3);"
          f"  limit Lambda_1(c) = {mp.nstr(2 * mp.besselj(1, c) / c, 6)}")
print("1.72*exp(-6.75)/1.5^2 =", mp.nstr(mp.mpf('1.72') * mp.e ** mp.mpf('-6.75') / mp.mpf('2.25'), 6))
