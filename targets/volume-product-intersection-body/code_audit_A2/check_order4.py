"""Is c = (3/(n+1))^2 itself admissible near the ball?  phi = t P_4 + t^2 (w2 P_2 + w6 P_6 + w8 P_8) with fixed w: quotient D(IK)/D(K) = (3/(n+1))^2 + beta t^2 + O(t^3)."""
from zonal import Zonal
W = {3: (0.5, -2.7, 0.6), 4: (0.9, -2.5, 0.4), 5: (1.1, -2.5, 0.2), 6: (1.0, -2.6, 0.0), 8: (0.0, -2.8, -0.3)}
for n, w in W.items():
    Z = Zonal(n, 200); m2 = (3 / (n + 1)) ** 2
    out = []
    for t in (0.04, 0.02, 0.01, 0.005):
        c = {4: t, 2: t * t * w[0], 6: t * t * w[1], 8: t * t * w[2]}
        a, b = Z.both(c)
        out.append(f"t={t}: D(K)={a:.2e} quotient {b/a:.7f} beta={(b/a-m2)/t**2:+.4f} (convexity {Z.convex(c):.2f})")
    print(f"n={n} (3/(n+1))^2={m2:.7f}\n   " + "\n   ".join(out))
