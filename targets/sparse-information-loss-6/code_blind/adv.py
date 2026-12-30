# Curated by Paata Ivanisvili
import numpy as np, sys, time
from scipy.optimize import linprog
import conf
from lp import J,pw,Nb,quantities
sig=np.linspace(-7.0,16.0,185); dsig=sig[1]-sig[0]; s=np.exp(sig)
gs=s**(-0.5)*np.exp(-1/(4*s))*s*dsig
nu=(1/(2*np.sqrt(np.pi)))*s**(-1.5)*np.exp(-1/(4*s))*s*dsig
def batch(lw,Y,ls0,chunk=400):
    """lw (N,K) log amplitude, Y (N,K,3), ls0 (N,K) log heat time. amplitude normalised: w = exp(lw)*(|y|+sqrt(s0)+1)^3"""
    outs=[]
    for a in range(0,len(lw),chunk):
        L,y,s0=lw[a:a+chunk],Y[a:a+chunk],np.exp(ls0[a:a+chunk])
        r2=(y**2).sum(-1); w=np.exp(L)*(np.sqrt(r2)+np.sqrt(s0)+1)**3
        S=s[None,:,None]+s0[:,None,:]
        k=(4*np.pi*S)**(-1.5)*np.exp(-r2[:,None,:]/(4*S))*w[:,None,:]
        h=k.sum(2); dh=np.einsum('nsk,nkj->nsj',k/(2*S),y)
        yy=np.einsum('nki,nkj->nkij',y,y)
        d2h=np.einsum('nsk,nkij->nsij',k/(4*S**2),yy)-(k/(2*S)).sum(2)[:,:,None,None]*np.eye(3)
        c=2/np.sqrt(np.pi)
        u=h @ nu; P=(h*h) @ nu; V=-c*np.einsum('ns,nsj,s->nj',h,dh,gs); D=c*np.einsum('ns,s->n',(dh**2).sum(2),gs)
        dxP=2*np.einsum('ns,nsj,s->nj',h,dh,nu)
        DV=-c*(np.einsum('nsi,nsj,s->nij',dh,dh,gs)+np.einsum('ns,nsij,s->nij',h,d2h,gs))
        Pt=-np.trace(DV,axis1=1,axis2=2)-D
        ut=h @ (nu*(1-1/(2*s))); dxu=np.einsum('nsj,s->nj',dh,nu)
        N=len(u); A=np.zeros((N,4,4)); A[:,0,0]=Pt; A[:,0,1:]=dxP; A[:,1:,0]=dxP; A[:,1:,1:]=DV
        du=np.concatenate([ut[:,None],dxu],1)
        outs.append(dict(P=P/u**2,V=V/u[:,None]**2,D=D/u**2,A=A/u[:,None,None]**2,du=du/u[:,None]))
    return {k:np.concatenate([o[k] for o in outs]) for k in outs[0]}
def start(N,K,rng):
    lw=rng.normal(0,1.2,(N,K)); r=np.exp(rng.uniform(np.log(0.05),np.log(30),(N,K)))
    d=rng.normal(size=(N,K,3)); d/=np.linalg.norm(d,axis=2)[:,:,None]
    ls0=rng.uniform(np.log(1e-3),np.log(30),(N,K))
    # half of them with a background
    m=rng.random(N)<0.6
    ls0[m,0]=rng.uniform(np.log(50),np.log(1e4),m.sum()); r[m,0]=0.01; lw[m,0]=rng.uniform(1,7,m.sum())
    return lw,r[:,:,None]*d,ls0
def rowsof(BL,c,useN=True):
    return np.array([pw(*b[:5],c,log=b[5]) for b in BL]+([Nb(c)] if useN else []))
def solveLP(X,m,E1,E2,C21,C22,Cmax,zmask=None):
    sc=m+E1+E2; A=np.concatenate([-(X/sc).T,-(E1/sc)[:,None],-(E2/sc)[:,None]],1); b=-(m/sc); nb=X.shape[0]; N=len(m)
    cc=np.zeros(nb+2); cc[-2]=C21; cc[-1]=C22
    act=list(range(0,N,max(1,N//300)))
    for it in range(300):
        r=linprog(cc,A_ub=A[act],b_ub=b[act],bounds=[(-Cmax,Cmax)]*nb+[(0,None)]*2,method='highs')
        if r.status!=0: return None
        viol=A @ r.x-b; j=np.argsort(-viol)[:200]; j=[i for i in j if viol[i]>1e-7]
        if not j: break
        act=list(set(act)|set(j))
    return r
def defect(x,X,m,E1,E2):
    sc=m+E1+E2
    return (x[:-2] @ X+x[-2]*E1+x[-1]*E2-m)/sc
def attack(x,BL,K,N,steps,rng,ycut=1e3,zcut=None):
    th=start(N,K,rng)
    def ev(th):
        c=batch(*th); X=rowsof(BL,c); m,E1,E2=quantities(c); d=defect(x,X,m,E1,E2)
        bad=(c['P']>ycut)|~np.isfinite(d)
        if zcut is not None: bad|=np.linalg.norm(c['V'],axis=1)/c['P']>zcut
        d=np.where(bad,1e9,d); return d,c
    d,c=ev(th); step=0.5
    sg=np.full(N,0.5)
    for it in range(steps):
        msk=rng.random((N,K))<0.4
        L=th[0]+sg[:,None]*rng.normal(size=(N,K))*msk
        Y=th[1]*(1+sg[:,None,None]*rng.normal(size=(N,K,3))*msk[:,:,None])+0.1*sg[:,None,None]*rng.normal(size=(N,K,3))*msk[:,:,None]
        S=th[2]+2*sg[:,None]*rng.normal(size=(N,K))*msk
        d2,c2=ev((L,Y,S)); ok=d2<d
        th=(np.where(ok[:,None],L,th[0]),np.where(ok[:,None,None],Y,th[1]),np.where(ok[:,None],S,th[2]))
        d=np.where(ok,d2,d); sg=np.where(ok,sg*1.3,sg*0.9).clip(1e-3,1.0)
    d,c=ev(th)
    return d,c,th
