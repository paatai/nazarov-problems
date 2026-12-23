"""Two small checks quoted in Sections 6.1 and 6.4 of blind_reconstruction_B.md (evidence only).  Uses the functions of tests.py:
(1) the last example of part (B), level by level, against the square alone;
(2) a square with a row of single points on its left side: the tree sum of Lemma 1 gets smaller, the norm does not."""
import re,numpy as np
from math import log
src=open('tests.py').read()
pre=src[:src.index("print('(A) ratio")]; exec(pre)
# run part (A) silently, so that the random numbers are the same as in tests.py
body=src[src.index("print('(A) ratio"):src.index("print('(B) superlevel")].replace('print(','(lambda *a,**k:None)(')
exec(body)
for N in (256,1023.9):
    k=np.arange(0,int(N)+1)/N; X=dust(k[:,None],k[None,:]); L2=log(N)**2
    print('dust N=',N,[(u,int((X>u).sum()),round(norm(X>u)/L2,3)) for u in (0.0005,0.001,0.002,0.004,0.02,0.1)])
    q=np.zeros((int(N)+1,)*2,bool); m=int(0.2*N); q[:m,:m]=True
    print('   square of side 0.2N alone:',round(norm(q)/L2,3),' (4/pi^2)^2 =',round((4/np.pi**2)**2,3))
# exceptional level example: square plus one row of single points on the left
for N in (200,1000):
    for l in (0.25,0.05):
        s=int(l*N); S=np.zeros((s+N,N),bool); S[s:,:]=True; S[:s,1]=True
        print('square + row: N=',N,'l=',l,'tree/log^2N',round(tree(S)/log(N)**2,3),'norm/log^2N',round(norm(S)/log(N)**2,3))
