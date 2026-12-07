"""Recompute L~ (zero-split quadrature) for the cases in the stored direct_*.txt files; L is taken from the files.
Also checks the tabulated G(R) and the new Ltilde against an independent evaluation."""
import re
import numpy as np
from scipy.special import j1, jn_zeros
from direct import Ltilde, j1_zeros_r
from rot_direct import G_table, G_eval

z = jn_zeros(1, 2000) / (2 * np.pi)
print("zeros check (Newton vs scipy, first 2000):", np.abs(j1_zeros_r(z[-1] + 0.1)[:2000] - z).max())
xg, wg = np.polynomial.legendre.leggauss(40)


def G_exact(R):
    br = np.concatenate([[0.0], z[z < R], [R]])
    s = 0.0
    for a, b in zip(br[:-1], br[1:]):
        r = 0.5 * (b - a) * xg + 0.5 * (b + a)
        s += 0.5 * (b - a) * np.sum(wg * np.abs(j1(2 * np.pi * r)))
    return s


edges, cum = G_table(900.0)
for R in (5.0, 50.0, 500.0, 900.0):
    print(f"G check R={R}: rel.diff {G_eval(np.array([R]), edges, cum)[0] / G_exact(R) - 1:+.1e}")

# disc: L~ = 2 pi G(lambda/2 ... ) is not closed form (square Q); compare Ltilde(A,A) with an angular quadrature of G
for A in (25.37, 200.37):
    Rm = 0.5 * np.hypot(A, A)
    e2, c2 = G_table(Rm)
    th = (np.arange(4000) + 0.5) * (np.pi / 4) / 4000
    rho = 0.5 * A / np.cos(th)
    alt = 8 * np.mean(G_eval(rho, e2, c2)) * (np.pi / 4)
    print(f"disc A={A}: Ltilde={Ltilde(A, A):.6f}  angular={alt:.6f}")

pat = re.compile(r"a/b=\s*(\d+) lam=B=\s*([\d.]+) A=\s*([\d.]+)\s+L=\s*([\d.]+)\s+Lt=\s*([\d.]+)\s+L/Lt=\s*([\d.]+).*over=(\d+)")
for f in ("direct_over8.txt", "direct_over4.txt", "direct_big.txt", "direct_disc.txt"):
    print("==", f)
    for line in open(f):
        m = pat.search(line)
        if not m:
            continue
        ratio, B, A, L, Lt_old = int(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5))
        Lt = Ltilde(A, B)
        print(f"a/b={ratio:4d} lam={B:8.2f}  L={L:9.4f}  Lt_old={Lt_old:9.4f}  Lt={Lt:9.4f} ({Lt / Lt_old - 1:+.2e})  "
              f"L/Lt={L / Lt:7.4f}  L/sqrt(lam)={L / np.sqrt(B):7.4f}  Lt/sqrt(lam)={Lt / np.sqrt(B):7.4f}  over={m.group(7)}",
              flush=True)
