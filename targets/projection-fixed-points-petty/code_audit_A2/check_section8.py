# Audit A2, own program (evidence only): Lemma 6. One large vector w in E_i (region r) and two small ones: the monomials are read off the 3x3 matrix, the negligible ones are
# selected by the rule (n1),(n2), and |M'| <= 2|M| + errors is tested with coincidences that make M small.  Then two and three large vectors.
import numpy as np, itertools
rng=np.random.default_rng(77); TH=1e-3; n=60000
sig=lambda t: np.where(np.abs(t)<=TH/2,t,np.where(np.abs(t)<TH,2*(1-np.abs(t)/TH)*t,0.)); chi=lambda t: sig(t)/t
def small(r,sc=7): v=np.sign(rng.uniform(-1,1,(n,3)))*TH/2*10**(-rng.uniform(0,sc,(n,3))); v[:,r]=1; return v
def large(i,r):
    v=np.zeros((n,3)); v[:,r]=1; s=3-i-r; a=TH/2*10**(rng.uniform(0,np.log10(2/TH),n)); a=np.where(rng.random(n)<.4,TH*rng.uniform(.5,1,n),a); v[:,s]=np.minimum(a,1)*rng.choice([-1,1],n); v[:,i]=10**(-rng.uniform(0,9,n))*np.abs(v[:,s])*rng.choice([-1,1],n); return v
def xsmall(v,r): x=np.zeros_like(v); x[:,0]=v[:,0]*(r>0); x[:,2]=v[:,2]*(r==1); return x
def xlarge(v,i,r,kap):
    x=np.zeros_like(v)
    if i==0: x[:,0]=v[:,0]; x[:,2]=sig(v[:,2]) if r==1 else 0
    if i==1 and r==2: x[:,0]=sig(v[:,0])
    if i==2: t=np.zeros(n) if r==0 else chi(v[:,0]); x[:,2]=np.where(kap,1,t)*v[:,2]; x[:,0]=sig(v[:,0]) if r==1 else 0
    return x
perms=[(p,round(np.linalg.det(np.eye(3)[list(p)]))) for p in itertools.permutations(range(3))]
def split(w,v,V,xw,xv,xV,i,p,q):            # M, M', negligible part: rows w (large), v (region p), V (region q)
    M=np.zeros(n); Md=np.zeros(n); neg=np.zeros(n); global S; S=np.zeros(n)        # S: sum of the moduli, for the rounding tolerance
    for (a,b,c),s in perms:
        k=(b!=p)+(c!=q); mon=s*w[:,a]*v[:,b]*V[:,c]; d=s*(xw[:,a]*v[:,b]*V[:,c]+w[:,a]*xv[:,b]*V[:,c]+w[:,a]*v[:,b]*xV[:,c])
        if (a==i and k>=1) or k==2: neg+=np.abs(mon); assert (np.abs(d)<=3*np.abs(mon)*(1+1e-12)).all()
        else: M+=mon; Md+=d; S+=np.abs(mon)
        if k==2 and a!=i: assert (b!=p and (b==i or p==i)) or (c!=q and (c==i or q==i))     # one of the two components is off i
    return M,Md,neg
worst=-1; rows=[]
for i in range(3):
    for r in range(3):
        if r==i: continue
        for p,q in ((0,1),(0,2),(1,2),(0,0),(1,1),(2,2)):
            wo=-1
            for mode in range(4):
                w=large(i,r); v=small(p); V=small(q); kap=rng.random(n)<.5
                if p==q and mode in(1,3): j=rng.random((n,3))<.5; V=np.where(j,v*(1+10**(-rng.uniform(0,6,(n,3)))*rng.choice([-1,1],(n,3))),V); V[:,q]=1
                if mode>=2:                 # coincidence: move one entry so that M is (almost) zero
                    for t in range(12):
                        who=rng.integers(3); A=(w,v,V)[who]; col=rng.integers(3); reg=(r,p,q)[who]
                        if col==reg: continue
                        M0=split(w,v,V,0*w,0*v,0*V,i,p,q)[0]; h=1.; old=A[:,col].copy(); A[:,col]=old+h; sl=split(w,v,V,0*w,0*v,0*V,i,p,q)[0]-M0; new=np.where(np.abs(sl)>1e-12,old-M0/np.where(sl==0,1,sl),old)*(1+10**(-rng.uniform(1,9,n))*rng.choice([-1,1,0],n))
                        lim=(np.abs(new)<=TH/2) if who else ((np.abs(new)<=np.abs(w[:,3-i-r])) if col==i else ((np.abs(new)<=1)&(np.abs(new)>TH/2)&(np.abs(new)>=np.abs(w[:,i])))); A[:,col]=np.where(lim,new,old); break
                M,Md,neg=split(w,v,V,xlarge(w,i,r,kap),xsmall(v,p),xsmall(V,q),i,p,q); s=w[:,3-i-r]; e=np.zeros(n)
                if (i,r)==(0,1) and (p,q)==(1,2): e=np.abs(sig(s)*V[:,0])
                if (i,r)==(0,1) and (p,q)==(0,0): e=np.abs(sig(s)*(V[:,1]-v[:,1]))
                if (i,r)==(1,2) and (p,q)==(0,2): e=np.abs(sig(s)*v[:,1])
                if (i,r)==(1,2) and (p,q)==(1,1): e=np.abs(sig(s)*(V[:,2]-v[:,2]))
                if i==2 and (p,q)==(2,2): e=np.minimum(np.abs(V[:,0]-v[:,0]),np.abs(V[:,1]-v[:,1]))
                if i==2 and (p,q)==(0,1): a3,b3,w3=np.abs(v[:,2]),np.abs(V[:,2]),np.abs(w[:,2]); e=np.where(kap,np.minimum(a3,w3)+np.minimum(a3,b3),np.minimum(b3,w3)+np.minimum(b3,a3))
                wo=max(wo,((np.abs(Md)-2*np.abs(M)-e-1e-14*S)/(np.abs(Md)+1e-14*S)).max())
            rows.append(wo); worst=max(worst,wo)
print('one large, two small vectors: 36 cases, 4 x 60000 samples each, half of them with coincidences: max of (|M\'|-2|M|-errors-1e-14*sum of moduli)/|M\'| = %.1e (a positive value would be a violation)'%worst)
det=lambda a,b,c: np.einsum('ij,ij->i',a,np.cross(b,c)); o=lambda w,i: np.abs(w[:,i]); R={}
for i,k in itertools.product(range(3),repeat=2):
    for r,t in itertools.product(range(3),repeat=2):
        if r==i or t==k: continue
        for l in range(3):
            w=large(i,r); W=large(k,t); v=small(l); X=np.abs(v).copy(); X[:,l]=0; X=X.max(1); kw=rng.random(n)<.5; kW=rng.random(n)<.5
            if i==k and r==t: s=3-i-r; j=rng.random(n)<.5; W[:,s]=np.where(j,w[:,s]*(1+10**(-rng.uniform(0,6,n))),W[:,s]); W[:,s]=np.where((np.abs(W[:,s])<=1)&(np.abs(W[:,s])>=np.abs(W[:,i])),W[:,s],w[:,s]); W[:,i]=np.minimum(np.abs(W[:,i]),np.abs(W[:,s]))
            D=det(w,W,v); Dd=det(xlarge(w,i,r,kw),W,v)+det(w,xlarge(W,k,t,kW),v)+det(w,W,xsmall(v,l))
            if i!=k: key,q='i!=k',(np.abs(Dd)-2*np.abs(D))/(o(w,i)+o(W,k)+X)
            elif l==i: key,q='i=k=l',(np.abs(Dd)-2*np.abs(D))/((o(w,i)+o(W,k))*X+1e-15)
            else: key,q='i=k!=l',(np.abs(D)+np.abs(Dd))/(o(w,i)+o(W,k)+np.abs(v[:,i]))
            R[key]=max(R.get(key,-9),q.max())
print('two large vectors, constants C in the three estimates:',{k:round(float(v),2) for k,v in R.items()})
q=0
for i in range(3):
    for a in itertools.product([x for x in range(3) if x!=i],repeat=3):
        w=[large(i,x) for x in a]; D=det(*w); xi=[xlarge(w[j],i,a[j],rng.random(n)<.5) for j in range(3)]; Dd=det(xi[0],w[1],w[2])+det(w[0],xi[1],w[2])+det(w[0],w[1],xi[2]); q=max(q,((np.abs(D)+np.abs(Dd))/sum(o(x,i) for x in w)).max())
print('three large vectors of one E_i: (|D|+|D\'|)/(sum of o(w)) <= %.2f'%q)
