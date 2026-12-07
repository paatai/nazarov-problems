"""Hostile audit: hypothesis (H6) of constructor_A.md Section 4 fails for the Hilbert transform already for n = 1.

Q = [0,1) (any dyadic cube; 1/2 is its midpoint), F = 1_[1/2-d, 1/2), v = 1_[1/2, 1/2+d).
Left side of (H6): int |HF| v = (2 log 2 / pi) d.  Right side: every P in D(Q) with <|F|>_P <v>_P != 0 contains points on
both sides of 1/2, hence P = Q, so the right side is <= C' |Q| <F>_Q <v>_Q = C' d^2.
"""
import mpmath as mp

mp.mp.dps = 30
for k in range(1, 9):
    d = mp.mpf(10) ** (-k)
    HF = lambda x: (mp.log(abs(x - (mp.mpf(1) / 2 - d))) - mp.log(abs(x - mp.mpf(1) / 2))) / mp.pi
    lhs = mp.quad(lambda x: abs(HF(x)), [mp.mpf(1) / 2, mp.mpf(1) / 2 + d])
    print("d=1e-%d: int|HF|v = %s, (2log2/pi)d = %s, ratio to d^2 = %s"
          % (k, mp.nstr(lhs, 12), mp.nstr(2 * mp.log(2) / mp.pi * d, 12), mp.nstr(lhs / d ** 2, 6)))
