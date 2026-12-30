# Curated by Paata Ivanisvili
# test of the pointwise inequality (PW): th_0(x) <= |Sigma| u_S(x) + O(log T) on S (units of pi), exact heights
import sys, math, numpy as np, time
from flint import ctx
from ascent import norm, rnd
from shtest import test
ctx.prec=240
rng=np.random.default_rng(int(sys.argv[1])); Tt=float(sys.argv[2]); s=math.sqrt(Tt); t0=time.time(); W=[]
while time.time()-t0<float(sys.argv[3]):
    M=int(rng.integers(1,5)); N=int(rng.integers(1,4)); S=norm(rnd(rng,M,s),s); G=norm(rnd(rng,N,s),s)
    try: x,h,E,u=test(S,G)
    except Exception as e: continue
    ex=h[:,0]-s*u; k=int(np.argmax(ex)); mj=h[:,1:-1].max(1)-s*u; k2=int(np.argmax(mj))
    W.append((ex[k],h[k,0],s*u[k],x[k],mj[k2],h[:,0].max(),M,N,[tuple(np.round(p,3)) for p in S],[tuple(np.round(p,3)) for p in G]))
W.sort(key=lambda w:-w[0]); print('T',Tt,'runs',len(W),'median excess %.3f'%np.median([w[0] for w in W]))
for w in W[:5]: print('max_x th_0-|Sig|u = %.3f (th_0 %.3f, |Sig|u %.3f at x=%.3f) | max_x max_j th_j-|Sig|u = %.3f | A %.3f | M %d N %d'%w[:8],w[8],w[9])
W.sort(key=lambda w:-w[4]); w=W[0]; print('worst for th_j: %.3f'%w[4],w[6:])
