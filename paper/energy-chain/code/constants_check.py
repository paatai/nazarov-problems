"""Numerical constants quoted in the paper (Theorems D, E and the remarks), recomputed with mpmath.

Run:  python3 constants_check.py > constants_check_output.txt
"""
import mpmath as mp

mp.mp.dps = 30
s2 = 1 / mp.sqrt(2)

print("== Theorem D (site-wise bounds, any forcing) ==")
print("sqrt(e/2) =", mp.nstr(mp.sqrt(mp.e / 2), 10), "< 1.2")
for k in range(0, 3):
    a = s2 + mp.mpf(2) ** (mp.mpf(k + 1) / 2)
    b = 1 + mp.mpf('1.2') * mp.sqrt(k + 5)
    print("k=%d: 2^{-1/2} + 2^{(k+1)/2} = %s   vs   1 + 1.2 sqrt(k+5) = %s" % (k, mp.nstr(a, 6), mp.nstr(b, 6)))
# k >= 3: the bound of part (b) and the exact bound produced by the proof (before (1+1/k)^k < e)
worst = (mp.inf, None)
worst_exact = (mp.inf, None)
for k in list(range(3, 20001)) + [10 ** e for e in range(5, 13)]:
    k = mp.mpf(k)
    b = 1 + mp.mpf('1.2') * mp.sqrt(k + 5)
    partb = s2 + mp.sqrt(mp.e / 2) * (k + 1) / mp.sqrt(k - 1)
    exact = s2 + (1 + 1 / k) ** (k / 2) * k / mp.sqrt(2 * (k - 1))
    assert exact <= partb <= b
    worst = min(worst, (b - partb, int(k)))
    worst_exact = min(worst_exact, (b - exact, int(k)))
print("k >= 3 (k up to 20000 and k = 10^5..10^12): min margin of part (b) below 1+1.2 sqrt(k+5): %s at k = %d"
      % (mp.nstr(worst[0], 6), worst[1]))
print("largest k with 1 + 1.2 sqrt(k+5) <= 100:", max(k for k in range(0, 8000) if 1 + mp.mpf('1.2') * mp.sqrt(k + 5) <= 100))

print("== Theorem E (constant forcing) ==")
print("largest j with 1 + sqrt(j+2) <= 100:", max(j for j in range(0, 12000) if 1 + mp.sqrt(j + 2) <= 100))
speed = lambda th: (1 - th) / (th * mp.log(1 / th))
grid = [mp.mpf(1) / 2 + mp.mpf(i) / 2000 for i in range(0, 1000)]
best = max(grid, key=speed)
print("cone speed (1-theta)/(theta ln(1/theta)) over theta in [1/2,1): max at theta =", mp.nstr(best, 5),
      ", value =", mp.nstr(speed(best), 10), "= 1/ln 2 =", mp.nstr(1 / mp.log(2), 10))

print("== heuristic remarks ==")
x = mp.mpf('1.4461429')
thmin = (x ** 2 - 1) / (2 * x ** 2 - 1)
print("q_theta(x,0) >= 0 at x = 1.4461429 c requires theta >= (x^2-1)/(2x^2-1) =", mp.nstr(thmin, 6),
      "; cone speed there =", mp.nstr(speed(thmin), 6), "c")
print("min over theta in [1/2,1) of 4 theta / sqrt(1-theta) =", mp.nstr(min(4 * t / mp.sqrt(1 - t) for t in grid), 8),
      "= 2 sqrt 2 =", mp.nstr(2 * mp.sqrt(2), 8))
K = mp.mpf('0.616')
print("ML-Psi with K_Psi = 0.616 would give sup u <= 3/4 + sqrt(9/16 + K_Psi) =", mp.nstr(mp.mpf(3) / 4 + mp.sqrt(mp.mpf(9) / 16 + K), 6))
cst = mp.mpf('1.121870610837415103582')
for U in [2, 5, 10, 100]:
    print("value U = %3d needs t >= (U^2 - 3U/2)/c_* = %s and a site j >= (U-1)^2/1.44 - 5 = %s"
          % (U, mp.nstr((U ** 2 - mp.mpf(3) / 2 * U) / cst, 6), mp.nstr((U - 1) ** 2 / mp.mpf('1.44') - 5, 6)))
