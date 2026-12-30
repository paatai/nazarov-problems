# Curated by Paata Ivanisvili
# Interpolatory removal: q in H_Lambda vanishing on T (m real points), R_k = c_k p~_k/q, p~_k in H_{Lambda-lambda} vanishing on T-t_k, residue 1 at t_k.
# Question: sign of Im R_k(x) for real x, lambda = largest / smallest frequency; also size of Im R_k
import mpmath as mp, random, sys
mp.mp.dps=60; random.seed(int(sys.argv[1]))
def det(lam,X,der=None):
    n=len(lam); A=mp.matrix(n,n)
    for i,x in enumerate(X):
        for j in range(n): A[i,j]=mp.expj(lam[j]*x)*((1j*lam[j]) if der==i else 1)
    return mp.det(A)
st={}
for t in range(int(sys.argv[2])):
    m=random.randint(2,7); s=random.choice([.5,1,2,3,5,8,15]); typ=random.randint(0,2)
    if typ==0: lam=sorted(random.random() for _ in range(m+1))
    elif typ==1: lam=sorted(random.choice([0,1])+random.gauss(0,.05) for _ in range(m+1))
    else: lam=sorted([0,1]+[random.gauss(.5,.1) for _ in range(m-1)])
    S=lam[-1]-lam[0]
    if S<.2 or min(lam[i+1]-lam[i] for i in range(m))<1e-5: continue
    lam=[mp.mpf((x-lam[0])/S*s*m) for x in lam]
    T=sorted(mp.mpf(random.random()) for _ in range(m))
    if min(T[i+1]-T[i] for i in range(m-1))<1e-4: continue
    k=random.randrange(m); xs=[mp.mpf(random.uniform(-.5,1.5)) for _ in range(12)]
    for nm,idx in (("max",m),("min",0)):
        L2=lam[:idx]+lam[idx+1:]; Tk=T[:k]+T[k+1:]
        # q(x)=det(x,T), p(x)=det'(x,Tk); c=q'(t_k)/p(t_k)
        c=det(lam,[T[k]]+T,der=0)/det(L2,[T[k]]+Tk)
        for x in xs:
            R=c*det(L2,[x]+Tk)/det(lam,[x]+T); key=(s,nm); a=st.setdefault(key,[0,0,mp.mpf(9),mp.mpf(-9)])
            im=mp.im(R)/(s/2); a[0 if im>0 else 1]+=1; a[2]=min(a[2],im); a[3]=max(a[3],im)
for k_ in sorted(st): a=st[k_]; print("s=%s lambda=%s: Im R_k>0: %d, <0: %d ; Im R_k/(s/2) in [%s, %s]"%(k_[0],k_[1],a[0],a[1],mp.nstr(a[2],5),mp.nstr(a[3],5)))
