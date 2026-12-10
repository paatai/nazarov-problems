"""Grid-refinement check of the worst two-element case (zero base correlation), and one step further in K."""
from exp_pair_qperp2 import run

run('geometric', 0.8, 4, 20, 12, [0.05], Mfac=32)
run('geometric', 0.8, 4, 24, 12, [0.05], Mfac=16)
run('geometric', 0.8, 4, 24, 16, [0.05], Mfac=16)
