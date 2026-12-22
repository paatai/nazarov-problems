# Curated by Paata Ivanisvili
"""Lemma 4.1 by direct summation: quadrants and matched edges on the box D_{a,d}. Evidence only; no proof uses it."""
import numpy as np
hb=lambda y:np.sinc(y/8)**2
rng=np.random.default_rng(1)
def edge(a,d,kappa,y0,below,nt=14,X=40):
    L1,L2=2.**a,2.**d; al=kappa*L2/L1; k1=np.arange(-int(X*L1),int(X*L1)+1); n0=np.ceil(y0+al*k1).astype(int)
    u=(np.arange(nt)+.5)/nt*.5+.5; tot=0
    N2=int(X*L2); k2=np.arange(-N2,N2+1); w2=hb(k2/L2); w1=hb(k1/L1)
    idx=np.clip(n0+N2,0,2*N2+1)
    for s2 in (1,-1):
        for u2 in s2*u:
            e2=w2*np.exp(2j*np.pi*k2*u2/L2); cum=np.concatenate([[0],np.cumsum(e2)]); col=(cum[-1]-cum[idx]) if not below else cum[idx]
            c=w1*col
            for s1 in (1,-1):
                for u1 in s1*u: tot+=abs((c*np.exp(2j*np.pi*k1*u1/L1)).sum())
    return tot*(0.5/nt)**2/(L1*L2)
def quad(a):
    L=2.**a; k=np.arange(0,int(60*L)); w=hb(k/L); u=(np.arange(40)+.5)/40*.5+.5
    return 2*np.mean([abs((w*np.exp(2j*np.pi*k*x/L)).sum()) for x in u])*.5/L
print("quadrant: one factor",[round(quad(a),4) for a in (6,8,10)],"(claimed > 0.22 for a >= 14); product",round(quad(10)**2,4))
for a,d in ((9,6),(10,7),(11,6)):
    r=[edge(a,d,k,rng.uniform(-1,1),b) for k in (5/6,1.,6/5) for b in (False,True)]
    print("edge a,d =",a,d," min over slopes and sides %.4f, max %.4f;  claim (>= 0.049 - 13/L2) = %.4f"%(min(r),max(r),.04902-13/2**d),flush=True)
print("kappa = 3 and 1/3 (main term vanishes):",[round(edge(10,7,k,.3,False),4) for k in (3.,1/3)])
