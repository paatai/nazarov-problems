"""R6(b) jet identities on the 40-digit R8 solutions (Chebyshev coefficients from r8_hp_features.py):
psi(1) = psi(0)^2, psi'(1) = -psi(0) psi'(0), psi''(1) = 3/4 psi(0) psi''(0) + 3/8 psi'(0)^2, and the general
a'_j = (j+1) sum_{k+l=j} b_k b_l a_k a_l for j <= 6."""
import mpmath as mp
from math import comb

mp.mp.dps = 40


def derivs_at(c, x, m):
    """d^i/dt^i of sum c_j T_j(2t-1) at x = 2t-1 = +-1, i = 0..m (exact formula for T_j^{(i)}(+-1))."""
    out = []
    for i in range(m + 1):
        s = mp.mpf(0)
        for j, cj in enumerate(c):
            if j < i:
                continue
            # T_j^{(i)}(1) = prod_{r=0}^{i-1} (j^2 - r^2) / (2r+1); T_j^{(i)}(-1) = (-1)^{j+i} T_j^{(i)}(1)
            v = mp.mpf(1)
            for r in range(i):
                v *= mp.mpf(j * j - r * r) / (2 * r + 1)
            s += cj * (v if x > 0 else (-1) ** (j + i) * v)
        out.append(s * mp.mpf(2) ** i)
    return out


b = [mp.mpf(comb(2 * k, k)) / (k + 1) / mp.mpf(4) ** k for k in range(10)]
for k in (2, 3, 1):
    c = [mp.mpf(l.strip()) for l in open(f"r8_hp_sol{k}_cheb.txt") if not l.startswith("#")]
    J = 6
    d0, d1 = derivs_at(c, -1, J), derivs_at(c, 1, J)
    a = [d0[i] / mp.factorial(i) for i in range(J + 1)]
    ap = [(-1) ** i * d1[i] / mp.factorial(i) for i in range(J + 1)]
    print(f"solution #{k}: psi(0) = {mp.nstr(d0[0], 16)}, psi'(0) = {mp.nstr(d0[1], 12)}, psi''(0) = {mp.nstr(d0[2], 12)}")
    print(f"   psi(1) - psi(0)^2 = {mp.nstr(d1[0] - d0[0] ** 2, 3)}")
    print(f"   psi'(1) + psi(0) psi'(0) = {mp.nstr(d1[1] + d0[0] * d0[1], 3)}")
    print(f"   psi''(1) - (3/4 psi(0) psi''(0) + 3/8 psi'(0)^2) = "
          f"{mp.nstr(d1[2] - (mp.mpf(3) / 4 * d0[0] * d0[2] + mp.mpf(3) / 8 * d0[1] ** 2), 3)}")
    errs = [abs(ap[j] - (j + 1) * sum(b[i] * b[j - i] * a[i] * a[j - i] for i in range(j + 1))) / max(1, abs(ap[j]))
            for j in range(J + 1)]
    print(f"   max_j<=6 relative error of a'_j = (j+1) sum b_k b_l a_k a_l: {mp.nstr(max(errs), 3)}")
