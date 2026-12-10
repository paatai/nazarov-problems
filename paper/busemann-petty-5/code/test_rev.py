"""Sanity checks of rev_tools: ellipsoids solve BP5 (n = 2.5, 3, 4, 5); cylinder section areas in R^3 against closed forms."""
import json
import numpy as np
from rev_tools import ellipse, cylinder, section_function, bp5_residual, jacobi_rule, polar_intersection, normalise

out = {}
alphas = np.linspace(0, np.pi / 2, 181)
for n in [2.5, 3, 4, 5]:
    rule = jacobi_rule(n, 300)
    for (a, b) in [(1, 1), (1, 2), (2, 0.5)]:
        res, h, A = bp5_residual(ellipse(a, b, N=8001), n, alphas, rule)
        out[f"ellipse a={a} b={b} n={n} max|res|"] = float(np.max(np.abs(res)))

# cylinder a=b=1 in R^3: A(alpha) = 1/cos(alpha) for alpha <= pi/4 (normalised by pi); A(pi/2) = 4/pi
cyl = cylinder(N=20001)
rule3 = jacobi_rule(3, 400)
al = np.array([0.0, 0.3, 0.6, np.pi / 4 - 1e-3])
A = section_function(cyl, 3, np.sin(al), rule3)
out["cylinder R^3 A(alpha<=pi/4) err"] = float(np.max(np.abs(A - 1 / np.cos(al))))
out["cylinder R^3 A(pi/2) - 4/pi"] = float(section_function(cyl, 3, np.array([1.0]), rule3)[0] - 4 / np.pi)

# T maps an ellipse to an ellipse (up to normalisation, the ball)
for n in [3, 4]:
    T = normalise(polar_intersection(ellipse(1, 2, N=4001), n, rule=jacobi_rule(n, 300)))
    out[f"T(ellipse 1x2) normalised, n={n}: max|rho-1|"] = float(np.max(np.abs(T.rho - 1)))

for k, v in out.items():
    print(f"{k}: {v:.3e}")
json.dump(out, open("test_rev.json", "w"), indent=1)
