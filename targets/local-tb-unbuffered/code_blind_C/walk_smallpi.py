# s close to 2 needs pi very small: exact sup over all reachable starting states, N increasing.
from walk_exact import table
for s,nu in ((1.8,20),(1.8,26),(1.9,50),(1.95,100)):
    print('s=%.2f nu=%d: '%(s,nu)+'  '.join('N=%d: %.4g'%(N,table(N,nu,s)[0]) for N in (60,120,240,480)),flush=True)
