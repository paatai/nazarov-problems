"""Size of the flat discs of the function of Theorem B (Remark 5.3(iii)).  Evidence only.  Output: flat_discs.txt.

P(z) = prod_{j>=1} (1 - z/T^j)^{m_j}, m_j = floor(T^{j rho}), f = 1 + P, T = 10, rho = 1/2.  For k = 3, 4, 5 we find by
bisection the largest relative radius sigma such that max |P| < sin(pi/128) on the circle |z - T^k| = sigma T^k
(sampled at 16384 points, product truncated as in thmB_check.py), so that |arg f| < pi/128 on the disc
{|z - T^k| < sigma T^k}.  The maximum of |P| on these circles increases with sigma by the maximum principle, so the set
of admissible sigma is an interval.  For comparison, the proof of Lemma 5.2 uses discs D_k of relative radius
sigma < e^{-Gamma(T, rho)}.
"""
import math

from thmB_check import Gamma, max_log_abs_P_on_circle

LOG_EPS = math.log(math.sin(math.pi / 128))


def flat_radius(T, rho, k, npts=16384, steps=40):
    lo, hi = 1e-3, 0.95
    assert max_log_abs_P_on_circle(T, rho, k, lo, npts) < LOG_EPS < max_log_abs_P_on_circle(T, rho, k, hi, npts)
    for _ in range(steps):
        mid = 0.5 * (lo + hi)
        if max_log_abs_P_on_circle(T, rho, k, mid, npts) < LOG_EPS:
            lo = mid
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    T, rho = 10.0, 0.5
    G = Gamma(T, rho)
    lines = ["T = %g, rho = %g, Gamma = %.4f, e^-Gamma = %.4f; threshold |P| < sin(pi/128) = %.5f"
             % (T, rho, G, math.exp(-G), math.exp(LOG_EPS)),
             "%3s %6s %14s %18s" % ("k", "m_k", "flat radius", "ratio to e^-Gamma")]
    for k in [3, 4, 5]:
        sig = flat_radius(T, rho, k)
        lines.append("%3d %6d %14.4f %18.2f" % (k, math.floor(T ** (k * rho)), sig, sig / math.exp(-G)))
        print(lines[-1])
    text = "\n".join(lines)
    with open("flat_discs.txt", "w") as fh:
        fh.write(text + "\n")
