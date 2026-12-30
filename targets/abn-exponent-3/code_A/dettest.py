# Curated by Paata Ivanisvili
# test of (1) D(S,Sigma) <= D(J,I) and (2) D(S,Sigma) >= a_0^2/8, where D = -log det(1-P_S P_Sigma), a_0 = log 1/delta
import sys, math, numpy as np, time
from flint import ctx
from hp import solve
from heights import prep
from ascent import norm, rnd
from poltest import pol
def D(S,G): return float(-(prep(S,G)[3].det().real.log()).mid())
if __name__=='__main__':
    ctx.prec=400
    rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); s=math.sqrt(T); J=[(-s/2,s/2)]; DJ=D(J,J); aJ=solve(J,J)[0]; t0=time.time(); W=[]
    print('T',T,'interval: D %.3f pi^2T^2/8 %.3f a0 %.3f 8D/a0^2 %.4f'%(DJ,math.pi**2*T*T/8,aJ,8*DJ/aJ**2))
    while time.time()-t0<float(sys.argv[3]):
        M=int(rng.integers(1,4)); N=int(rng.integers(1,4)); S=norm(rnd(rng,M,s),s); G=norm(rnd(rng,N,s),s)
        d=D(S,G); a=solve(S,G)[0]; c=rng.uniform(S[0][0],S[-1][1]); dp=D(pol(S,c),G)
        W.append((8*d/a**2,d/DJ,dp-d,a/aJ,M,N,[tuple(map(float,np.round(p,3))) for p in S],[tuple(map(float,np.round(p,3))) for p in G]))
    R=np.array([w[:4] for w in W]); print('runs',len(W),'| min 8D/a0^2 %.4f | max D/D_J %.4f | min D(pol)-D %.4f'%(R[:,0].min(),R[:,1].max(),R[:,2].min()))
    for w in sorted(W,key=lambda w:w[0])[:3]: print('  smallest 8D/a0^2: %.4f D/DJ %.3f a0/aJ %.3f'%(w[0],w[1],w[3]),w[4:])
    for w in sorted(W,key=lambda w:w[2])[:2]: print('  smallest D(pol)-D: %.4f D/DJ %.3f'%(w[2],w[1]),w[4:])
