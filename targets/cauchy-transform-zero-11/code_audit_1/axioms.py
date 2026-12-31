# Curated by Paata Ivanisvili
# own test of 3.1: (C1)-(C5) for a comb on the line whose pairing is changed on one interval (the hole), random quadruples. Measure: atoms 0 and 2.5, intervals [-3,-1], [1,1.6] (hole), [3,3.7], one zero in every gap
import numpy as np
rng=np.random.default_rng(4)
I=[(-3.,-1.),(1.,1.6),(3.,3.7)]; A=[0.,2.5]; Z=[-.6,.45,2.1,2.8]     # from right: interval, zero, atom, zero, interval, zero, atom, zero, interval
F=lambda x: np.prod([x-z for z in Z],0)/np.prod([x-a for a in A],0)
x=np.sort(np.concatenate([np.linspace(-4,5,200001)]+[(a+b)/2-(b-a)/2*np.cos(np.linspace(0,np.pi,20001)) for a,b in I])); x=np.unique(x); m=(x[1:]+x[:-1])/2; dx=np.diff(x)
R=np.ones_like(m); 
for a,b in I: R*=np.sqrt(np.abs((m-a)*(m-b)))
inI=np.zeros(m.size,bool)
for a,b in I: inI|=(m>a)&(m<b)
f=np.abs(F(m))/R; dens=np.where(inI,f/np.pi,0); 
res=[np.prod([a-z for z in Z])/np.prod([a-c for c in A if c!=a])/np.prod([np.sign(a-p)*np.sqrt(abs((a-p)*(a-q))) for p,q in I]) for a in A]
print('atoms: masses',np.round(res,4),' total mass',(dens*dx).sum()+sum(res))
mass=np.concatenate([[0],np.cumsum((dens*dx)[::-1])])[::-1]; V=np.pi*(mass+sum(r*(x<a) for r,a in zip(res,A)))
tot=V[0]/np.pi
def U(y): return ((dens*dx)*np.log(np.abs(y-m)+1e-300)).sum()+sum(r*np.log(abs(y-a)+1e-300) for r,a in zip(res,A))
xs=np.concatenate([np.linspace(-3.6,4.4,1601)]); Us=np.array([U(y) for y in xs])
def pos(v):     # end point of the line v, v in (0,pi tot)
    for r,a in zip(res,A):
        k=np.searchsorted(x,a); hi=V[k-1]; lo=hi-np.pi*r
        if lo<v<hi: return a,True
    return np.interp(-v,-V[::1],x) if False else x[np.searchsorted(-V,-v)],False
h=[i for i,(a,b) in enumerate(I) if a==1.][0]; a,b=I[h]; Vm,VM=np.interp(b,x,V),np.interp(a,x,V)      # S_I
cuts=np.array([0,1/9,2/9,1/3,4/9,5/9,2/3,7/9,8/9,1.])      # components of the complement of a (finite) set C_I
def tau(v):
    s=(abs(v)-Vm)/(VM-Vm)
    if 0<s<1: j=np.searchsorted(cuts,s)-1; t=cuts[j]+cuts[j+1]-s; return np.sign(v)*(Vm+(VM-Vm)*t)
    return -v
def J(v,w):
    (p,ap),(q,aq)=pos(abs(v)),pos(abs(w)); 
    if ap and aq and p==q: return -np.inf
    lo,hi=min(p,q),max(p,q); k=(xs>=lo)&(xs<=hi); c=[Us[k].max()] if k.any() else []
    return max(c+[(-np.inf if ap else U(p)),(-np.inf if aq else U(q))])
S=np.pi*tot; sep=lambda v1,v2,w1,w2: ((w1-v1)%(2*S)<(v2-v1)%(2*S))!=((w2-v1)%(2*S)<(v2-v1)%(2*S)); isA=lambda v: pos(abs(v))[1]; bad=dict(C1=0,C2=0,C3=0,C4=0,C5=0); cnt=dict(C3=0,C4=0,C5=0); tol=3e-3
for _ in range(6000):
    v,w,y1,y2=rng.uniform(-S,S,4)
    if rng.random()<.6: v=np.sign(v)*rng.uniform(Vm,VM)
    if rng.random()<.5: w=np.sign(w)*rng.uniform(Vm,VM)
    if rng.random()<.5: y1=np.sign(y1)*rng.uniform(Vm,VM)
    if not isA(v):
        t=tau(v); bad['C1']+=abs(tau(t)-v)>1e-9 or abs(J(v,v)-J(t,t))>tol; bad['C2']+=abs(J(v,w)-J(t,w))>tol and np.isfinite(J(v,w))
        if not isA(w): cnt['C3']+=1; bad['C3']+=bool(sep(v,t,w,tau(w)))
        if sep(v,t,y1,y2): cnt['C4']+=1; bad['C4']+=J(v,y1)>J(y1,y2)+tol
    bad['C2']+=J(v,w)>max(J(v,y1),J(y1,w))+tol
    if sep(v,w,y1,y2): cnt['C5']+=1; bad['C5']+=J(v,y1)>max(J(v,w),J(y1,y2))+tol
print('violations',{k:int(v) for k,v in bad.items()},' tested pairs',cnt)
