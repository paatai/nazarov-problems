# Sanity checks for blind_reconstruction_A.md.  No proof depends on them.
import numpy as np, math, itertools
rng=np.random.default_rng(0)
def pts(a,n,skip=None):                 # all points (1-a) sum_{j<n} w_j a^j, optionally only digits j with j%skip!=0 / ==0
    x=np.zeros(1)
    for j in range(n):
        if skip and not skip(j): continue
        x=np.concatenate([x,x+(1-a)*a**j])
    return x
# (1) correlation sums: sum of squares of bin masses at scale r, for a=1/3, b=1/4 and X_2,Y_2 with k=12 (digits not divisible by 12)
a,b=1/3,1/4; k=12; da,db=math.log(2)/math.log(3),.5; print('(1) (1-1/k)(d_a+d_b) = %.4f'%((1-1/k)*(da+db)))
X=pts(a,14,lambda j:j%k); Y=pts(b,11,lambda j:j%k); print('    atoms',len(X),len(Y))
for lam in (1.,2/3,1.2345,8/9,math.pi/3,2/3*4**4/3**5,3.999):
    Z=(X[:,None]+lam*Y[None]).ravel(); out=[]
    for e in (3,5,7,9,11):
        r=3.**-e; h=np.bincount(np.floor(Z/r).astype(np.int64)); p=h/len(Z); out.append((p*p).sum()/r)
    print('    lambda=%.5f  C(r)/r at r=3^-3,-5,-7,-9,-11:'%lam,' '.join('%.3f'%o for o in out))
# (2) Lebesgue measure of the level-n approximations of D(lambda)
def leb(a,b,lam,n,m):
    x=np.sort((pts(a,n)[:,None]+lam*pts(b,m)[None]).ravel()); L=a**n+lam*b**m; g=np.diff(x); return np.minimum(g,L).sum()+L
print('(2) Leb of level-n approximations')
for a_,b_,name in ((1/3,1/4,'1/3,1/4 (sum of dim 1.131)'),(1/4,1/5,'1/4,1/5 (sum of dim 0.931)'),(.35,.4,'0.35,0.40 (thickness >1)')):
    for lam in (1.,1.2345,2/3):
        out=[]
        for n in (4,6,8,10,12):
            m=round(n*math.log(a_)/math.log(b_)); out.append(leb(a_,b_,lam,n,m))
        print('    a,b=%s lambda=%.4f:'%(name,lam),' '.join('%.4f'%o for o in out))
# (3) the hypothesis log b/log a irrational: a=b=0.3, lambda=1 null, lambda near 2 interval
for lam in (1.,1.97,2.,2.03): print('(3) a=b=0.3 lambda=%.2f:'%lam,' '.join('%.4f'%leb(.3,.3,lam,n,n) for n in (4,6,8,10,11)),' hull %.2f'%(1+lam))
# (4) Q_n/P_m: the frequency P_m puts D(lambda) into Z+[0,5/6] for p=3,q=4
p_,q_=3,4
for m,n in ((3,2),(5,4),(9,7)):
    lam=(p_-1)*q_**n/((q_-1)*p_**m); P=p_**m/(p_-1); x=pts(1/3,16)[rng.integers(0,2**16,20000)]; y=pts(1/4,14)[rng.integers(0,2**14,20000)]; f=(P*(x+lam*y)+1e-9)%1; print('(4) m=%d n=%d lambda=%.5f: range of P_m z mod 1: [%.4f, %.4f], bound 5/6=%.4f'%(m,n,lam,f.min(),f.max(),5/6))
# (5) Erdos-Kahane count: number of xi in a unit grid of [alpha^-n,alpha^-n-1) with few large ||(1-a)alpha^i xi||
def count(a,k,n,delta,kap):
    al=a**k; xi=np.arange(al**-n,al**-(n+1),.25); bad=sum((abs((1-a)*al**i*xi-np.rint((1-a)*al**i*xi))>=kap).astype(int) for i in range(n+1)); return (bad<=delta*(n+1)).sum()/4,al**-(n+1)
for a_,k_,kap in ((1/3,2,.049),(1/4,2,.029),(.4,2,.068)):
    print('(5) a=%.3f k=%d:'%(a_,k_),'; '.join('n=%d: %.0f of %.0f'%((n,)+count(a_,k_,n,.25,kap)) for n in (2,3,4,5) if a_**(-k_*(n+1))<4e7))
# (6) semicontinuity and invariance: Leb D(a lam)<=2a Leb D(lam), Leb D(lam)<=2 Leb D(b lam) on the level sets of a=1/3,b=1/4
for lam in rng.uniform(.5,2,3):
    print('(6) lambda=%.4f: Leb D(a lam)/(a Leb D(lam))=%.4f in [1,2]; Leb D(lam)/Leb D(b lam)=%.4f in [1,2]'%(lam,leb(1/3,1/4,lam/3,12,9)/(leb(1/3,1/4,lam,11,9)/3),leb(1/3,1/4,lam,11,10)/leb(1/3,1/4,lam/4,11,9)))
