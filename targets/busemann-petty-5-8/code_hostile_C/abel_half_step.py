"""Odd n (constructor C, section 5): the half-order Abel integral I^(1/2) psi(t) = int_0^t (t - tau)^(-1/2) psi(tau) d tau is not
variation diminishing, even on (0,1).  Example: psi = 1 on (0,a), -c on (a,b), 0 on (b,1), one sign change; closed form
  I(t) = 2[sqrt(t) - sqrt((t-a)_+)] - 2c[sqrt((t-a)_+) - sqrt((t-b)_+)].
Run: python3 abel_half_step.py   (writes abel_half_step.txt next to this file)
"""
import os
import mpmath as mp

mp.mp.dps = 40
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "abel_half_step.txt")


def pos_sqrt(x):
    return mp.sqrt(x) if x > 0 else mp.mpf(0)


def I(t, a, b, c):
    return 2 * (pos_sqrt(t) - pos_sqrt(t - a)) - 2 * c * (pos_sqrt(t - a) - pos_sqrt(t - b))


def changes(vals):
    nz = [v for v in vals if v != 0]
    return sum(1 for i in range(1, len(nz)) if (nz[i] > 0) != (nz[i - 1] > 0))


lines = []
for (a, b, c) in [("1/3", "2/3", "7/10"), ("1/2", "3/4", "9/10"), ("1/4", "1/2", "3/5")]:
    A, B, Cc = (mp.mpf(mp.fraction(*map(int, x.split("/")))) for x in (a, b, c))
    ts = [mp.mpf(i) / 4000 for i in range(1, 4000)]
    vals = [I(t, A, B, Cc) for t in ts]
    t0 = mp.mpf("0.9")
    quad_check = mp.quad(lambda tau: (t0 - tau) ** mp.mpf(-0.5) * (1 if tau < A else (-Cc if tau < B else 0)), [0, A, B, t0])
    lines.append(f"a={a}, b={b}, c={c}: S^-(psi)=1, S^-_(0,1)(I^(1/2) psi) = {changes(vals)}; "
                 f"I(0.9) closed form {mp.nstr(I(t0, A, B, Cc), 12)}, quadrature {mp.nstr(quad_check, 12)}; "
                 f"I(b) = {mp.nstr(I(B, A, B, Cc), 8)}")
open(OUT, "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
