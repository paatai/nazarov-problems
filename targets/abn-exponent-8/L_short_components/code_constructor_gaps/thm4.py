# Curated by Paata Ivanisvili
# check of Theorem 4 (N = 2, 3, gaps of T >= g): a(x) <= (l1-l2)u(x)+l2 U_{S^}(x) is not directly computable; test the consequence 2A <= l1|S|+l2|S||T|/(2g) resp. /g by exact kernels, and max level of parts off S <= l2 |S^|/2
import sys, time, math, numpy as np
from flux import klog
rng=np.random.default_rng(1); T0=time.time(); t=10.; w=[]
while time.time()-T0<60:
    N=rng.integers(2,4); L=np.sort(rng.exponential(size=N)**1.5+.03)[::-1]; L/=L.sum(); rng.shuffle(L); G=[rng.uniform(.05,1.2) for _ in range(N-1)]; x=0; T=[]
    for i in range(N): T.append((round(x,4),round(x+L[i],4))); x+=L[i]+(G[i] if i<N-1 else 0)
    M=rng.integers(1,4); K=rng.exponential(size=M)+.05; K/=K.sum(); x=0; S=[]
    for i in range(M): S.append((round(x,4),round(x+K[i],4))); x+=K[i]+rng.exponential()*.15+.01
    if S[-1][1]>1.7 or T[-1][1]>2.6: continue
    xg=np.concatenate([np.linspace(a+.02*(b-a),b-.02*(b-a),25) for a,b in S]); k,_=klog(S,T,t,xg); A=(k.max()-math.log(t))/(2*math.pi*t); l=np.sort(L)[::-1]; g=min(G); B=.5*(l[0]+l[1]/(2*g if N==2 else g)); w.append((A/B,A,B,N,g,l.round(3).tolist()))
w.sort(key=lambda z:-z[0]); print(len(w),"pairs, n = 10; largest A/bound of Theorem 4:"); [print("  %.3f  A %.3f bound %.3f N=%d g=%.2f lengths %s"%z) for z in w[:4]]
