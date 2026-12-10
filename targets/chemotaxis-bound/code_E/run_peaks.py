"""Evidence only: exact angular-mode sum for sup_y p_2(x, y) (code of blind reconstruction D, imported read-only).

Usage: python3 run_peaks.py GAMMA r0_1 r0_2 ...   (one thread; output to stdout)
"""
import sys
sys.path.insert(0, "../code_blind_D")
import numpy as np
import radial_modes as m

g = float(sys.argv[1])
r0s = [float(v) for v in sys.argv[2:]]
m.fourier(g, r0s)
print(f"# gamma^(1/2) log gamma = {g ** 0.5 * np.log(g):.3f}")
