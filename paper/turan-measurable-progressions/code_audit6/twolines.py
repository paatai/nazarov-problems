# Curated by Paata Ivanisvili
# Proposition 12.5: quotient of the two determinants, 100 digits, random and hill climbing; and the product formula (real mu_k outside (0,1))
from flint import acb_mat, acb, arb, ctx
import random, math
ctx.dps=100
random.seed(5)
def lam(n,eps,start): 
    s=sorted([(j,0) for j in range(-1,n+2)]+[(j+eps,1) for j in range(-1,n+2)])
    i=[k for k,x in enumerate(s) if abs(x[0]-(0 if start==0 else eps))<1e-12][0]
    return [x[0] for x in s[i:i+n]]
def quot(L,y,side):
    I=acb(0,1); two=2*arb.pi()
    M=acb_mat([[ (I*arb(l)*(I*arb(yy)+(two if sd else 0))).exp() for l in L] for yy,sd in zip(y,side)])
    R=acb_mat([[ acb((-arb(l)*arb(yy)).exp()) for l in L] for yy in y])
    return float(abs(M.det())/abs(R.det()))
mn=9; tot=0
for _ in range(6000):
    n=random.randint(2,8); eps=random.choice([.02,.1,.3,.5,.7,.93,random.random()]); L=lam(n,eps,random.randint(0,1))
    sc=random.choice([.1,.5,2,6]); y=[random.gauss(0,1)*sc for _ in range(n)]; side=[random.randint(0,1) for _ in range(n)]
    q=quot(L,y,side); tot+=1; mn=min(mn,q)
print('random cases',tot,'smallest quotient',mn)
best=9
for rep in range(60):
    n=random.randint(3,7); eps=random.choice([.05,.2,.5,.8]); L=lam(n,eps,0); y=[random.gauss(0,1.5) for _ in range(n)]; side=[random.randint(0,1) for _ in range(n)]
    if len(set(side))==1: side[0]=1-side[0]
    q=quot(L,y,side); st=.5
    for _ in range(250):
        z=[a+random.gauss(0,1)*st for a in y]; r=quot(L,z,side)
        if r<q: q,y=r,z
        else: st*=.98
    best=min(best,q)
print('hill climbing (both lines used), smallest quotient',best)
# necessary: consecutive elements. Control: lists that are not consecutive / width different
c=9
for _ in range(4000):
    n=random.randint(3,6); eps=random.random(); L=sorted(random.sample([0,1,2,3,eps,1+eps,2+eps,3+eps],n)); y=[random.gauss(0,1)*2 for _ in range(n)]; side=[random.randint(0,1) for _ in range(n)]
    c=min(c,quot(L,y,side))
print('control, elements not consecutive: smallest quotient',c)
