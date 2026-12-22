import numpy as np, itertools, sys
from scan_multi import run
s,d=float(sys.argv[1]),float(sys.argv[2])
cand=[2.1,2.25,2.5,2.75,2.9,3.25,3.5,3.75,4.25,4.5,4.75,5.25,5.5,5.75,6.25,6.5,7.5,8.5]
res=[]
for pr in itertools.combinations(cand,2):
    try: r=run(s,d,list(pr))
    except Exception as e: continue
    if r is not None: res.append((r[0],pr))
res.sort(reverse=True)
for m,pr in res[:8]: print('%.3g'%m,pr)
