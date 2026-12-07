"""Paper audit 2: the test bodies of code/lemma1_check.py (same RNG order as its main()) are origin-symmetric only for the
first two; prints max_theta |rho(theta) - rho(-theta)| / max rho over 20000 random directions."""
import os
import sys

os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code"))
import lemma1_check as lc  # noqa: E402

RNG = lc.RNG
lc.random_rotation(RNG)
bodies = [("ball", lambda P: np.ones(len(P))),
          ("ellipsoid", lc.ellipsoid(np.diag([1.0, 1.7, 0.6]) @ lc.random_rotation(RNG)))]
for j, sc in enumerate([0.4, 0.4, 0.8, 0.8, 1.2, 1.2]):
    bodies.append((f"exp-poly #{j}", lc.exp_poly(3, sc, RNG)))
for j in range(4):
    bodies.append((f"union of {3 + j} balls", lc.union_balls(3 + j, RNG)))
bodies.append(("Hoelder", lc.holder_body(RNG)))
bodies.append(("bumpy", lc.spiky_body(RNG)))
P = np.random.default_rng(1).standard_normal((20000, 3))
P /= np.linalg.norm(P, axis=1, keepdims=True)
for name, rho in bodies:
    a, b = rho(P), rho(-P)
    print(f"{name:18s} asymmetry {np.max(np.abs(a - b)) / np.max(a):.3e}   min rho {a.min():.3f}  max rho {a.max():.3f}")
