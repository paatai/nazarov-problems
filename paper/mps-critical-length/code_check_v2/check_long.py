import sys; sys.path.insert(0,'code_check')
from check_Tk import *
rng=np.random.default_rng(5)
for s in (4,7,10):
    for mode in ('half','random'): run(mode,s,7,(8,9),rng,iters=8)
