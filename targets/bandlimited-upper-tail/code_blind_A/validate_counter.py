# Curated by Paata Ivanisvili
"""Validation of the component counter of checks_s2.py: single degrees l (known: N/l^2 tends to about 0.06) and grid refinement."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "checks_s2.py"), encoding="utf-8").read()
exec(src[:src.index('out("(1)')] + src[src.index("class Synth:"):src.index('out("(3)')])


def run(degrees, over, ns):
    global band
    band = lambda alpha, T: degrees
    S = Synth(0, 1, over=over)
    N = np.array([count_domains(S.sample()) - 1 for _ in range(ns)])
    L = max(degrees)
    out(f"degrees {degrees[0]}..{degrees[-1]}, grid factor {over}: mean N = {N.mean():.2f}, N/L^2 = {N.mean() / L ** 2:.4f}, sd/L = {N.std() / L:.3f}")


run([20], 8, 400)
run([30], 8, 300)
run([40], 8, 200)
run(list(range(15, 30)), 8, 300)
run(list(range(15, 30)), 14, 300)
run(list(range(0, 30)), 8, 300)
run(list(range(0, 30)), 14, 300)
