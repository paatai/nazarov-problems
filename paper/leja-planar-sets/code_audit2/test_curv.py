# Curated by Paata Ivanisvili
# (4.4) of Lemma 4.2 on C^{1,1} curves with piecewise constant curvature in [-1,1] (jumps at random places, also at the scales of a, b and near sigma).
# Quantity: [alpha R(-a)+beta R(b)-R(0)] / min(ab/|sigma|,1), R(s)=log(|y_sigma-y_s|/|sigma-s|); the paper claims: bounded by C(kappa_0). A circle alone is a weak test (the sign is always good).
from mpmath import mp,mpf,mpc,log,fabs,expj
import random
mp.dps=50; random.seed(4)
def gam(s,br,ku):
    # gamma(s)=int_0^s exp(i theta), theta(0)=0, theta'=ku on the intervals given by br (sorted, 0 included as start)
    if s==0: return mpc(0)
    sg=1 if s>0 else -1; pts=[mpf(0)]+[p for p in (sorted(br) if sg>0 else sorted(br,reverse=True)) if 0<p*sg<s*sg]+[s]
    z=mpc(0);th=mpf(0)
    for u,v in zip(pts,pts[1:]):
        k=ku((u+v)/2); d=v-u; z+=expj(th)*(d if k==0 else (expj(k*d)-1)/(1j*k)); th+=k*d
    return z
best={}
for it in range(25000):
    rho=mpf(random.choice([.3,.1,.03])); sig=rho/2*mpf(10)**(-random.uniform(0,3)); a=rho/8*mpf(10)**(-random.uniform(0,4)); b=rho/8*mpf(10)**(-random.uniform(0,4))
    cand=[-a*random.random(),b*random.random(),sig*random.random(),sig*(1-mpf(random.random())*.1),b,-a,mpf(0),sig/2,sig,-a/2,b/2]
    br=sorted(random.sample(cand,random.randint(1,5))); vals=[random.choice([-1,1,random.uniform(-1,1)]) for _ in range(len(br)+1)]
    ku=lambda q:mpf(vals[sum(q>p for p in br)])
    ys=gam(sig,br,ku); R=lambda s:log(fabs(ys-gam(s,br,ku))/fabs(sig-s))
    if b==sig: continue
    al=b/(a+b);be=a/(a+b); q=(al*R(-a)+be*R(b)-R(mpf(0)))/min(a*b/sig,mpf(1))
    key='b<sig' if b<sig else 'b>sig'
    if key not in best or q>best[key][0]: best[key]=(q,[mp.nstr(v,4) for v in (rho,sig,a,b)],[mp.nstr(v,4) for v in br],[round(float(v),2) for v in vals])
for k,v in best.items(): print(k,'sup =',mp.nstr(v[0],6),'at rho,sigma,a,b =',v[1],'breaks',v[2],'curvatures',v[3])
