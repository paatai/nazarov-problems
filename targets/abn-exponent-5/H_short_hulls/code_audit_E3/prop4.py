# Curated by Paata Ivanisvili : test of Proposition 4 with real failing sets: for (M,H) outside of the list failing T exist; maximize Gamma(J)-eta-Phi(mu(J)) over failing T and windows J
import ctypes,numpy as np,bisect,sys
from center import Tab
D=ctypes.c_double; so=ctypes.CDLL('./their/lib3all.so').lva
def lv(L,G):
    n=len(L); w=(D*4)(); so(n,(D*n)(*L),(D*max(1,n-1))(*G),w); return [w[i] for i in range(n)]
def ana(L,G,M,H,tab):
    n=len(L); w=lv(L,G); lam=M/H; HT=1+sum(G); eta=HT-1/M; fail=max(w)-1/H; ex=-9
    for i in range(n):
        for j in range(i,n):
            mu=sum(L[:i])+sum(L[j+1:]); Ga=sum(G[:i])+sum(G[j:]) ; om=max([w[k] for k in range(n) if k<i or k>j] or [0.]); fail=min(fail,om-lam*(Ga-eta+mu))
            if mu<=tab.mu[-1] and mu>0: k=bisect.bisect_left(tab.mu,mu); ex=max(ex,(Ga-eta)/tab.Ph[k]-1)
            if mu==0: ex=max(ex,-1)
    return fail,ex
rng=np.random.default_rng(7)
for M,H,t in ((.95,1.2,'T_87_110.txt'),(.9,1.3,'t8182a.txt'),(.88,1.3,'T_81_120.txt'),(.85,1.5,'T_72_130.txt')):
    tab=Tab(''+t); 
    if tab.lam>M/H: print('table not allowed',M,H,tab.lam); continue
    best=-9;arg=None;nf=0
    for n in (2,3,4):
        for rs in range(14):
            P=lambda x:(lambda L:(L/L.sum(),np.exp(x[n:])))(np.exp(x[:n]-x[:n].max())); obj=lambda x:(lambda f,e:(e if f>0 else -5+min(0,f)*10) )(*ana(*P(x),M,H,tab)); x=max((np.concatenate([rng.normal(0,2,n),rng.normal(-3,1.5,n-1)]) for _ in range(12)),key=obj); c=obj(x); s=.7
            for it in range(1500):
                y=x+rng.normal(0,s,len(x))*(rng.random(len(x))<.6); v=obj(y); 
                if v>c: x,c=y,v; s*=1.2
                else: s=max(s*.985,1e-3)
            nf+=c>-5
            if c>best: best=c;arg=[np.round(z,4).tolist() for z in P(x)]
    print('(M,H)=(%.2f,%.2f), table lambda0=%.4f: failing sets found in %d of 42 runs; largest (Gamma(J)-eta)/Phi(mu(J)) = %.4f (Prop. 4: <=1) at'%(M,H,tab.lam,nf,best+1),arg,flush=True)
