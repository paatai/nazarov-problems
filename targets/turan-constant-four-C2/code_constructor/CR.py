# Curated by Paata Ivanisvili
# (1) min over delta of log(4/delta)-C_R(delta); (2) test of the step inequality with the canonical measure for large spread, E adapted to p
import numpy as np
d=np.linspace(1e-4,1,200001); CR=np.log(2)+(1+d)*np.arccosh(1/d)-np.sqrt(1-d*d); mm=np.log(4/d)-CR; print("min of log(4/d)-C_R(d):",mm.min(),"at",d[mm.argmin()])
def canon(E,nq=200):
    T=[];W=[];L=sum(q-p for p,q in E); al=np.array([p for p,q in E]); be=np.array([q for p,q in E])
    for (p,q) in E:
        th=(np.arange(nq)+.5)*np.pi/nq; t=(p+q)/2+(q-p)/2*np.cos(th)
        lg=.5*(np.log(np.abs(be[None,:]-t[:,None]))-np.log(np.abs(t[:,None]-al[None,:]))).sum(1); dens=(np.exp(lg)+np.exp(-lg))/(np.pi*L)
        T.append(t);W.append(dens*np.pi/nq*np.sqrt((t-p)*(q-t)))
    return np.concatenate(T),np.concatenate(W)
rng=np.random.default_rng(1)
def test(m,S,delta,kind):
    if kind=='power':
        h=S/m; f=lambda t:(np.exp(1j*h*t)-1); base=np.pi/h
        lr=lambda t: np.abs(m*1j*h*np.exp(1j*h*t)/(np.exp(1j*h*t)-1)-1j*0)     # removal of lambda=0
        lr2=lambda t: np.abs(m*1j*h*np.exp(1j*h*t)/(np.exp(1j*h*t)-1)-1j*S)
        z=np.arange(0,int(h/(2*np.pi))+2)*2*np.pi/h
        x0=(np.floor(h/(4*np.pi))+.5)*2*np.pi/h
    else:
        L=np.sort(np.concatenate([[0,S],rng.random(m-1)*S])); c=rng.normal(size=m+1)+1j*rng.normal(size=m+1)
        P=lambda t:(np.exp(1j*np.outer(t,L)) @ c); dP=lambda t:(np.exp(1j*np.outer(t,L)) @ (1j*L*c))
        lr=lambda t:np.abs(dP(t)/P(t)-1j*L[0]); lr2=lambda t:np.abs(dP(t)/P(t)-1j*L[-1]); g=np.linspace(0,1,40001); a=np.abs(P(g)); x0=g[a.argmax()]
    g=np.linspace(0,1,200001)[1:-1]; v=np.maximum(lr(g),lr2(g))+1e-300; thr=np.quantile(v,1-delta); inE=v>=thr     # E = where the ratio is large (worst case)
    ch=np.flatnonzero(np.diff(np.concatenate([[0],inE.astype(int),[0]]))); E=[(g[max(i-1,0)],g[min(j,len(g)-1)]) for i,j in zip(ch[::2],ch[1::2])]
    E=[(p,q) for p,q in E if q>p]; E2=[E[0]]
    for p,q in E[1:]:
        if p<=E2[-1][1]+1e-9: E2[-1]=(E2[-1][0],q)
        else: E2.append((p,q))
    t,w=canon(E2); dl=sum(q-p for p,q in E2); r=[]
    for l in (lr,lr2):
        gain=np.log(l(np.array([x0]))[0]); 
        if gain>=np.log(S/2)-1e-6: r.append((w*np.log(l(t))).sum()/w.sum()-gain)
    CRd=np.log(2)+(1+dl)*np.arccosh(1/min(dl,1))-np.sqrt(max(0,1-dl*dl)); return dl,w.sum(),max(r),CRd,np.log(4/dl)
for dl in (.05,.2,.5,.8,.95):
    print("power  ",np.round(test(3,3*400.,dl,'power'),4)); print("random ",np.round(test(3,1200.,dl,'r'),4),np.round(test(6,3000.,dl,'r'),4))
