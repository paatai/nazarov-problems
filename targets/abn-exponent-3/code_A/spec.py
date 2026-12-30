# Curated by Paata Ivanisvili
# all exponents a_k = log 1/(1-lam_k(P_S P_Sigma)); test of (2*): a_k-a_0 >= the same for intervals, and of tail sums
import sys, math, numpy as np, time
from flint import ctx, acb_mat, arb
from heights import prep
from ascent import norm, rnd
def spec(S,G):
    M=prep(S,G)[3]; e=M.eig(algorithm='approx'); v=sorted([x.real.mid() for x in e],key=lambda t: float(t.log().mid()) if t>0 else 1e9)
    return np.array([float(-(t.log()).mid()) if t>0 else 0. for t in v])
if __name__=='__main__':
    ctx.prec=int(sys.argv[4]) if len(sys.argv)>4 else 300
    rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); s=math.sqrt(T); J=[(-s/2,s/2)]; t0=time.time(); aJ=spec(J,J); print('T',T,'time',round(time.time()-t0,2),'a_k(J,I)',np.round(aJ[:8],3)); t0=time.time(); W=[]
    while time.time()-t0<float(sys.argv[3]):
        M=int(rng.integers(1,4)); N=int(rng.integers(1,4)); S=norm(rnd(rng,M,s),s); G=norm(rnd(rng,N,s),s); a=spec(S,G); K=min(len(a),len(aJ),int(3*T)); d=(a[:K]-a[0])-(aJ[:K]-aJ[0]); tail=np.cumsum(aJ[:K][::-1])[::-1]-np.cumsum(a[:K][::-1])[::-1]
        W.append((d.min(),int(d.argmin()),tail.min(),a[0]/aJ[0],(a[0]-a[1]),M,N,[tuple(map(float,np.round(p,3))) for p in S],[tuple(map(float,np.round(p,3))) for p in G],np.round(a[:6],2)))
    print('runs',len(W),'a0-a1 for J: %.3f'%(aJ[0]-aJ[1]),'| min (2*) %.4f'%min(w[0] for w in W),'| min tail(J)-tail(S) %.4f'%min(w[2] for w in W),'| max a0-a1: %.3f'%max(w[4] for w in W))
    for w in sorted(W,key=lambda w:w[0])[:4]: print('   (2*) %.3f at k=%d a0/aJ %.3f a0-a1 %.3f M %d N %d'%(w[0],w[1],w[3],w[4],w[5],w[6]),w[7],w[8],w[9])
