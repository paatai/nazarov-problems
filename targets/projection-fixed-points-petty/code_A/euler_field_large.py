# Curated by Paata Ivanisvili
# Test for constructor_A2.md, Section 7: Monte Carlo value of W and of its derivative along the field of Section 4,
# for measures near the cube that contain large vectors: small deviations a3,b1,c2 ~ eps, a2,b3,c1 ~ eps^2 (mass 1 per region)
# and large vectors of mass mu=eps in each of E1,E2,E3 (all of these terms of W are of the order eps^2).
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
th=0.02
chi=lambda t: np.clip(2-2*np.abs(t)/th,0,1)
det=lambda a,b,c: np.einsum('ki,ki->k',np.cross(a,b),c)
def law(kind,k):
    if kind=='gauss': return rng.normal(size=k)
    if kind=='two': return rng.choice([-1.,1.],size=k)
    if kind=='zero-one': return rng.choice([0.,1.],size=k)
    if kind=='rare': return np.where(rng.random(k)<0.1,10.,0.)*rng.choice([-1,1],size=k)
def run(kindA,kindB,offkind,eps,k=50):
    f={'a3':(kindA,eps),'b1':(kindA,eps),'c2':(kindA,eps),'a2':(kindB,eps**2),'b3':(kindB,eps**2),'c1':(kindB,eps**2)}
    X=lambda n,k:f[n][1]*law(f[n][0],k)
    a3s=np.abs(X('a3',20000)); b3s=np.abs(X('b3',20000))
    def small(r,k):
        o=np.ones(k); z=np.zeros(k)
        if r==1: v=[o,X('a2',k),X('a3',k)]; return np.stack(v,-1),np.zeros((k,3)),z
        if r==2: b1,b3=X('b1',k),X('b3',k); return np.stack([b1,o,b3],-1),np.stack([b1,z,b3],-1),z
        c1,c2=X('c1',k),X('c2',k); return np.stack([c1,c2,o],-1),np.stack([c1,z,z],-1),z
    def large(i,k):
        s=th/2*(2/th)**rng.random(k)*rng.choice([-1,1],size=k); first=rng.random(k)<.5
        j,l=[t for t in (0,1,2) if t!=i-1]
        v=np.zeros((k,3)); reg=np.where(first,j,l); mid=np.where(first,l,j)
        v[np.arange(k),reg]=1; v[np.arange(k),mid]=s
        if offkind=='b3' and i==3: off=v[:,1]*eps**2*rng.choice([1.,1+eps],size=k)     # coincides with w2*b3 for two-valued b3
        elif offkind=='a3' and i==3: off=v[:,0]*eps*rng.choice([1.,1+eps],size=k)
        else: off=eps*rng.normal(size=k)
        v[:,i-1]=off
        w=np.zeros((k,3)); sg=chi(s)*s
        if i==1: w[:,0]=off; w[:,2]=np.where(reg==1,sg,0)
        if i==2: w[:,0]=np.where(reg==2,sg,0)
        if i==3:
            A=np.array([np.minimum(t,a3s).mean() for t in np.abs(off)]); B=np.array([np.minimum(t,b3s).mean() for t in np.abs(off)])
            kap=np.where(A<=B,1.,np.where(reg==0,0.,chi(s)))
            w[:,0]=np.where(reg==1,sg,0); w[:,2]=kap*off
        return v,w,5*np.ones(k)
    W=Wd=0.
    part=[0,0,0]; partd=[0,0,0]
    for types in itertools.product(range(1,7),repeat=6):
        nl=sum(t>3 for t in types)
        if nl>2: continue
        d=[small(t,k) if t<4 else large(t-3,k) for t in types]
        v=[x[0] for x in d]; u=[x[1] for x in d]; r=sum(x[2] for x in d)
        def D(i,j,l): return det(v[i],v[j],v[l]), det(u[i],v[j],v[l])+det(v[i],u[j],v[l])+det(v[i],v[j],u[l])
        q=[];qd=[]
        for (s,(j,l,n),i) in ((1,(1,2,3),0),(-1,(0,2,3),1),(1,(0,1,3),2),(-1,(0,1,2),3)):
            x,xd=D(j,l,n); y,yd=D(i,4,5); q.append(s*x*y); qd.append(s*(xd*y+x*yd))
        q=np.array(q);qd=np.array(qd); a=np.abs(q)
        two=((q>0).sum(0)==2)&((q<0).sum(0)==2)
        i=a.argmin(0); m=np.where(two,a.min(0),0); md=np.where(two,np.sign(q[i,np.arange(k)])*qd[i,np.arange(k)],0)
        c=eps**nl
        part[nl]+=c*m.mean(); partd[nl]+=c*(md+r*m).mean()
    W=sum(part); Wd=sum(partd)
    print(f'{kindA:8s} {kindB:8s} off:{offkind:5s} eps={eps:g}  W/eps^2={W/eps**2:7.2f} parts by number of large vectors',np.round(np.array(part)/eps**2,2),' derivative/W =',round(Wd/W,3),' parts',np.round(np.array(partd)/np.array(part),2),flush=True)
for kA,kB,off in (('gauss','gauss','gen'),('two','two','gen'),('two','zero-one','b3'),('zero-one','two','a3'),('rare','rare','gen')):
    run(kA,kB,off,1e-3)
