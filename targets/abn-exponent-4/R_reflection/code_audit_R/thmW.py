# Curated by Paata Ivanisvili
# Hostile audit of n131_O: constants in Theorem W.  S = [0,1], l = beta for 0 < dist(x,[0,1]) <= D.  Then u_S(1/2) = 1/2 and
# E_{1/2} l = beta (2/pi) arccos(1/(1+2D)), so the claimed exponent is B = |Sigma|/2 + that (maximum over [0,1] checked on a grid).
# Compare (1/(pi t)) log max_x p_x(e) with B: Sigma an interval (should tend to B), Sigma two or three intervals (should stay <= B+o(1)).
import math
from wgram import WGram
def Eexit(x, D, n=4000):  # exit distribution of the Cauchy process from (0,1): (1/pi) sqrt(x(1-x)) / (sqrt(y(y-1)) |y-x|) dy, y > 1, and symmetric
    def right(x):  # y = 1+D s^2 removes the square root singularity
        h = 1. / n; tot = 0.
        for k in range(n):
            s = (k + .5) * h; y = 1 + D * s * s; tot += 2 * D * s * h / (math.sqrt(y * (y - 1)) * (y - x))
        return math.sqrt(x * (1 - x)) * tot / math.pi
    return right(x) + right(1 - x)
beta, D = .3, .5; steps = [(-.5, 0, .3), (1, 1.5, .3)]
grid = [i / 40 for i in range(1, 40)]; B = max(math.sqrt(x * (1 - x)) + beta * Eexit(x, D) for x in grid)
print(f"exit probability from 1/2 within D: quadrature {Eexit(.5, D):.6f}, formula {2 / math.pi * math.acos(1 / (1 + 2 * D)):.6f}; B = {B:.5f} (value at 1/2: {.5 + beta * Eexit(.5, D):.5f})")
for nm, Sig in (("interval", [(0, 1)]), ("[0,.9]u[.95,1.05]", [(0, '0.9'), ('0.95', '1.05')]), ("[0,.55]u[.8,1.25]", [(0, '0.55'), ('0.8', '1.25')]), ("[0,.4]u[.45,.8]u[1,1.25]", [(0, '0.4'), ('0.45', '0.8'), (1, '1.25')])):
    row = []
    for t in (6, 12, 18, 24):
        g = WGram([(0, 1)], Sig, t, steps); row.append(max(g.logpe(str(round(x, 3))) for x in (.4, .5, .6)) / (math.pi * t))
    print(f"Sigma = {nm}: (1/(pi t)) log max p_x(e) at t = 6, 12, 18, 24: " + " ".join(f"{v:.4f}" for v in row), flush=True)
