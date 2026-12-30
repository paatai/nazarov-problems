# Curated by Paata Ivanisvili
"""usage: soundness0.py <number of random points> <pickles or .jsonl.xz files>
Independent numerical soundness test of M0 certificates: works directly with vectors x,p,v in R^d (no polynomial algebra); the divergence of Psi(x,p)(x-p) is computed by finite differences.
Checks the identity (3.1), S >= 0, Psi >= 0 at random points, and the averages of L and F for a random contact measure."""
import numpy as np, pickle, sys
rng=np.random.default_rng(5)
def terms(c,x,p,v):
    """returns S, Psi, L, F at (x,p)"""
    d=c['d']; dl=c['delta'][0]/c['delta'][1]; u=1-x @ x; h=x @ v; t=x @ p; s=p @ v; xp=x-h*v; pp=p-s*v; LT=t+dl+u/2; loc={'1':1.0,'u':u,'LT':LT}
    mon=lambda e:u**e[0]*h**e[1]*t**e[2]*s**e[3]; S=P=L=0.0; W=(xp @ xp)*(pp @ pp)-(xp @ pp)**2
    for role,lo,items,Q in c['blocks']:
        Q=(Q+Q.T)/2
        if role in ('S','P'):
            if items[0][0]=='A': z=np.array([mon(e) for _,e in items]); val=z @ Q @ z*W
            else:
                Zm=np.array([ (np.r_[mon(e),np.zeros(d)] if ty=='1' else np.r_[0,mon(e)*(xp if ty=='Y' else pp)]) for ty,e in items]); val=np.sum((Q @ Zm)*Zm)
            if role=='S': S+=val*loc[lo]
            else: P+=val*loc[lo]
        elif role=='L':
            Y=np.array([mon(e)*(v if ty=='d' else xp) for ty,e in items]); L+=np.sum(Q*(dl*Y @ Y.T-np.outer(Y @ p,Y @ p)))
        else:
            z=np.array([mon(e) for _,e in items]); L+=z @ Q @ z*(((d-2)*dl*(xp @ xp)-W) if role=='Li' else ((d-1)*dl-pp @ pp))
    fr=dict(c['free']); ev=lambda D:sum(w*mon(e) for e,w in D.items()); F=ev(fr['t'])*t+ev(fr['s'])*s+(ev(fr['k1'])*s+ev(fr['k2'])*s*s+(ev(fr['k3'])*s**3 if 'k3' in fr else 0))*(t-s*h)
    return S,P,L,F
def unit(d): a=rng.normal(size=d); return a/np.linalg.norm(a)
import lzma,verify_all
LIST=[]
for fn in sys.argv[2:]:
    if fn.endswith('.xz'): LIST+=[('%s line %d'%(fn.split('/')[-1],i+1),verify_all.load(l)) for i,l in enumerate(lzma.open(fn,'rt'))]
    else: LIST.append((fn,pickle.load(open(fn,'rb'))))
NIT=int(sys.argv[1])
for fn,c in LIST:
    d=c['d']; dl=c['delta'][0]/c['delta'][1]; e1=0; mS=mP=9
    for it in range(NIT):
        v=unit(d); x=unit(d)*rng.random()**(1/3 if it%2 else .1); p=unit(d); S,P,L,F=terms(c,x,p,v); H=1e-5
        g=np.array([(terms(c,x+H*e,p,v)[1]-terms(c,x-H*e,p,v)[1])/(2*H) for e in np.eye(d)]); e1=max(e1,abs(c['M']-x @ v-(S+d*P+g @ (x-p)+L-F)))
        if x @ p+dl+(1-x @ x)/2>=0: mS=min(mS,S); mP=min(mP,P)
    # contact measure: regular simplex of dimension m >= 1/delta, rotated
    m=int(np.ceil(1/dl-1e-12)); m=min(m,d); A=np.eye(m+1)-1/(m+1); U,s_,V=np.linalg.svd(A); q=(A @ V[:m].T); q/=np.linalg.norm(q[0]); O=np.linalg.qr(rng.normal(size=(d,d)))[0]; q=np.hstack([q,np.zeros((m+1,d-m))]) @ O; mL=9; mF=0
    for it in range(40):
        v=unit(d); x=unit(d)*rng.random()**.2; T=[terms(c,x,pj,v) for pj in q]; mL=min(mL,np.mean([a[2] for a in T]))
    print("%s: M=%.5f max identity error %.1e, min S %.2e, min Psi %.2e, min average of L %.2e"%(fn.split('/')[-1],c['M'],e1,mS,mP,mL))
