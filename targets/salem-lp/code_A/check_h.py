"""Profile h_p(c) = (1/2pi) int_0^{2pi} (1 + 4cos^2 w + 4 c cos w)^{p/2} dw  (constructor_A, Lemma 3.1-3.2).

Checks: closed forms h_1(1) = 1/3 + 2*sqrt(3)/pi, h_1(0) = (2/pi) sqrt(5) E(k^2 = 4/5);
monotonicity in |c| (decreasing for p<2, increasing for p>2); limit ratio int_{J_delta} phi^r / int_T phi^r.
"""
import numpy as np
from mpmath import mp, quad, cos, pi, sqrt, ellipe, mpf

mp.dps = 30


def h(p, c):
    f = lambda w: (1 + 4 * cos(w) ** 2 + 4 * c * cos(w)) ** (mpf(p) / 2)
    # split at the possible zero of the integrand (only when |c| = 1) for accuracy
    return quad(f, [0, 2 * pi / 3, pi, 4 * pi / 3, 2 * pi]) / (2 * pi)


print("closed forms (p=1):")
print("  h_1(1) quad =", h(1, 1), " formula =", mpf(1) / 3 + 2 * sqrt(3) / pi)
print("  h_1(0) quad =", h(1, 0), " formula =", 2 / pi * sqrt(5) * ellipe(mpf(4) / 5))

print("\nh_p(c) table:")
cs = [0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0]
for p in [0.25, 0.5, 1.0, 1.5, 1.9, 2.0, 2.5, 3.0]:
    vals = [h(p, c) for c in cs]
    mono = all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
    mono_up = all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
    tag = "strictly decreasing" if mono else ("strictly increasing" if mono_up else "constant/other")
    print(f"  p={p}: " + " ".join(f"{float(v):.6f}" for v in vals) + f"   [{tag}]")

# limit mass ratios int_{J_delta} phi^r / int_T phi^r, phi(x) = h_p(cos(x/2)), via a fine grid in x
print("\nlimit ratios R(r) = int_{J_delta} phi_g^r / int_T phi_g^r  (J_delta centred at pi for p<2, at 0 for p>2):")
w = np.linspace(0, 2 * np.pi, 4001)[:-1]
xs = np.linspace(-np.pi, np.pi, 4001)[:-1]
cw = np.cos(w)


def phi_grid(p):
    out = np.empty_like(xs)
    for k, x in enumerate(xs):
        c = np.cos(x / 2)
        out[k] = np.mean((1 + 4 * cw ** 2 + 4 * c * cw) ** (p / 2))
    return out


for p in [0.5, 1.0, 1.5, 3.0]:
    ph = phi_grid(p)
    centre = np.pi if p < 2 else 0.0
    dist = np.abs((xs - centre + np.pi) % (2 * np.pi) - np.pi)
    for delta in [1.0, 0.5, 0.2]:
        inJ = dist <= delta / 2
        row = []
        for r in [1, 10, 100, 1000, 5000]:
            lw = r * np.log(ph / ph.max())
            wt = np.exp(lw)
            row.append(wt[inJ].sum() / wt.sum())
        print(f"  p={p} delta={delta}: " + " ".join(f"r={r}:{v:.4f}" for r, v in zip([1, 10, 100, 1000, 5000], row)))
