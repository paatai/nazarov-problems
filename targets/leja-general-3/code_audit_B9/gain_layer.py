# Curated by Paata Ivanisvili
# Lemmas 3, 4 of constructor_B9: exact checks, and adversarial minimisation over S of
#   G(S,x) = max_{c in R} log|u_S(c)| + min_{|z|=1+x/p} log|v_S(z)|    (the text claims G >= 10 for x = P_0, P_0 absolute).
import numpy as np, sys
rng=np.random.default_rng(3)
def layer(p):
    al=2/np.sqrt(p); b=np.cos(al/2); th=np.pi*(np.arange(p)+.5)/p; t=2*np.arccos(b*np.cos(th)); return al,b,th,t,np.exp(1j*t)
for p in [36,100,400,900]:
    al,b,th,t,c=layer(p); d=np.sin(th)/(p*np.sin(t/2)); D=np.abs(c[:,None]-c[None,:]); np.fill_diagonal(D,1); dP=np.exp(np.log(D).sum(1))
    e1=np.max(np.abs(d*dP/b**(p-1)-1)); np.fill_diagonal(D,9); sep=(D/np.maximum(d[:,None],d[None,:])).min()
    tt=np.linspace(0,2*np.pi,7*p+3); P=np.abs(np.prod(np.exp(1j*tt)[:,None]-c[None,:],axis=1)); Tp=2*b**p*np.abs(np.cos(p*np.arccos((np.cos(tt/2)/b).astype(complex)))); e2=np.max(np.abs(P-Tp)/(1+P))
    print("p=%d Lemma 3: (a) err %.1e (b) rel err %.1e (c) p*d in [%.3f,%.3f], sep/max(d,d') >= %.3f, b^(p-1)=%.3f"%(p,e2,e1,(p*d).min(),(p*d).max(),sep,b**(p-1)))
def attack(p,xs,iters):
    al,b,th,t,c=layer(p); D=np.log(np.abs(c[:,None]-c[None,:])+np.eye(p)); ang=np.linspace(0,2*np.pi,4*p,endpoint=False); ang=np.concatenate([ang,t])
    LZ=np.array([np.log(np.abs((1+x/p)*np.exp(1j*ang)[:,None]-c[None,:])) for x in xs]); best=np.full(len(xs),1e9); arg=[None]*len(xs)
    def val(R): 
        S=~R; return (D[:,S].sum(1)[R]).max()+LZ[:,:,R].sum(2).min(1)
    starts=[]
    for m in [1,2,3,4,6,8,12]:
        if m<p: R=np.zeros(p,bool); R[rng.integers(m)::m]=True; starts.append(R)
    for L in [1,2,3,5,8,p//8,p//4,p//2,3*p//4,p-1]:
        for _ in range(3): R=np.zeros(p,bool); R[(rng.integers(p)+np.arange(L))%p]=True; starts.append(R)
    for q in [.05,.2,.5,.8,.95]: starts.append(rng.random(p)<q)
    starts.append(np.ones(p,bool))
    for k in range(len(xs)):
        for R0 in starts:
            R=R0.copy(); 
            if not R.any(): continue
            v=val(R)[k]
            for it in range(iters):
                Q=R.copy(); i=rng.integers(p); Q[i]=~Q[i]
                if rng.random()<.5: j=rng.integers(p); Q[j]=~Q[j]
                if not Q.any(): continue
                w=val(Q)[k]
                if w<=v: R,v=Q,w
            if v<best[k]: best[k]=v; arg[k]=int(R.sum())
    return best,arg
for p,it in [(36,400),(100,250),(400,60)]:
    xs=[x for x in [6,12,24,36,64,100,200,400] if x<=p]; g,a=attack(p,xs,it)
    print("p=%d adversarial min_S G(S,x): "%p+"  ".join("x=%d: %.2f (|R|=%d)"%z for z in zip(xs,g,a)),flush=True)
