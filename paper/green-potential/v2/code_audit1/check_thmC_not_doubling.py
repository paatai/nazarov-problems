"""Paper audit 1 of v2: numerical evidence that the first weight w of Theorem C (Section 5) is not doubling.

w = w_0 + |1+t|^2/4,  w_0 = int P_rho dnu(rho),  nu([1-r,1)) = m(r) = log(e/r)^(-1/2), so dnu = m'(r) dr with r = 1-rho.
For the arcs J = {delta <= theta <= 3 delta} and 2J = {0 <= theta <= 4 delta} we compute w(2J)/w(J) and compare it
with log(e/delta).  Arc masses of P_rho are explicit:
  int_{a}^{b} P_rho(e^{i theta}) dtheta/(2 pi) = (1/pi) [arctan(((1+rho)/(1-rho)) tan(theta/2))]_a^b .
Single-threaded mpmath.  Evidence only; the proof is two lines (see the report, item R1).
"""
import mpmath as mp

mp.mp.dps = 40


def arc_P_r(r, a, b):
    k = (2 - r) / r
    return (mp.atan(k * mp.tan(b / 2)) - mp.atan(k * mp.tan(a / 2))) / mp.pi


def w0_arc(a, b, delta):
    # integrate over r = 1 - rho in (0,1], in the variable s = log(1/r): dnu = m'(r) dr = ds / (2 (1+s)^(3/2))
    f = lambda s: arc_P_r(mp.e ** (-s), a, b) / (2 * (1 + s) ** mp.mpf(1.5))
    L = mp.log(1 / delta)
    pts = [0, L / 2, L - 3, L, L + 3, 2 * L, 4 * L, mp.inf]
    pts = sorted(set([p for p in pts if p >= 0]))
    return mp.quad(f, pts)


def extra_arc(a, b):
    # |1+t|^2/4 = cos^2(theta/2)
    return mp.quad(lambda t: mp.cos(t / 2) ** 2, [a, b]) / (2 * mp.pi)


print(" delta        w(J)            w(2J)           ratio      log(e/delta)   lower bound m(delta)/(4 pi) for w0(2J)")
for e in [2, 4, 8, 16, 32, 64]:
    d = mp.mpf(10) ** (-e)
    wJ = w0_arc(d, 3 * d, d) + extra_arc(d, 3 * d)
    w2J = w0_arc(0, 4 * d, d) + extra_arc(0, 4 * d)
    lb = mp.log(mp.e / d) ** (-0.5) / (4 * mp.pi)
    print(f" 1e-{e:<3d} {mp.nstr(wJ, 8):>14} {mp.nstr(w2J, 8):>14} {mp.nstr(w2J / wJ, 6):>10} {mp.nstr(mp.log(mp.e / d), 6):>12}   {mp.nstr(lb, 6)} (w0(2J) >= lb: {w0_arc(0, 4 * d, d) >= lb})")
