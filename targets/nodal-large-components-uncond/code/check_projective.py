# Curated by Paata Ivanisvili
# Section 2: on a triangulated projective plane every change of T along f_t happens at a saddle with four arms. Usage: python3 check_projective.py SEED PATHS. Illustration, no proof uses it.
import numpy as np, sys, time
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import lpmv, gammaln
def icos(k):
    p=(1+5**.5)/2; V=[(-1,p,0),(1,p,0),(-1,-p,0),(1,-p,0),(0,-1,p),(0,1,p),(0,-1,-p),(0,1,-p),(p,0,-1),(p,0,1),(-p,0,-1),(-p,0,1)]; V=[np.array(v)/np.linalg.norm(v) for v in V]
    F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    for _ in range(k):
        mid={}; G=[]
        def m(a,b):
            e=(min(a,b),max(a,b))
            if e not in mid: v=V[a]+V[b]; V.append(v/np.linalg.norm(v)); mid[e]=len(V)-1
            return mid[e]
        for a,b,c in F: x,y,z=m(a,b),m(b,c),m(c,a); G+=[(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
        F=G
    return np.array(V),np.array(F)
V,F=icos(5); nv=len(V); E=np.unique(np.sort(np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0)
key={tuple(np.round(v,6)+0.0):i for i,v in enumerate(V)}; anti=np.array([key[tuple(np.round(-v,6)+0.0)] for v in V]); assert (anti[anti]==np.arange(nv)).all()
nb=[[] for _ in range(nv)]
for a,b in E: nb[a].append(b); nb[b].append(a)
def lab(mask):
    k=mask[E[:,0]]&mask[E[:,1]]; e=E[k]; return connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(nv,nv)),directed=False)[1]
def T(f):
    r=[]
    for m in (f>0,f<0): l=lab(m); r.append(bool((m&(l==l[anti])).any()))
    return r
def basis(n):
    ct=V[:,2]; ph=np.arctan2(V[:,1],V[:,0]); B=[]
    for k in range(n+1):
        c=np.exp(.5*(gammaln(n-k+1)-gammaln(n+k+1))); P=lpmv(k,n,ct)*c
        B+= [P] if k==0 else [2**.5*P*np.cos(k*ph),2**.5*P*np.sin(k*ph)]
    return np.array(B)
def arcs(p,f,mask):                       # clusters of the neighbours of p of the sign 'mask', joined through the link of p or inside the open hemisphere without p
    H=(V @ V[p]>1e-9)&mask; H[p]=False; l=lab(H); nbp=[q for q in nb[p] if mask[q]]
    return len(nbp),len({l[q] for q in nbp})
def link(p,mask):                         # number of arcs of the link of p with the sign 'mask'
    q=[x for x in nb[p] if mask[x]]; s=set(q); seen=set(); c=0
    for x in q:
        if x in seen: continue
        c+=1; st=[x]
        while st:
            y=st.pop()
            if y in seen: continue
            seen.add(y); st+=[z for z in nb[y] if z in s and z not in seen]
    return c
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); print('vertices',nv)
for n in (6,8,10):
    B=basis(n); assert abs((B**2).sum(0)-1).max()<1e-9; bad=0; ch=0; four=0; saddles=0; plus=0; tot=0; other=0; single=0
    for _ in range(int(sys.argv[2])):
        f=rng.normal(size=2*n+1) @ B; g=rng.normal(size=2*n+1) @ B; f=(f+f[anti])/2; g=(g+g[anti])/2
        # exact list of the sign changes of the vertices (one antipodal pair at a time)
        th=np.arctan2(-f,g)%np.pi; ok=np.where((th<np.pi/2)&(np.arange(nv)<anti))[0]; order=ok[np.argsort(th[ok])]
        s=np.where(f>0,1,-1).astype(int); r=T(s.astype(float)); bad+=(r[0]==r[1]); cur=r[0]; plus+=cur; tot+=1
        # T can change only at a flip whose link has >= 2 arcs of both signs: test T there
        for p in order:
            lp,lm=link(p,s>0),link(p,s<0)
            q=anti[p]
            if lp>=2 and lm>=2:
                saddles+=1; a=arcs(p,None,s>0)[1]; b=arcs(p,None,s<0)[1]; is4=(a>=2 and b>=2); four+=is4
                s[p]*=-1; s[q]*=-1; r=T(s.astype(float)); bad+=(r[0]==r[1])
                if r[0]!=cur: ch+=1; other+=(not is4); cur=r[0]
            else: s[p]*=-1; s[q]*=-1
        r=T(s.astype(float)); single+=(r[0]!=cur); bad+=(r[0]==r[1])
    print('n',n,'paths',tot,' T not well defined:',bad,' P(T=+)=%.2f'%(plus/tot),' saddle flips',saddles,' of these four arms to the hemisphere',four,' changes of T',ch,' changes of T at a flip WITHOUT four arms:',other,' missed changes',single,' %.0f s'%(time.time()-t0),flush=True)
