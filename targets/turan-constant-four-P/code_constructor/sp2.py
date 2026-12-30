# Curated by Paata Ivanisvili
# (SP) with circle means (radius rho) in place of grid smoothing
import sys,random,math
import numpy as np
from flint import arb,acb,acb_mat,ctx
ctx.prec=1100
def rows(L,ts):
    out=[]
    for t in ts:
        t=acb(t.real,t.imag) if isinstance(t,complex) else acb(t); r=[]
        for lam,mu in L:
            e=(acb(0,1)*arb(lam)*t).exp(); p=acb(1)
            for k in range(mu): r.append(e*p); p=p*t
        out.append(r)
    return out
def coef(L,tz):
    n=sum(mu for _,mu in L); m=n-1
    A=acb_mat(n,n,[z for r in rows(L,list(map(float,tz)))+rows(L,[-0.37123]) for z in r])
    return A.solve(acb_mat(n,1,[acb(0)]*m+[acb(1)]))
def logp(L,c,zs):
    n=c.nrows(); X=acb_mat(len(zs),n,[z for r in rows(L,zs) for z in r])*c
    return np.array([float(abs(X[i,0]).log().mid()) for i in range(len(zs))])
class Q0:
    def __init__(self,L,R):
        self.m=sum(mu for _,mu in L)-1; m=self.m
        smax=max(abs(l) for l,_ in L); terms=int(3*smax*R+6*m+80)
        h=[acb(1)]+[acb(0)]*terms
        for lam,mu in L:
            for _ in range(mu):
                a=acb(0,arb(lam))
                for l in range(1,terms+1): h[l]=h[l]+a*h[l-1]
        self.c=[];f=arb(1)
        for l in range(terms+1): self.c.append(h[l]/f); f=f*(l+1+m)
    def __call__(self,zs):
        out=[]
        for t in zs:
            T=acb(t.real,t.imag); s=acb(0)
            for c in reversed(self.c): s=s*T+c
            out.append(float(abs(s).log().mid())/self.m+math.log(abs(t)))
        return np.array(out)
NC=12
def circ(rho): return [rho*complex(math.cos(2*math.pi*(j+.5)/NC),math.sin(2*math.pi*(j+.5)/NC)) for j in range(NC)]
def test(L,tz,rho=0.02,Ng=60,Nr=400):
    m=len(tz); g=(np.arange(Ng)+.5)/Ng
    c=coef(L,tz); C=circ(rho)
    u=logp(L,c,[complex(x)+z for x in g for z in C]).reshape(Ng,NC).mean(axis=1)/m
    rg=np.arange(1,Nr+1)/Nr
    q=Q0(L,1.05); k=q([complex(r)+z for r in rg for z in C]).reshape(Nr,NC).mean(axis=1)
    k0=math.log(rho)
    kk=lambda r: np.interp(r,np.concatenate([[0],rg]),np.concatenate([[k0],k]))
    ks=max(k); rhs=np.array([np.mean(kk(np.abs(x-tz))) for x in g])-ks
    um=max(u); d=u-um-rhs
    return d.min(),g[np.argmin(d)],g[np.argmax(u)],ks-k[-1],d
if __name__=="__main__":
    random.seed(int(sys.argv[1])); res=[]
    for it in range(int(sys.argv[2])):
        M=random.choice([1,1,2,3,4]); n=random.choice([18,24,36]); N=n//M; n=N*M
        s=random.choice([1,2,3,5,8,12]); ty=random.choice(["prog","prog","rand","pert","clu"])
        if ty=="prog": pos=[i/(N-1) for i in range(N)]
        elif ty=="rand": pos=sorted(random.random() for _ in range(N))
        elif ty=="pert": pos=sorted((i+.3*random.random())/(N-1) for i in range(N))
        else:
            cc=[random.random() for _ in range(random.choice([2,3,4]))]; pos=sorted(random.choice(cc)+.02*random.random() for _ in range(N))
        L=[(n*s*(p-pos[0])/(pos[-1]-pos[0])-n*s/2,M) for p in pos]
        r=random.choice([1,2,3]); cs=[random.random() for _ in range(r)]; wd=random.choice([.01,.05,.15,.4])
        tz=np.array(sorted(min(max(random.choice(cs)+wd*(random.random()-.5),0.0),1.0) for _ in range(n-1)))+1e-6*np.arange(n-1)
        dm,xi,xs,sat,_=test(L,tz); dist=np.min(np.abs(xi-tz)); res.append(dm)
        print("%.4f %-4s n=%d M=%d s=%2d xi=%.3f (dist %.3f) x*=%.3f  k#-k(1)=%.3f centers %s wd %.2f"%(dm,ty,n,M,s,xi,dist,xs,sat,[round(c,2) for c in cs],wd),flush=True)
