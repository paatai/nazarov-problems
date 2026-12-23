# Curated by Paata Ivanisvili
# Tests for constructor_A2.md: formula 8|K|^2-|Pi K| = (64/9) int m dN^6, and the degrees of the Euler field near the cube.
import numpy as np, itertools
rng=np.random.default_rng(3)
det=lambda a,b,c: np.einsum('...i,...i->...',np.cross(a,b),c)
def qs(v):                      # v: (...,6,3) -> q_1..q_4
    v1,v2,v3,v4,v5,v6=[v[...,i,:] for i in range(6)]
    n=np.cross(v5,v6); d=lambda a:np.einsum('...i,...i->...',a,n)
    return np.stack([det(v2,v3,v4)*d(v1),-det(v1,v3,v4)*d(v2),det(v1,v2,v4)*d(v3),-det(v1,v2,v3)*d(v4)],-1)
def m(q):
    k=np.roll(np.eye(4),0,axis=1)
    s=np.abs(q).sum(-1)-sum(np.abs(q[...,0]+q[...,i]) for i in (1,2,3))
    return s/2
# (1) the formula for a random zonotope with n segments, N=sum of delta_{+-g}/2
n=7; g=rng.normal(size=(n,3))
idx=np.array(list(itertools.product(range(n),repeat=6)))
W=m(qs(g[idx])).sum()
vol=4/3*sum(abs(det(g[i],g[j],g[k])) for i in range(n) for j in range(n) for k in range(n))
I4=np.array(list(itertools.product(range(n),repeat=6)))
nn=[np.cross(g[I4[:,2*r]],g[I4[:,2*r+1]]) for r in range(3)]
vPi=32/3*np.abs(det(*nn)).sum()
print('8|K|^2-|Pi K|:',8*vol**2-vPi,' (64/9)W:',64/9*W)
# (2) degrees: a3,b1,c2 ~ eps ; a2,b3,c1 ~ eps^2 ; velocities b1,b3,c1
def sample(reg,eps,k):
    x=rng.normal(size=(k,2)); o=np.ones(k)
    if reg==1: return np.stack([o,eps**2*x[:,0],eps*x[:,1]],-1)
    if reg==2: return np.stack([eps*x[:,0],o,eps**2*x[:,1]],-1)
    return np.stack([eps**2*x[:,0],eps*x[:,1],o],-1)
def vel(reg,v):
    w=np.zeros_like(v)
    if reg==2: w[:,0]=v[:,0]; w[:,2]=v[:,2]
    if reg==3: w[:,0]=v[:,0]
    return w
for eps in (1e-2,1e-3):
    tot={True:[0,0],False:[0,0]}; worst=9
    for types in itertools.product((1,2,3),repeat=6):
        k=400; v=np.stack([sample(r,eps,k) for r in types],1); u=np.stack([vel(r,v[:,i]) for i,r in enumerate(types)],1)
        h=1e-6; M=m(qs(v)); D=(m(qs(v+h*u))-m(qs(v-h*u)))/(2*h)
        good=sorted(types[4:])==[2,3]
        tot[good][0]+=M.mean(); tot[good][1]+=D.mean()
        if good and M.mean()>1e-3*eps**2: worst=min(worst,D.mean()/M.mean())
    print('eps',eps,'(5,6)=(2,3): W-part/eps^2',tot[True][0]/eps**2,'derivative/W-part',tot[True][1]/tot[True][0],'smallest ratio over the types',worst)
    print('      other (5,6): W-part/eps^2',tot[False][0]/eps**2,'derivative/W-part',tot[False][1]/tot[False][0])

# (3) table of Section 6: |D'| <= 2|D| + 5|r| + e for one large vector w and two small ones (th = vartheta)
th=0.05; K=200000
chi=lambda t: np.clip(2-2*np.abs(t)/th,0,1); sg=lambda t: chi(t)*t
def small(reg):
    x=np.sign(rng.normal(size=(K,2)))*th/2*10**rng.uniform(-5,0,size=(K,2)); o=np.ones(K)
    v={1:[o,x[:,0],x[:,1]],2:[x[:,0],o,x[:,1]],3:[x[:,0],x[:,1],o]}[reg]; return np.stack(v,-1)
def velo(reg,v):
    w=np.zeros_like(v)
    if reg==2: w[:,0]=v[:,0]; w[:,2]=v[:,2]
    if reg==3: w[:,0]=v[:,0]
    return w
mn=lambda a,b: np.minimum(abs(a),abs(b))
worst={}
for fam in (1,2,3):
    for reg in [r for r in (1,2,3) if r!=fam]:
        mid=6-fam-reg
        s_=np.sign(rng.normal(size=K))*th/2*(2/th)**rng.uniform(0,1,size=K); s_[:K//3]=np.sign(s_[:K//3])*rng.uniform(th/2,1.2*th,size=K//3)
        o=np.sign(rng.normal(size=K))*np.abs(s_)*10**rng.uniform(-6,0,size=K)
        w=np.zeros((K,3)); w[:,reg-1]=1; w[:,mid-1]=s_; w[:,fam-1]=o
        for kap in ((1,'tau') if fam==3 else (None,)):
            wd=np.zeros((K,3))
            if fam==1: wd[:,0]=o; wd[:,2]=sg(s_) if reg==2 else 0
            if fam==2: wd[:,0]=sg(s_) if reg==3 else 0
            if fam==3:
                tau=np.zeros(K) if reg==1 else chi(s_)
                wd[:,0]=sg(s_) if reg==2 else 0; wd[:,2]=o if kap==1 else tau*o
            for (i,j) in ((1,2),(1,3),(2,3),(1,1),(2,2),(3,3)):
                u,v=small(i),small(j)
                # make coincidences likely
                k=K//2
                if (i,j)==(1,2): v[:k,2]=np.clip(w[:k,2]*rng.choice([1,1+1e-3],size=k),-th/2,th/2)
                ud,vd=velo(i,u),velo(j,v)
                D=det(w,u,v); Dd=det(wd,u,v)+det(w,ud,v)+det(w,u,vd)
                n=np.cross(u,v); X=lambda q,l:q[:,l-1]
                U=np.abs(np.delete(u,i-1,1)); V=np.abs(np.delete(v,j-1,1))
                small1=np.abs(o)*(U.sum(1)+V.sum(1))                       # o(w)*small
                offU=np.abs(u[:,fam-1]) if i!=fam else U.sum(1); offV=np.abs(v[:,fam-1]) if j!=fam else V.sum(1)
                small2=offU*V.sum(1)+offV*U.sum(1)                          # off-family * small
                e=np.zeros(K); q=np.abs(s_)*(np.abs(s_)<=th)
                if fam==1 and reg==2: e=e+q*(U.sum(1)+V.sum(1))*((i,j) in ((2,3),(1,1)))
                if fam==2 and reg==3: e=e+q*(U.sum(1)+V.sum(1))*((i,j) in ((1,3),(2,2)))
                if fam==3 and (i,j)==(3,3): e=e+mn(u[:,0]-v[:,0],u[:,1]-v[:,1])
                if fam==3 and (i,j)==(1,2):
                    a3,b3=u[:,2],v[:,2]; e=e+mn(a3,b3)+(mn(a3,o) if kap==1 else mn(b3,o))
                R=(np.abs(Dd)-2*np.abs(D))/(small1+small2+e+1e-300)
                worst[(fam,reg,kap,(i,j))]=R.max()
print('(3) largest value of (|Ddot|-2|D|)/(error terms of the table):',max(worst.values()))
