# Curated by Paata Ivanisvili
# Second run of verify.py with other parameters (128 bits, tolerance 2^-34, split point Q0 = 0.11) for some d.
import ballfun, verify
from flint import ctx
ctx.prec = 128; ballfun.TOL = 2.0**-34; verify.Q0 = 0.11
L = list(range(3, 21)) + [50, 124, 125, 999]
for d in L:
    P = ballfun.Fixed(d); s, s4 = verify.side_fixed(P); assert s and (s4 or d == 3); verify.check(P, fixed3=(d == 3))
print('second run (128 bits, tolerance 2^-34, Q0 = 0.11): OK for d =', L)
