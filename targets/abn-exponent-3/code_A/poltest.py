# Curated by Paata Ivanisvili
# does polarization (two-point symmetrization) of S, Sigma fixed, increase log 1/delta(S,Sigma)?
import sys, math, numpy as np, time
from hp import solve, ctx
from ascent import norm, rnd
ctx.prec=200
def pol(S,c):
    pts=sorted(set([e for p in S for e in p]+[2*c-e for p in S for e in p]+[c])); ins=lambda x: any(l<x<r for l,r in S); R=[]
    for a,b in zip(pts[:-1],pts[1:]):
        m=(a+b)/2; u,v=ins(m),ins(2*c-m); k=(u or v) if m<c else (u and v)
        if k:
            if R and abs(R[-1][1]-a)<1e-12: R[-1][1]=b
            else: R.append([a,b])
    return [(l,r) for l,r in R if r-l>1e-9]
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); s=math.sqrt(T); t0=time.time(); W=[]
    while time.time()-t0<float(sys.argv[3]):
        M=int(rng.integers(2,5)); N=int(rng.integers(2,4)); S=norm(rnd(rng,M,s),s); G=norm(rnd(rng,N,s),s)
        c=rng.uniform(S[0][0],S[-1][1]); S2=pol(S,c); L=solve(S,G)[0]; L2=solve(S2,G)[0]
        W.append((L2-L,L,L2,c,M,N,[tuple(map(float,np.round(p,3))) for p in S],[tuple(map(float,np.round(p,3))) for p in S2],[tuple(map(float,np.round(p,3))) for p in G]))
    W.sort(key=lambda w:w[0]); d=np.array([w[0] for w in W]); print('T',T,'pi T',math.pi*T,'runs',len(W),'min %.3f'%d[0],'share<0: %.3f'%np.mean(d<-1e-6),'quantiles',np.round(np.quantile(d,[.01,.05,.25,.5,.75]),3))
    for w in W[:4]: print('  dL %.3f L %.3f -> %.3f c %.3f M %d N %d'%w[:6],w[6],w[7],w[8])
