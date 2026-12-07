import numpy as np, sys
from skel import *
N=int(sys.argv[1]); n=int(sys.argv[2]); seed=int(sys.argv[3])
for it in range(n):
    rng=np.random.default_rng([seed,it])
    A=random_config(N,rng)
    st=rng.bit_generator.state
    X3,kinds,rps,ok=critical_points(A,rng)
    if not ok:
        print(it,'CRIT FAIL'); continue
    rng.bit_generator.state=st
    r=skeleton(A,rng)
    if r is None: print(it,'TRACE FAIL', (kinds==1).sum(), (kinds==-1).sum()); continue
    if not r['labels_ok']: print(it,'LABEL FAIL', r['M'], r['deg'])
