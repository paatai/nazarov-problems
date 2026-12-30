# Curated by Paata Ivanisvili
# SYMMETRIC lists, q real with m real zeros T: exact formula R_k(x) = om_k (cot th_k(x) - i) (lambda = largest frequency), sum om_k = S/2.  Signs of om_k, monotonicity of th_k on [0,1].
import mpmath as mp, random, sys
mp.mp.dps=60; random.seed(int(sys.argv[1]))
def det(lam,X,der=None):
    n=len(lam); A=mp.matrix(n,n)
    for i,x in enumerate(X):
        for j in range(n): A[i,j]=mp.expj(lam[j]*x)*((1j*lam[j]) if der==i else 1)
    return mp.det(A)
st={}
for t in range(int(sys.argv[2])):
    m=random.randint(2,7); s=random.choice([.5,1,2,3,5,8,15]); h=(m+1)//2; typ=random.randint(0,2)
    a=[random.random() for _ in range(h)] if typ==0 else ([1+random.gauss(0,.05) for _ in range(h)] if typ==1 else [abs(random.gauss(0,.2)) for _ in range(h-1)]+[1])
    lam=sorted(a+[-x for x in a]+([0] if (m+1)%2 else [])); 
    if min(lam[i+1]-lam[i] for i in range(m))<1e-3: continue
    S0=lam[-1]-lam[0]; lam=[mp.mpf(x)/S0*s*m for x in lam]; S=s*m
    T=sorted(mp.mpf(random.random()) for _ in range(m))
    if min(T[i+1]-T[i] for i in range(m-1))<1e-3: continue
    L2=lam[:-1]; om=[]; err=0; mono=0; xs=[mp.mpf(i)/40+mp.mpf('.0123') for i in range(40)]
    for k in range(m):
        Tk=T[:k]+T[k+1:]; c=det(lam,[T[k]]+T,der=0)/det(L2,[T[k]]+Tk); ims=[]; th=[]
        for x in xs:
            R=c*det(L2,[x]+Tk)/det(lam,[x]+T); ims.append(mp.im(R)); 
            # theta' = -om R'/|R|^2 : sign from D_Lambda(x,x',Tk)
        o=-ims[0]; om.append(o); err=max(err,max(abs(z-ims[0]) for z in ims)/abs(o))
        sg=[mp.re(det(lam,[x,x]+Tk,der=1)*mp.expj(0)) for x in xs]; v=[det(lam,[x,x]+Tk,der=1) for x in xs]
        ph=v[0]/abs(v[0]); r=[mp.re(z/ph) for z in v]; sgn=[(1 if (z>0) else -1) for z in r]; mono+=any(sgn[i]!=sgn[0] for i in range(40))
    a=st.setdefault(s,[0,0,0,0,mp.mpf(0),mp.mpf(0)]); a[0]+=m; a[1]+=sum(1 for o in om if o<0); a[2]+=mono; a[4]=max(a[4],err); a[5]=max(a[5],abs(sum(om)/(S/2)-1))
for s in sorted(st): a=st[s]; print("s=%s: %d values om_k, negative: %d ; k with th_k not monotone on [0,1]: %d ; max rel. variation of Im R_k %s ; |sum om/(S/2)-1| <= %s"%(s,a[0],a[1],a[2],mp.nstr(a[4],2),mp.nstr(a[5],2)))
