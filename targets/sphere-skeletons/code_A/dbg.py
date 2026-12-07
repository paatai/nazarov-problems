import numpy as np, sys
from skel import *
N=int(sys.argv[1]); n=int(sys.argv[2])
rng=np.random.default_rng(1)
nf=0; namb=0
for it in range(n):
    A=random_config(N,rng)
    r=skeleton(A,np.random.default_rng(100+it))
    if r is None:
        print(it,'fail None'); nf+=1; continue
    if not r['labels_ok']:
        print(it,'labels fail', r['M'], r.get('deg')); nf+=1
    elif r['ambiguous']:
        namb+=1
print('N',N,'n',n,'fails',nf,'ambiguous',namb)
