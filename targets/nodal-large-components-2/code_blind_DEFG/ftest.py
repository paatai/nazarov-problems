# Curated by Paata Ivanisvili
# Discrete sanity check of Lemma F5: odd colourings of an antipodally symmetric triangulated sphere.
import numpy as np, sys, itertools, random, math
from collections import deque
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
SUB=int(sys.argv[2]) if len(sys.argv)>2 else 3
RHO=float(sys.argv[3]) if len(sys.argv)>3 else 0.5
TR=int(sys.argv[4]) if len(sys.argv)>4 else 300
def ico(sub):
    t=(1+5**.5)/2
    V=[(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)]
    V=[np.array(v)/np.linalg.norm(v) for v in V]
    F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    for _ in range(sub):
        mid={};NF=[]
        def m(a,b):
            k=(min(a,b),max(a,b))
            if k not in mid:
                v=V[a]+V[b];V.append(v/np.linalg.norm(v));mid[k]=len(V)-1
            return mid[k]
        for a,b,c in F:
            x,y,z=m(a,b),m(b,c),m(c,a);NF+= [(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
        F=NF
    return np.array(V),F
V,F=ico(SUB);N=len(V)
adj=[set() for _ in range(N)]
for a,b,c in F:
    adj[a]|={b,c};adj[b]|={a,c};adj[c]|={a,b}
adj=[list(s) for s in adj]
key={tuple(np.round(v,6)+0.0):i for i,v in enumerate(V)}
anti=[key[tuple(np.round(-v,6)+0.0)] for v in V]
G=np.clip(V @ V.T,-1,1);DIST=np.arccos(G)
def comp(mask):
    lab=[-1]*N;k=0
    for i in range(N):
        if mask[i] and lab[i]<0:
            lab[i]=k;q=[i]
            while q:
                u=q.pop()
                for w in adj[u]:
                    if mask[w] and lab[w]<0: lab[w]=k;q.append(w)
            k+=1
    return lab,k
def Dset(col):
    # filled main positive cluster; col odd
    lab,k=comp([c>0 for c in col])
    main=None
    for i in range(N):
        if col[i]>0:
            for w in adj[i]:
                if col[w]<0 and lab[anti[w]]==lab[i]:
                    main=lab[i];break
        if main is not None:break
    assert main is not None
    C=[col[i]>0 and lab[i]==main for i in range(N)]
    lab2,k2=comp([not c for c in C])
    ref=None
    for i in range(N):
        if C[i]: ref=lab2[anti[i]];break
    return np.array([not(lab2[i]==ref) for i in range(N)])
def ok(D1,D2,y,rho):
    ch=np.nonzero(D1!=D2)[0]
    return all(min(DIST[y,c],DIST[anti[y],c])<=rho for c in ch)
def ncomp(mask): return comp(mask)[1]
stat=dict(trip=0,H=0,bad=0,nontriv=0,close=0)
for tr in range(TR):
    col=[0]*N
    for i in range(N):
        if col[i]==0:
            s=rng.choice((1,-1));col[i]=s;col[anti[i]]=-s
    D0=Dset(col)
    # candidates: flips that change D by a lump (more than the vertex itself) inside balls
    cand=[]
    for i in range(N):
        if i<anti[i] and True:
            c2=col[:];c2[i]*=-1;c2[anti[i]]*=-1
            D1=Dset(c2)
            sz=int((D1!=D0).sum())
            if sz>2 and ok(D0,D1,i,RHO): cand.append((i,sz))
    if len(cand)<3: continue
    for rep in range(60):
        a=rng.choice(cand)[0]
        near=[c for c,_ in cand if c!=a and min(DIST[a,c],DIST[anti[a],c])<=2*RHO]
        if len(near)<2: continue
        b,c=rng.sample(near,2)
        Y=(a,b,c);stat['trip']+=1
        Ds={}
        for s in itertools.product((0,1),repeat=3):
            c2=col[:]
            for j in range(3):
                if s[j]: c2[Y[j]]*=-1;c2[anti[Y[j]]]*=-1
            Ds[s]=Dset(c2)
        H=True
        for s in Ds:
            for j in range(3):
                if s[j]==0:
                    t=list(s);t[j]=1
                    if not ok(Ds[s],Ds[tuple(t)],Y[j],RHO): H=False
        if not H: continue
        stat['H']+=1
        K=np.zeros(N,bool)
        for s in Ds: K|=Ds[s]
        kc=ncomp(list(K));oc=ncomp(list(~K))
        # number of different sets
        if len({Ds[s].tobytes() for s in Ds})==8: stat['nontriv']+=1
        if kc!=1 or oc!=1:
            stat['bad']+=1
            if stat['bad']<=5: print('bad',tr,Y,kc,oc,[int(D.sum()) for D in Ds.values()])
print('N',N,'rho',RHO,stat)
