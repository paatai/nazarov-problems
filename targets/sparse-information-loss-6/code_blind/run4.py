# Curated by Paata Ivanisvili
from adv import *
from rotconf import structured
import warnings; warnings.filterwarnings('ignore')
seed,Cmax,C21,C22,ycut,tmax=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6])
rng=np.random.default_rng(seed)
F=lambda al,ga,k1,k2,log=False:(al,1-2*al-4*ga,ga,k1,k2,log)
BL=[F(a,0,0,1) for a in [0.5,1,1.5,2,3]]
for k in [1,3,9,27,81]:
    BL+= [F(0,0.25,0,k*k),F(0,0,0,k*k,True),F(0,0.25,k*k,0),F(0.5,0.25,0,k*k),F(1,0.25,0,k*k),F(0,-0.25,0,k*k),F(0.5,0,0,k*k,True),F(1,0,0,k*k,True),F(0,-0.5,0,k*k),F(0.5,-0.25,0,k*k)]
def withV(c,V): c=dict(c); c['V']=V; return c
def bestV(x,c,V,it=60):
    N=len(V); sg=np.full(N,1.0)
    def ev(V):
        cv=withV(c,V); X=rowsof(BL,cv); m,E1,E2=quantities(cv); d=defect(x,X,m,E1,E2); return np.where((c['P']>ycut)|~np.isfinite(d),1e9,d)
    d=ev(V)
    for q in range(it):
        V1=V*(1+0.6*sg[:,None]*rng.normal(size=(N,1)))+0.4*sg[:,None]*np.linalg.norm(V,axis=1,keepdims=True)*rng.normal(size=(N,3)); d1=ev(V1); ok=d1<d; V=np.where(ok[:,None],V1,V); d=np.where(ok,d1,d); sg=np.where(ok,sg*1.3,sg*0.93).clip(1e-3,2)
    return d,V
def rndV(N): 
    v=rng.normal(size=(N,3)); v/=np.linalg.norm(v,axis=1,keepdims=True); return v*np.exp(rng.uniform(np.log(0.03),np.log(200),(N,1)))
# fixed library of near configurations
lib=[]
for q in range(4): lib.append(batch(*start(1500,int(rng.choice([4,8,14])),rng)))
for rho,wd in [(1.25,0.2),(1.25,0.4),(1.5,0.35),(1.15,0.1)]:
    lib.append(batch(*structured(1500,40 if rho<1.4 else 24,rho,wd,rng)))
lib={k:np.concatenate([l[k] for l in lib]) for k in lib[0]}; ok=lib['P']<ycut; lib={k:v[ok] for k,v in lib.items()}; NL=len(lib['P'])
print('library',NL,'nb',len(BL)+1,flush=True)
pool=[withV(lib,rndV(NL)) for _ in range(2)]; Xs=[rowsof(BL,p) for p in pool]; t0=time.time(); last=0; rd=0
while time.time()-t0<tmax:
    X=np.concatenate(Xs,1); q=[quantities(p) for p in pool]; m,E1,E2=[np.concatenate([a[i] for a in q]) for i in range(3)]
    r=solveLP(X,m,E1,E2,C21,C22,Cmax)
    if r is None: print('infeasible'); break
    x=r.x; idx=rng.choice(NL,min(NL,3000),replace=False); sub={k:v[idx] for k,v in lib.items()}
    d,V=bestV(x,sub,rndV(len(idx)),30); i=np.argsort(d)[:300]; new=withV({k:v[i] for k,v in sub.items()},V[i]); pool.append(new); Xs.append(rowsof(BL,new)); j=i[0]
    if time.time()-t0>last:
        last+=tmax/12; print(rd,'n',len(m),'cost %.4f nu1 %.5f nu2 %.5f'%(r.fun,x[-2],x[-1]),'att %.4f'%d[j],'y %.3f |V| %.2f D %.2f |du| %.3f'%(sub['P'][j],np.linalg.norm(V[j]),sub['D'][j],np.linalg.norm(sub['du'][j])),'t %.0f'%(time.time()-t0),flush=True)
    rd+=1
np.savez('run4.npz',x=x)
