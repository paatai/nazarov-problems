# Curated by Paata Ivanisvili
# is Lambda th_j >= 0 on S pointwise? prints Lambda th_j / sigma_j on S (units: Lambda u_S = 1)
import sys, math, numpy as np
from flint import ctx
from heights import heights
from ascent import norm, rnd
import trop22 as T
ctx.prec=300
def run(S,G,n0=70):
    ends=[e for p in S for e in p]; H=ends[-1]-ends[0]; ed=T.cells(ends,n0,12*H,1.3); x=(ed[1:]+ed[:-1])/2; K,q=T.gen(ed)
    near=np.abs(x-(ends[0]+ends[-1])/2)<2.5*H; h=np.zeros((len(x),len(G)+2)); h[near]=heights(S,G,list(map(float,x[near]))); s=np.zeros(len(x),bool)
    for l,r in S: s|=(x>l)&(x<r)
    L=q[:,None]*h-K @ h; return x,s,h,L
if __name__=='__main__':
    Tt=float(sys.argv[2]); s=math.sqrt(Tt); rng=np.random.default_rng(int(sys.argv[1])); M,N=int(sys.argv[3]),int(sys.argv[4])
    S=norm(rnd(rng,M,s),s); G=norm(rnd(rng,N,s),s); x,on,h,L=run(S,G); print('S',[tuple(np.round(p,3)) for p in S],'G',[tuple(np.round(p,3)) for p in G],'sigma',[round(float(r-l),3) for l,r in G])
    for i in np.where(on)[0][::3]: print(round(x[i],3),'th',np.round(h[i],3),'Lam',np.round(L[i],2))
