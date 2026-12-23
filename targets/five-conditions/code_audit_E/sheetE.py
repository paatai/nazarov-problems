# Curated by Paata Ivanisvili
# The example that is on the sheet N005 now: v=1, w=1+2^n on [n,n+2^-n), n=1,2,..., w=1 elsewhere, a=<w>^(-1/2); brute force on [0,8), three forms of the testing conditions
import numpy as np
from exE import consts, show
D=7; N=8*2**D; w=np.ones(N)
for n in range(1,8): w[n*2**D:n*2**D+2**(D-n)]=1+2.0**n
show('sheet, blocks n=1..7',consts(np.ones(N),w,lambda l,i,V,W: W**-0.5,D+3)); print('expected: (2w) >= n/4 for n=7 in the normalisation with 1/2, i.e. >= 1.75')
