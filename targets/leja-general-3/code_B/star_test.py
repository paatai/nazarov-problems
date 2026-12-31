# Curated by Paata Ivanisvili
# P_E(z)=prod_{l in E}(z-om_l), E a proper subset of the n-th roots of unity.
# Ratio R(E) = max over the star {r om_j: 0<=r<=1} of |P_E| divided by max over unvisited roots of |P_E|.
import numpy as np, itertools, sys
n=int(sys.argv[1])
om=np.exp(2j*np.pi*np.arange(n)/n)
r=np.linspace(0,1,201)
star=np.outer(r,om)                              # r x j
L=np.log(np.abs(star[:,:,None]-om[None,None,:])+1e-300)   # r,j,l
best=(0,None)
for mask in range(0,2**(n-1)):                    # root 0 may be assumed unvisited after rotation
    E=[l+1 for l in range(n-1) if mask>>l&1]
    if not E: continue
    g=L[:,:,E].sum(axis=2)
    unv=[j for j in range(n) if j not in E]
    m=g[-1,unv].max()
    x=np.exp(g.max()-m)
    if x>best[0]+1e-12: best=(x,E,np.unravel_index(g.argmax(),g.shape))
print(n,best)
