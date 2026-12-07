"""Evidence for P2: I_lambda(F_{n-1}/F_n) versus (2/pi^3)[log^2 lam - (log^+ lam/q)^2].
Richardson-extrapolated Riemann sums (oversample 16, 32; observed error ratio ~ 2^{2.5})."""
import sys
import numpy as np
from common import I_lambda_rational, target

R = 2 ** 2.5
lam_max = int(float(sys.argv[1])) if len(sys.argv) > 1 else 3_000_000

F = [1, 1]
while F[-1] < 10 ** 8:
    F.append(F[-1] + F[-2])

print(f"{'q':>9} {'lam':>10} {'lam/q':>8} {'I':>10} {'target':>9} {'diff':>8} {'diff/log':>8}")
for n in range(9, len(F)):
    q, p = F[n], F[n - 1]
    for lam in sorted({max(2, q // 16), q - 1, 16 * q}):
        if lam > lam_max:
            continue
        i16 = I_lambda_rational(p, q, lam, 16)
        i32 = I_lambda_rational(p, q, lam, 32)
        I = i32 + (i32 - i16) / (R - 1)
        T = target(lam, q)
        print(f"{q:9d} {lam:10d} {lam / q:8.3f} {I:10.5f} {T:9.5f} {I - T:8.4f} {(I - T) / np.log(lam):8.4f}",
              flush=True)
