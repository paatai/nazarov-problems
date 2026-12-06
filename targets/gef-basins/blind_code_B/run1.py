import numpy as np, time
from explore import *
t=time.time()
Z = ginibre_zeros(100, 1)
L = Land(Z)
sad, mx = critical_points(L, (-5,5), (-5,5))
print('zeros in box', np.sum((abs(Z.real)<5)&(abs(Z.imag)<5)), 'saddles', len(sad), 'max', len(mx), time.time()-t)
sk = skeleton(L, R=5.0)
print('skeleton time', time.time()-t)
res, conf = analyse(L, sk, Rin=3.0)
print(len(res), 'zeros analysed')
for c in conf: print(c)
