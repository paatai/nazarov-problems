# Curated by Paata Ivanisvili
import numpy as np
rng=np.random.default_rng(1)
# quadrature in s = e^sig, t=1
sig=np.linspace(-7.0,16.0,461); dsig=sig[1]-sig[0]; s=np.exp(sig)
gs=s**(-0.5)*np.exp(-1/(4*s))*s*dsig           # g ds
nu=(1/(2*np.sqrt(np.pi)))*s**(-1.5)*np.exp(-1/(4*s))*s*dsig
def config(w,Y,s0):
    # w (K,), Y (K,3), s0 (K,) heat times of the Gaussians
    S=s[:,None]+s0[None,:]
    k=(4*np.pi*S)**(-1.5)*np.exp(-np.sum(Y**2,1)[None,:]/(4*S))*w[None,:]
    h=k.sum(1)
    dh=np.einsum('sk,kj->sj',k/(2*S),Y)
    d2h=np.einsum('sk,ki,kj->sij',k/(4*S**2),Y,Y)-np.einsum('sk->s',k/(2*S))[:,None,None]*np.eye(3)
    c=2/np.sqrt(np.pi)
    # tail beyond s max: h ~ s^{-3/2}: negligible for compact config
    u=(h*nu).sum(); 
    P=(h*h*nu).sum()
    V=-c*np.einsum('s,sj,s->j',h,dh,gs)
    D=c*np.einsum('s,s->',(dh**2).sum(1),gs)
    dxP=2*np.einsum('s,sj,s->j',h,dh,nu)
    DV=-c*np.einsum('sij,s->ij',np.einsum('si,sj->sij',dh,dh)+h[:,None,None]*d2h,gs)
    Pt=-np.trace(DV)-D
    ut=(h*nu*(1-1/(2*s))).sum()
    dxu=np.einsum('sj,s->j',dh,nu)
    Pt2=(h*h*nu*(1-1/(2*s))).sum()
    return u,P,V,D,Pt,dxP,DV,ut,dxu,Pt2
def normalize(c):
    u,P,V,D,Pt,dxP,DV,ut,dxu,Pt2=c
    return dict(u=1.0,P=P/u**2,V=V/u**2,D=D/u**2,Pt=Pt/u**2,dxP=dxP/u**2,DV=DV/u**2,ut=ut/u,dxu=dxu/u,Pt2=Pt2/u**2)
def rand_conf(rng,mode=None):
    if mode is None: mode=rng.integers(0,5)
    if mode==0:   # few masses
        K=rng.integers(1,6)
        r=np.exp(rng.uniform(np.log(0.05),np.log(20),K)); sw=np.exp(rng.uniform(np.log(1e-3),np.log(10),K))
        amp=np.exp(rng.normal(0,1.5,K))
        w=amp*(r+np.sqrt(sw)+1)**3
    elif mode==1: # many masses
        K=rng.integers(8,60)
        r=np.exp(rng.uniform(np.log(0.05),np.log(30),K)); sw=np.exp(rng.uniform(np.log(1e-3),np.log(30),K))
        amp=np.exp(rng.normal(0,1.0,K))
        w=amp*(r+np.sqrt(sw)+1)**3
    elif mode==2: # background plus small perturbation
        K=rng.integers(3,20)
        r=np.exp(rng.uniform(np.log(0.1),np.log(10),K)); sw=np.exp(rng.uniform(np.log(1e-2),np.log(10),K))
        eps=10**rng.uniform(-3,0)
        w=eps*np.exp(rng.normal(0,0.7,K))*(r+np.sqrt(sw)+1)**3
        r=np.append(r,0.0); sw=np.append(sw,1e5); w=np.append(w,(4*np.pi*1e5)**1.5)
        K+=1
    elif mode==3: # background plus perturbation plus far masses producing V
        K=rng.integers(3,15)
        r=np.exp(rng.uniform(np.log(0.1),np.log(5),K)); sw=np.exp(rng.uniform(np.log(1e-2),np.log(5),K))
        eps=10**rng.uniform(-3,0)
        w=eps*np.exp(rng.normal(0,0.7,K))*(r+np.sqrt(sw)+1)**3
        Kf=rng.integers(1,4); rf=np.exp(rng.uniform(np.log(5),np.log(60),Kf)); sf=np.exp(rng.uniform(np.log(1e-1),np.log(100),Kf))
        wf=np.exp(rng.normal(1,1.5,Kf))*(rf+np.sqrt(sf))**3
        r=np.concatenate([r,rf,[0.0]]); sw=np.concatenate([sw,sf,[1e5]]); w=np.concatenate([w,wf,[(4*np.pi*1e5)**1.5*rng.uniform(0,1)]])
        K=len(r)
    else: # shells / structured: cluster on a side
        K=rng.integers(2,12)
        d0=rng.normal(size=3); d0/=np.linalg.norm(d0)
        r=np.exp(rng.uniform(np.log(0.2),np.log(10),K)); sw=np.exp(rng.uniform(np.log(1e-3),np.log(3),K))
        w=np.exp(rng.normal(0,1,K))*(r+np.sqrt(sw)+1)**3
        sg=rng.choice([1,-1],K)
        Y=(sg*r)[:,None]*d0[None,:]+0.3*r[:,None]*rng.normal(size=(K,3))
        return w,Y,sw
    dirs=rng.normal(size=(K,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]
    return w,r[:,None]*dirs,sw
if __name__=='__main__':
    # tests: constant, and identity checks
    c=normalize(config(np.array([(4*np.pi*1e6)**1.5]),np.zeros((1,3)),np.array([1e6])))
    print('constant:',{k:np.round(v,4) for k,v in c.items()})
    for i in range(5):
        c=normalize(config(*rand_conf(rng)))
        print('P %.3f |V| %.3f D %.4f Pt %.4f Pt2 %.4f'%(c['P'],np.linalg.norm(c['V']),c['D'],c['Pt'],c['Pt2']))
