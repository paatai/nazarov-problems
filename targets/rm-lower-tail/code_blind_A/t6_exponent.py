"""Evidence for T6: growth of c_R = min_{|x|<=rho} (q_beta * e)(x), e = 1_{B(0,2 rho)}/||1_{B(0,2 rho)}||_2.

q_beta(x) = (1+|x|^2)^(-beta/2). Since q_beta and the ball are radially decreasing, q_beta * 1_B is radially
decreasing, so the minimum over |x| <= rho is attained at |x| = rho. The value there is computed by integrating
q_beta over spheres of radius t around x = rho*e_1 intersected with B(0, 2 rho).

Prediction (section 6): c_R ~ rho^(m/2 - beta) for m/2 < beta < m, c_R ~ rho^(-m/2) log(rho) for beta = m,
and c_R ~ rho^(-m/2) for beta > m (q in L^1), the last being the regime of T1/T5 where {N = 0} costs e^{-c R^m}.
"""
import math

from scipy.integrate import quad


def sphere_part(m, t, rho):
    """(m-1)-measure of {y : |y - rho e_1| = t, |y| < 2 rho}."""
    if t <= rho:
        return 2 * math.pi * t if m == 2 else 4 * math.pi * t * t
    if t >= 3 * rho:
        return 0.0
    c = (3 * rho * rho - t * t) / (2 * rho * t)
    if m == 2:
        return 2 * t * (math.pi - math.acos(c))
    return 2 * math.pi * t * t * (1 + c)


def c_min(m, beta, rho):
    f = lambda t: (1 + t * t) ** (-beta / 2) * sphere_part(m, t, rho)
    pts = [0, 1, rho, 3 * rho]
    total = sum(quad(f, a, b, limit=400)[0] for a, b in zip(pts[:-1], pts[1:]))
    vol = math.pi * (2 * rho) ** 2 if m == 2 else 4 / 3 * math.pi * (2 * rho) ** 3
    return total / math.sqrt(vol)


def main():
    rhos = [10 * 2 ** k for k in range(8)]
    cases = [(2, 1.25), (2, 1.5), (2, 1.75), (2, 2.0), (2, 3.0),
             (3, 1.75), (3, 2.25), (3, 2.75), (3, 3.0), (3, 4.0)]
    for m, beta in cases:
        if beta < m:
            pred = f"slope -> m/2 - beta = {m / 2 - beta:+.3f}"
        elif beta == m:
            pred = "c * rho^(m/2) / log(rho) -> const"
        else:
            pred = f"slope -> -m/2 = {-m / 2:+.3f}"
        print(f"m={m} beta={beta}: {pred}")
        prev = None
        for rho in rhos:
            c = c_min(m, beta, rho)
            line = f"  rho={rho:6d}  c_R={c:.6e}"
            if prev is not None:
                line += f"  local slope={math.log(c / prev[1]) / math.log(rho / prev[0]):+.4f}"
            if beta == m:
                line += f"  c*rho^(m/2)/log(rho)={c * rho ** (m / 2) / math.log(rho):.4f}"
            print(line)
            prev = (rho, c)


if __name__ == "__main__":
    main()
