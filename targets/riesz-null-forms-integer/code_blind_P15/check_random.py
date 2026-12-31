# Curated by Paata Ivanisvili
# Independent test (not part of the proof): direct ball-arithmetic evaluation of (2.1) at random points; prints the smallest value of n! m_n |z|^9 / (eta^2 |Gamma(z)|^2), to be compared with 4e-7
import json,sys,random,math
from flint import arb,acb,fmpq,ctx
ctx.prec=420; q=lambda s: arb(fmpq(*[int(v) for v in (s.split('/')+['1'])[:2]])); T=[[acb(q(t[k][0]),q(t[k][1])) for k in ("a","b","c","lam")] for t in json.load(open(sys.argv[1]))["terms"]]
K=[(a,b,l*acb(0,1)*c.rgamma()) for a,b,c,l in T]; random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1); N=int(sys.argv[3]) if len(sys.argv)>3 else 20000; best=[]
ex={}
for a,b,k in K: ex[str(a)]=a; ex[str(b)]=b
for i in range(N):
    u=random.random()
    if u<.5: n=random.randrange(0,12); eta=10**random.uniform(-2,1.6)
    elif u<.8: n=int(10**random.uniform(0,3)); eta=(15+n)/2*math.tan(random.uniform(.001,1.57))
    else: n=int(10**random.uniform(2,12)); eta=n/2*math.tan(random.uniform(.001,1.5707))
    z=acb(arb(15+n)/2,arb(eta)); zb=z.conjugate(); lz=z.lgamma(); lb=zb.lgamma(); X={s:((z-e).gamma()/z.gamma() if abs(eta)<200 and n<400 else ((z-e).lgamma()-lz).exp()) for s,e in ex.items()}; Y={s:((zb-e).gamma()/zb.gamma() if abs(eta)<200 and n<400 else ((zb-e).lgamma()-lb).exp()) for s,e in ex.items()}
    G=sum((k*(Y[str(a)]*X[str(b)]-Y[str(b)]*X[str(a)]) for a,b,k in K),acb(0)).real; r=abs(z); v=G*r**9/arb(eta); assert v>0,(n,eta,v); best.append((float(v.lower()),n,eta))
best.sort(); print("points",N,"all positive; smallest values:",[("%.2e"%v,n,round(e,3)) for v,n,e in best[:5]])
