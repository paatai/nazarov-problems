# Curated by Paata Ivanisvili
# Level 2 check 4 (see section 10 of n131_E2_blind_reconstruction.md)
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from k7 import *
lo=9; zmin=9; worstR1=9
D=np.linspace(.1,6,5901)
for k in np.linspace(.05,.25,41):
    for r in 10**np.linspace(-7,1.1,82):
        q=min(.5,r*k); n=nval(q,k); H=HN(q,k); B=1+k
        for d in np.linspace(0,k/B,41)[1:]:
            z=max(H,q+(1-q)*d)/n-1; f=np.where(D<z,(z-D)*a(D-.1),0); i=f.argmax(); lo=min(lo,D[i]); zmin=min(zmin,z); worstR1=min(worstR1,2*n/B*f[D>=.2].max()/d)
print('k in [1/20,1/4]: smallest optimal D =',lo,' smallest z =',zmin,' min R1/d with D>=1/5 only =',worstR1)
