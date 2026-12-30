# Curated by Paata Ivanisvili
# where are the negative rates for the cross? compare with the negative entries of the discretised trace kernel A_0 itself (eps = 0)
import numpy as np
from strategy_graph3 import generator
segs=[(0,1),(0,1j),(0,-1),(0,-1j)]; V=[0,1,1j,-1,-1j]
import strategy_graph3 as s
for m in (16,32):
    for eps in (0.0,0.08):
        # generator without removal: recompute minimum over pairs, separately for opposite rays and for the others
        mid,E,Q,neg,sm,d=generator(segs,V,m,eps,5.,5.)
        print('m=%d eps=%.2f: min rate %.3f, sum of negative rates %.2f'%(m,eps,neg,sm))
