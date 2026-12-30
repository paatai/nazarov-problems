# Curated by Paata Ivanisvili
# ratio of the kernel E_t(x)-E_t(0) to the polynomial kernel 1/(x-t)+1/t (principal values), minimum over (x,t)
import numpy as np, sys
from multiprocessing import Pool
from kernelE import *
from sign1 import gridpts
def job(q):
    cl,E,name,eta=q; n=sum(k for _,k in cl); T=gridpts(E,n-1); Tn=np.array(T)
    try: F=Fam(cl,T,0.0,prec=2600)
    except Exception as e: return name,None
    rs=[]
    for x in np.linspace(0.05,1.5,59):
        K=F.kerPV(float(x),eta/n).real; P=0.5*(1/(x+1j*eta/n-Tn)+1/(x-1j*eta/n-Tn)).real+1/Tn
        ok=(np.abs(x-Tn)>5*eta/n)&(np.abs(P)>0.05/Tn); r=np.where(ok,K/P,9e9); j=int(np.argmin(r)); rs.append((float(r[j]),float(x),float(Tn[j])))
    rs.sort(); return name,rs[0],[r for r in rs if r[1]<=1.0][0]
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); s=float(sys.argv[3]); k=int(sys.argv[4]); jobs=[]; N=int(sys.argv[5]) if len(sys.argv)>5 else 16
    for r in range(N):
        w=rng.dirichlet(np.ones(k)*2); m=np.maximum(1,np.round(w*n).astype(int)); m[-1]=n-m[:-1].sum()
        if m[-1]<1: continue
        mu=np.sort(rng.random(k)); mu=(mu-mu[0])/(mu[-1]-mu[0])*s
        cl=[(float(np.round(a*n*64)/64),int(b)) for a,b in zip(mu,m)]; e=np.sort(rng.random(3)); E=[(float(e[0])*.5+.05,float(e[1])*.6+.1),(max(float(e[2]),.72),1.0)]
        if E[0][1]<=E[0][0]+.05 or E[1][0]<=E[0][1]+.05 or E[1][0]>.98: E=[(.1,.3),(.7,1.)]
        jobs.append((cl,E,"cl=%s E=%s"%([(round(a/n,2),b) for a,b in cl],[(round(a,2),round(b,2)) for a,b in E]),0.7))
    res=[]
    with Pool(8) as P:
        for r in P.imap(job,jobs):
            if r[1] is None: print(r[0],'fail'); continue
            res.append(r)
    res.sort(key=lambda r:r[2][0])
    for r in res[:5]: print(r[0]," all x: %.3f at (%.2f,%.2f)"%r[1]," x<=1: %.3f at (%.2f,%.2f)"%r[2],flush=True)
