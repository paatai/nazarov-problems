# Curated by Paata Ivanisvili
# test of (SH): th_j(x) >= E_x th_j(X_tau), x in S, exact heights (units of pi), N = 2 or 3
import sys, math, numpy as np, time
from flint import ctx
from heights import heights
from ascent import norm, rnd
import trop22 as T
ctx.prec=240
def test(S,G,n0=36,far=12.):
    ends=[e for p in S for e in p]; H=ends[-1]-ends[0]; ed=T.cells(ends,n0,far*H,1.35); x=(ed[1:]+ed[:-1])/2; K,q=T.gen(ed)
    s=np.zeros(len(x),bool)
    for l,r in S: s|=(x>l)&(x<r)
    near=np.abs(x-(ends[0]+ends[-1])/2)<2.5*H; h=np.zeros((len(x),len(G)+2)); h[near]=heights(S,G,list(map(float,x[near])))
    I=np.where(s)[0]; O=np.where(~s)[0]; P=np.linalg.solve(np.diag(q[I])-K[np.ix_(I,I)],K[np.ix_(I,O)]); u=np.linalg.solve(np.diag(q[I])-K[np.ix_(I,I)],np.ones(len(I)))
    E=P @ np.maximum(h[O],0); return x[I],h[I],E,u
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); Tt=float(sys.argv[2]); s=math.sqrt(Tt); t0=time.time(); W=[]
    while time.time()-t0<float(sys.argv[3]):
        M=int(rng.integers(2,5)); N=int(rng.integers(2,4)); S=norm(rnd(rng,M,s),s); G=norm(rnd(rng,N,s),s)
        x,h,E,u=test(S,G); k=np.argmax(h[:,0]); A=h[k,0]; d=E[:,1:-1]-h[:,1:-1]; big=h[:,1:-1]>0.6
        j=int(np.argmax(h[k,1:-1])); rest=[i for i in range(len(G)) if i!=j]
        worst=max(d[big].max() if big.any() else -9,-9); atmax=sum(E[k,1+i]-h[k,1+i] for i in rest)
        W.append((worst,atmax,A,Tt/2,s*u[k],M,N,[tuple(np.round(p,3)) for p in S],[tuple(np.round(p,3)) for p in G]))
    W.sort(key=lambda w:-w[0]); print('runs',len(W)); 
    for w in W[:4]: print('worst E-th over S: %.3f | at the max point, sum over the other j: %.3f | A %.3f T/2 %.2f |Sig|u %.3f M %d N %d'%w[:7],w[7],w[8])
    W.sort(key=lambda w:-w[1]); 
    for w in W[:3]: print('  worst at max point: %.3f | %.3f | A %.3f T/2 %.2f |Sig|u %.3f M %d N %d'%(w[1],w[0],*w[2:7]),w[7],w[8])
