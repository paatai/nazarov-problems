"""Hostile check of the example in constructor_A.md §8 ("log-spikes with h_j = 1, L_j = j^2 have
ess sup_{J_j} Omega_eps ≍ 2^j").

Log-spike of Proposition B: Omega_j(x) = H_j psi_L(|x - x_j| / l_j), psi_L(r) = min(1, log_+(1/r) / L),
H_j = 2^j h_j, l_j = 2^j / 4.  The peak of Omega_eps = P_eps * Omega_j is at x_j (psi_L is radially decreasing), and
Omega_eps(x_j) / 2^j = 2 h_j * int_0^inf P_eps(t) psi_L(t / l_j) dt.
Also prints the series sum h_j/L_j (L(Omega) bound) and sum h_j^2/L_j (energy bound) up to J.
"""
import numpy as np
from scipy.integrate import quad


def peak_ratio(j, h, L, eps=1.0):
    """2 h int_0^l P_eps(t) psi_L(t/l) dt, computed in the variable u = log t (no underflow of r = l e^{-L})."""
    logl = j * np.log(2.0) - np.log(4.0)
    logr = logl - L
    # flat part [0, r]: P_eps-mass = (1/pi) arctan(r/eps)
    flat = np.arctan(np.exp(logr) / eps) / np.pi if logr < 700 else 0.5
    # log part [r, l]: integrand P_eps(e^u) * (logl - u)/L * e^u du
    f = lambda u: eps / (np.pi * (np.exp(2 * u) + eps * eps)) * np.exp(u) * (logl - u) / L
    lo = max(logr, np.log(eps) - 60.0)
    pts = [p for p in (np.log(eps) - 5, np.log(eps), np.log(eps) + 5) if lo < p < logl]
    val, _ = quad(f, lo, logl, points=pts or None, limit=400)
    return 2.0 * h * (flat + val)


lines = []
for name, hfun, Lfun, js in [
    ("constructor: h_j = 1, L_j = j^2", lambda j: 1.0, lambda j: j * j, range(8, 41, 4)),
    ("fix: h_j = 1, L_j = j/2 (use only sparse j = 2^m)", lambda j: 1.0, lambda j: j / 2.0, [8, 16, 32, 64]),
]:
    lines.append(name)
    lines.append("   j   Omega_eps(x_j)/2^j   (ln 2)/(j h_j^-1 L_j/j)   ")
    for j in js:
        h, L = hfun(j), Lfun(j)
        lines.append(f"{j:4d}   {peak_ratio(j, h, L):.6f}        heuristic H/L*log(l/eps)/2^j = {h*(j*np.log(2)-np.log(4))/L:.6f}")
    lines.append("")

J = 10 ** 6
jj = np.arange(1, J + 1, dtype=float)
lines.append(f"h_j=1, L_j=j^2: sum_j<=1e6 h_j/L_j = {np.sum(1/jj**2):.4f}, sum h_j^2/L_j = {np.sum(1/jj**2):.4f} (both converge)")
m = np.arange(3, 40, dtype=float)
lines.append(f"h_j=1, L_j=j/2, j=2^m: sum h_j/L_j = {np.sum(2/2**m):.4f}, sum h_j^2/L_j = {np.sum(2/2**m):.4f} (both converge)")
lines.append("h_j=1, L_j=j/2, all j: sum h_j^2/L_j = sum 2/j diverges (so sparsity is needed)")
out = "\n".join(lines)
print(out)
open(__file__.replace(".py", ".txt"), "w").write(out + "\n")
