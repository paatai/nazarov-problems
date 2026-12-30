# Curated by Paata Ivanisvili
# Own test of text M3 (integrator). (1) formula (1.3): derivative of log|I(theta Lambda;T,x)/I(theta Lambda;T,y)| at theta = 1 is Re sum_k(h_k(x)-h_k(y));
# (2) condition (Ph2): cos arg h_k(x) >= t_k max(0, cos arg h_k(0)) for all k and x in E, for the better one of the two extreme frequencies;
# random real lists, random sets E in (0,1] with max E = 1, random zeros in E. b = 0, L = 1. Evidence only. 120 digits.
import mpmath as mp, random, sys
mp.mp.dps=120; random.seed(11)
def dual(lam,T):            # functions P_k with frequencies lam (len(lam) = len(T)) and P_k(t_l) = delta_kl
    A=mp.matrix(len(T),len(T))
    for k,t in enumerate(T):
        for j,l in enumerate(lam): A[k,j]=mp.expj(l*t)
    B=A**-1; return lambda x: [sum(mp.expj(l*x)*B[j,k] for j,l in enumerate(lam)) for k in range(len(T))]
def H(lam,r,T):             # h_k for the removed element number r
    L1=lam[:r]+lam[r+1:]; P=dual(L1,T); l=lam[r]; w=[mp.expj(l*t) for t in T]
    q=lambda x: mp.expj(l*x)-sum(a*b for a,b in zip(w,P(x)))
    e=mp.mpf(10)**-25; dq=[(q(t+e)-q(t-e))/(2*e) for t in T]
    def h(x):
        p=P(x); v=q(x); return [(x-t)*p[k]*dq[k]/v for k,t in enumerate(T)]
    return q,h
def logI(lam,T,x,y):
    q,_=H(lam,0,T); f=lambda z: mp.log(abs(q(z)))-sum(mp.log(abs(z-t)) for t in T); return f(x)-f(y)
def sample(m,s):
    n=m+1; c=random.random()
    if c<.4: lam=[random.random() for _ in range(n)]
    elif c<.8:
        a=random.uniform(.1,.9); lam=[(random.random()<a)*1.0+random.uniform(0,.15) for _ in range(n)]
    else: lam=[random.uniform(0,.2) for _ in range(n-1)]+[1.0]
    lo,hi=min(lam),max(lam)
    if hi-lo<.05: return None
    lam=sorted(mp.mpf(s*m*(l-lo)/(hi-lo)) for l in lam)
    k=random.choice([1,2,3]); c=sorted(random.uniform(.02,1) for _ in range(2*k)); c[-1]=1.0; E=[(c[2*i],c[2*i+1]) for i in range(k)]
    Z=[]
    while len(Z)<m:
        a,b=random.choice(E); t=random.uniform(a,b) if random.random()<.6 else b-(b-a)*random.random()**3
        if all(abs(t-u)>1e-4 for u in Z): Z.append(t)
    return lam,E,[mp.mpf(t) for t in Z]
err=0; res={}
for case in range(int(sys.argv[1])):
    m=random.choice([1,2,3,4,5,6,8,10,12]); s=random.uniform(.2,2.2); S=sample(m,s)
    if S is None: continue
    lam,E,Z=S
    if case<20:
        x,y=mp.mpf('.313'),mp.mpf('.777'); e=mp.mpf(10)**-20
        d=(logI([(1+e)*l for l in lam],Z,x,y)-logI([(1-e)*l for l in lam],Z,x,y))/(2*e); _,h=H(lam,random.randrange(m+1),Z); err=max(err,abs(d-mp.re(sum(h(x))-sum(h(y)))))
    pts=[mp.mpf(a+(b-a)*(i+.5)/14) for a,b in E for i in range(14)]+[mp.mpf(b)-mp.mpf('1e-6') for a,b in E]+[mp.mpf(a)+mp.mpf('1e-6') for a,b in E]; best=-9
    for r in (0,m):
        _,h=H(lam,r,Z); c0=[max(mp.mpf(0),mp.cos(mp.arg(v))) for v in h(mp.mpf(0))]; mar=9
        for x in pts:
            if min(abs(x-t) for t in Z)<1e-9: continue
            mar=min(mar,min(mp.cos(mp.arg(v))-t*c for v,t,c in zip(h(x),Z,c0)))
        best=max(best,mar)
    key=('%.1f-%.1f'%(.4*int(s/.4),.4*int(s/.4)+.4)); a=res.setdefault(key,[0,0,9]); a[0]+=1; a[1]+=best<-1e-9; a[2]=min(a[2],float(best))
print('formula (1.3): largest error %s'%mp.nstr(err,3)); print('S/m: cases, violations of (Ph2), smallest margin')
for k in sorted(res): print(k,res[k][0],res[k][1],'%.5f'%res[k][2])
