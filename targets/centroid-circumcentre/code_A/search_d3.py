# Curated by Paata Ivanisvili
# [numerical evidence for the conjecture of Section 11] d=3: maximisation of |g-o| over polytopes in the unit ball with 2, 3 or 4 prescribed contact points
# usage: python3 search_d3.py seed seconds
import numpy as np, sys, time
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
def VG(X):
    h=ConvexHull(X); S=h.simplices; c=X[h.vertices].mean(0)
    a,b,d=X[S[:,0]],X[S[:,1]],X[S[:,2]]
    det=np.einsum('ij,ij->i',a-c,np.cross(b-c,d-c)); sg=np.sign(det)
    # orient outward; use origin-based formulas with orientation
    a2=a.copy(); b2=np.where(sg[:,None]>0,b,d); d2=np.where(sg[:,None]>0,d,b); S2=S.copy(); sw=sg<0; S2[sw]=S2[sw][:,[0,2,1]]
    D=np.einsum('ij,ij->i',a2,np.cross(b2,d2)); s=a2+b2+d2
    V=D.sum()/6; G=(D[:,None]*s).sum(0)/24
    # gradients
    dDa=np.cross(b2,d2); dDb=np.cross(d2,a2); dDc=np.cross(a2,b2)
    n=len(X); dV=np.zeros((n,3)); 
    for k,dd in enumerate((dDa,dDb,dDc)): np.add.at(dV,S2[:,k],dd/6)
    return V,G,S2,D,s,(dDa,dDb,dDc),dV
def f_and_grad(X):
    V,G,S,D,s,dd,dV=VG(X); g=G/V; r=np.linalg.norm(g); u=g/r
    # d(|g|)=u.(dG - g dV)/V ; u.G = sum D*(u.s)/24
    us=s@u; n=len(X); gr=np.zeros((n,3))
    for k in range(3):
        np.add.at(gr,S[:,k],dd[k]*us[:,None]/24+D[:,None]*u/24)
    gr=(gr-r*dV)/V
    return r,gr
def build(z,m,nT):
    # contact points
    k=0; Ps=[];raw=[]
    for j in range(m-1):
        y=z[k:k+3]; k+=3; Ps.append(y/np.linalg.norm(y)); raw.append(y)
    mu=np.exp(z[k:k+m-1]); k+=m-1
    q=-sum(mu[j]*Ps[j] for j in range(m-1)); Ps.append(q/np.linalg.norm(q))
    T=z[k:].reshape(nT,3); nn=np.linalg.norm(T,axis=1); Tn=T/np.maximum(nn,1)[:,None]
    return np.vstack(Ps+[Tn]),raw,mu,q,T,nn
def obj(z,m,nT):
    X,raw,mu,q,T,nn=build(z,m,nT)
    try: r,gr=f_and_grad(X)
    except Exception: return 0.0,np.zeros_like(z)
    g=np.zeros_like(z); k=0; lq=np.linalg.norm(q); pm=X[m-1]; gm=(gr[m-1]-pm*(pm@gr[m-1]))/lq  # grad wrt q
    for j in range(m-1):
        ly=np.linalg.norm(raw[j]); p=X[j]; tot=gr[j]-mu[j]*gm; g[k:k+3]=(tot-p*(p@tot))/ly; k+=3
    for j in range(m-1): g[k+j]=-(gm@X[j])*mu[j]
    k+=m-1
    GT=gr[m:].copy(); big=nn>1; Tn=X[m:]
    GT[big]=(GT[big]-Tn[big]*(Tn[big]*GT[big]).sum(1)[:,None])/nn[big][:,None]
    g[k:]=GT.ravel(); return -r,-g
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); best={2:0,3:0,4:0}; info={}
while time.time()-t0<float(sys.argv[2]):
    m=rng.choice([2,3,4],p=[.2,.4,.4]); nT=rng.choice([12,20,30])
    P=rng.normal(size=(m-1,3)); 
    if rng.random()<.5: P[:,2]*=.1
    mu=rng.normal(size=m-1)*.7; w=rng.normal(size=3); w/=np.linalg.norm(w); 
    if rng.random()<.6: w=np.array([0,0,1.])
    T=w*1.2+rng.normal(size=(nT,3))*rng.choice([.1,.3,.6])*np.array([1,rng.choice([.1,1]),.5])
    z=np.r_[P.ravel(),mu,T.ravel()]
    for rep in range(3):
        res=minimize(obj,z,args=(m,nT),jac=True,method='L-BFGS-B',options={'maxiter':400,'maxfun':600}); z=res.x+rng.normal(size=len(z))*1e-4
    v=-res.fun
    if v>best[m] and v<1:
        best[m]=v; X=build(res.x,m,nT)[0]; g=VG(X); gg=g[1]/g[0]; s=X[:m]@(gg/np.linalg.norm(gg)); info[m]=(v,np.round(s,3),np.round(X[:m],3).tolist(),g[0])
        print("m=%d best |g|=%.6f heights %s volume %.2e t=%.0f"%(m,v,np.round(s,3),g[0],time.time()-t0),flush=True)
print("final",best); print(info)
