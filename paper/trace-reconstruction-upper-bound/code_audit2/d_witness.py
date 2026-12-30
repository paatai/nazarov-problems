# Curated by Paata Ivanisvili
# N203 paper audit 2: (1) Lemma 3.2 attacked: cheapest pair (g,h) without a witness; (2) the remark in Section 8.1: R depending on |lambda|; (3) Lemma 3.1 on a grid.
import numpy as np

rho=lambda v:1/np.pi/(1+v*v); kap=lambda r:1-4/np.pi*np.arctan(np.exp(-np.pi/np.maximum(r,1e-9)))
# (3)
w=0; sm=0
for r in (.05,.3,1.,2.12,3.7):
    def m(v):
        v=np.asarray(v,float); j=np.arange(200000//max(1,int(1/r)) if r<1 else 200000)[:120000]; sg=(-1.)**j; out=[]
        for x in v: out.append((sg*rho(x+j*r)).sum() if x>=r/2 else (sg*rho(x-(j+1)*r)).sum())
        return np.array(out)
    v=np.linspace(-6,6,241); d=rho(v)-m(v)-m(v+r); w=max(w,-d.min()); sm=max(sm,-m(v).min())
print("Lemma 3.1: largest violation of m(v)+m(v+r)<=rho(v): %.1e, of m>=0: %.1e (truncated series)"%(w,sm))
# (1) for a fixed G the set of forbidden values is a union of two half planes; the convex cost is a min over the choice at every lambda, solved exactly by sorting
def cheapest(c,th,Lam,kfix=None,n=4001,pair=0.71,total=1.0):
    lam=np.linspace(-Lam,Lam,n); dm=rho(lam-th)*(lam[1]-lam[0]); dm[[0,-1]]/=2; best=9
    for G in np.linspace(0,total,401):
        R=2*G/(pair if kfix else kap(abs(lam)))*np.ones(n); gain=2*np.maximum(c-R,0); o=np.argsort(-gain); cum=np.cumsum(dm[o])*c
        keep=cum>G                       # lambda's where g=c is not affordable any more
        best=min(best,G+(gain[o]*dm[o])[keep].sum())
    return best
print("Lemma 3.2 (one R, 0.71, |lambda|<=2.12): cheapest adversary for c=2.895: %.4f (needs > 1.002) at theta=2.0023; theta=0: %.4f"%(cheapest(2.895,2.0023,2.12,True),cheapest(2.895,0.,2.12,True)))
def cstar(th,Lam,kf,pair=.7155):
    lo,hi=2.,3.5
    for _ in range(30):
        mid=(lo+hi)/2
        if cheapest(mid,th,Lam,kf,pair=pair)>1: hi=mid
        else: lo=mid
    return hi
c1=cstar(2.,2.12,True); print("limit of the method with one R: 2c = %.3f, log_2 = %.4f"%(2*c1,np.log2(2*c1)))
for L in (2.12,3,5,10): 
    c2=max(cstar(t,L,None) for t in (0.,1.,2.)); print("R depending on |lambda|, |lambda|<=%g: 2c = %.3f, log_2 = %.4f"%(L,2*c2,np.log2(2*c2)))
