# Curated by Paata Ivanisvili
# Further null sums C_a+C_b with b=a^2, a=1/theta, found by code_L/scan.py: own exact count (own_counts.count) of N_n and
# rational bounds for theta. Condition for measure zero: N_n < theta^{2n}. Outside Solomyak's range: theta^2 < 7.
from math import log
from own_counts import count, theta_bounds
for P in ([1, 1, -2, -2, 1], [-1, -1, -1, -2, 1], [-1, -3, -3, -1, 1], [-2, -1, -1, -2, 1]):
    lo, hi = theta_bounds(P)
    out = []
    for n in range(1, 8):
        N = count(P, 1, 2, n)[0]; out.append(N)
        if N < lo ** (2 * n): break
    print(f"P={P} (from degree 0 up) theta={float(lo):.6f} a={1/float(lo):.6f} d_a+d_b={1.5*log(2)/log(float(lo)):.5f} theta^2<7: {hi**2 < 7}; N_n={out}; first n with N_n<theta^(2n): {n if N < lo**(2*n) else None}; N_n r^n={N/float(lo)**(2*n):.4f}")
