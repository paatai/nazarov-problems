# Curated by Paata Ivanisvili
import numpy as np, sys
from multiprocessing import Pool
from kernelE import *
def gridpts(E,m,law='cheb'):
    tot=sum(b-a for a,b in E); out=[]; cnt=[int(round(m*(b-a)/tot)) for a,b in E]; cnt[-1]=m-sum(cnt[:-1])
    for (a,b),k in zip(E,cnt):
        th=(np.arange(k)+0.5)/k; u=(1-np.cos(np.pi*th))/2 if law=='cheb' else th; out+=list(a+(b-a)*u)
    return out
def job(q):
    cl,E,name=q; n=sum(k for _,k in cl); T=gridpts(E,n-1); 
    try: F=Fam(cl,T,0.0,prec=2200)
    except Exception as e: return name,None
    worst=[0,None]; tab=[]
    xs=np.linspace(0.02,1.3,65); Tn=np.array(T)
    for x in xs:
        K=F.kerPV(float(x),2.0/n).real; sg=np.sign(x-Tn); r=K*sg*np.abs(x-Tn)*Tn/max(x,1e-9)   # polynomials: r=1
        far=np.abs(x-Tn)>4.0/n; 
        if far.any():
            j=np.argmin(np.where(far,r,9e9)); 
            if r[j]<worst[0] or worst[1] is None: worst=[float(r[j]),(float(x),float(Tn[j]))]
        GL=K[Tn<=E[0][1]].sum()/n; GR=K[Tn>E[0][1]].sum()/n; tab.append((float(x),F.logq(float(x))/n,float(GL),float(GR)))
    return name,worst,tab
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); s=float(sys.argv[3]); k=int(sys.argv[4]); jobs=[]
    for r in range(16):
        w=rng.dirichlet(np.ones(k)*2); m=np.maximum(1,np.round(w*n).astype(int)); m[-1]=n-m[:-1].sum()
        if m[-1]<1: continue
        mu=np.sort(rng.random(k)); mu=(mu-mu[0])/(mu[-1]-mu[0])*s if k>1 else mu*0
        cl=[(float(np.round(a*n*64)/64),int(b)) for a,b in zip(mu,m)]; e=np.sort(rng.random(3)); E=[(float(e[0])*.5+.05,float(e[1])*.6+.1),(max(float(e[2]),.72),1.0)]
        if E[0][1]<=E[0][0]+.05 or E[1][0]<=E[0][1]+.05: E=[(.1,.3),(.7,1.)]
        jobs.append((cl,E,"cl=%s E=%s"%([(round(a/n,2),b) for a,b in cl],[(round(a,2),round(b,2)) for a,b in E])))
    with Pool(8) as P:
        for res in P.imap(job,jobs):
            if res[1] is None: print(res[0],'fail'); continue
            nm,w,tab=res; print(nm,"min normalised kernel %.3f at (x,t)=%s"%(w[0],w[1]),flush=True)
