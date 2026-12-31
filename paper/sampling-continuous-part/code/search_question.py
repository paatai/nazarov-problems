# Curated by Paata Ivanisvili
# n arbitrary integer frequencies, E = union of 1..4 arcs of total normalized length delta: ratio (1-lambda_0)/c^n, c = (1-s)/(1+s), s = sin(pi delta/2); search for ratio < 1
import mpmath as mp, random, sys, time
mp.mp.dps=40; random.seed(int(sys.argv[1])); T0=time.time(); best={}
def lamdef(L,E):
    n=len(L); M=mp.matrix(n,n)
    for i in range(n):
        for j in range(i,n):
            k=L[j]-L[i]
            if k==0: v=1-sum(b-a for a,b in E)
            else: v=-sum((mp.expjpi(2*k*b)-mp.expjpi(2*k*a))/(2j*mp.pi*k) for a,b in E)
            M[i,j]=v; M[j,i]=mp.conj(v)
    return mp.eighe(M,eigvals_only=True)[0]
def rnd(n):
    R=random.choice([n,n+1,n+2,2*n,3*n,20]); L=tuple(sorted(random.sample(range(max(R,n)),n))); N=random.randint(1,4); d=random.choice([.05,.15,.3,.5,.7])
    g=[random.expovariate(1)**2 for _ in range(N)]; h=[random.expovariate(1)**2 for _ in range(N)]; g=[x*d/sum(g) for x in g]; h=[x*(1-d)/sum(h) for x in h]
    return L,N,d,g,h
def val(L,d,g,h):
    t=mp.mpf(0); E=[]
    for a,b in zip(g,h): E.append((t,t+a)); t+=mp.mpf(a)+mp.mpf(b)
    s=mp.sin(mp.pi*d/2); return lamdef(L,E)/((1-s)/(1+s))**len(L)
while time.time()-T0<float(sys.argv[2]):
    n=random.randint(1,5); L,N,d,g,h=rnd(n); r=val(L,d,g,h)
    for step in range(25):                      # hill climbing in the lengths and the frequencies
        g2=[x*(1+random.gauss(0,.2)) if random.random()<.7 else x for x in g]; h2=[x*(1+random.gauss(0,.2)) if random.random()<.7 else x for x in h]
        g2=[abs(x)+1e-9 for x in g2]; h2=[abs(x)+1e-9 for x in h2]; g2=[x*d/sum(g2) for x in g2]; h2=[x*(1-d)/sum(h2) for x in h2]; L2=L
        if random.random()<.3 and n>1:
            i=random.randrange(n); x=L[i]+random.choice([-1,1])
            if x not in L: L2=tuple(sorted(L[:i]+(x,)+L[i+1:]))
        r2=val(L2,d,g2,h2)
        if r2<r: r,g,h,L=r2,g2,h2,L2
    k=(n,d)
    if k not in best or r<best[k][0]: best[k]=(r,L,N,[round(float(x),4) for x in g],[round(float(x),4) for x in h])
for k in sorted(best): print(k,'%.5f'%float(best[k][0]),best[k][1:])
