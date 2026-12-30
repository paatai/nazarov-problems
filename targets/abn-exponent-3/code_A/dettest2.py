# Curated by Paata Ivanisvili
# how exact is D(pol S) >= D(S)?  small T and strongly fragmented sets
import sys, math, numpy as np, time
from flint import ctx
from ascent import norm, rnd
from poltest import pol
from dettest import D
ctx.prec=300
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); s=math.sqrt(T); J=[(-s/2,s/2)]; DJ=D(J,J); t0=time.time(); W=[]
while time.time()-t0<float(sys.argv[3]):
    M=int(rng.integers(2,6)); N=int(rng.integers(1,4)); S=norm(rnd(rng,M,s),s); G=norm(rnd(rng,N,s),s)
    d=D(S,G); c=rng.uniform(S[0][0],S[-1][1]); S2=pol(S,c); W.append((D(S2,G)-d,d,d/DJ,c,M,N,[tuple(map(float,np.round(p,4))) for p in S],[tuple(map(float,np.round(p,4))) for p in S2],[tuple(map(float,np.round(p,4))) for p in G]))
q=np.array([w[0] for w in W]); r=np.array([w[2] for w in W]); print('T',T,'D_J %.5f'%DJ,'runs',len(W),'negative (< -1e-9):',int((q<-1e-9).sum()),'min',q.min(),'max D/DJ',r.max())
for w in sorted(W,key=lambda w:w[0])[:2]: print('   dD=%.3e D=%.5f'%(w[0],w[1]),w[3:])
