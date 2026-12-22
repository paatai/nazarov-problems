# Direct test of Lemma 1 and of the inequality in Lemma 2: mean of D(x+h), D(x-h) <= D(x) - K w.  Evidence only.
import numpy as np, math
rng=np.random.default_rng(11)
phi=lambda T,y: np.maximum(T-np.abs(y),0)**2
def rnd(n,cx): return rng.normal(size=n)+(1j*rng.normal(size=n) if cx else 0)
for cx in (False,True):
    n=10**6; x=rnd(n,cx)*10**rng.uniform(-2,1,n); h=rnd(n,cx)*10**rng.uniform(-2,1,n); T=10**rng.uniform(-2,1,n)
    lhs=(phi(T,x+h)+phi(T,x-h))/2; ax,ah=np.abs(x),np.abs(h)
    e1=(lhs-phi(T,x)-ah**2)/(T+ax+ah)**2; i=ax<=T; e2=(lhs-phi(T,x)-ah**2+2*T*np.maximum(ah-ax,0))[i]/((T+ax+ah)**2)[i]
    print('Lemma 1, %s, 10^6 random triples: max relative excess (a) %.1e, (b) %.1e'%('complex' if cx else 'real',e1.max(),e2.max()))
def ratio(al,x,B,f,c):
    K=4/c**2; w=(al[B]**2).sum(); h=2*math.sqrt(w)/c*f; D=lambda y: phi(K*al,y).sum()
    return (D(x)-(D(x+h)+D(x-h))/2)/(K*w)
print('Lemma 2, extremal configuration (x_j=alpha_j, f_j=c b_j on B; the rest of the mass on settled coordinates with |h_j|<=|x_j|<=T_j-|h_j|):')
for c in (1.,.8,.5,.2):
    nB=50; nO=5000; al=np.r_[rng.random(nB),np.full(nO,3.)]; B=np.arange(nB+nO)<nB; w=(al[B]**2).sum(); b=np.where(B,al,0)/math.sqrt(w)
    x=np.where(B,al*(1-1e-9),4/c**2*al/2); g=np.where(B,0,1/math.sqrt(nO)); f=c*b+math.sqrt(1-c*c)*g
    print('  c=%.1f: gain/(K w) = %.6f'%(c,ratio(al,x,B,f,c)))
mn=np.inf
for it in range(200000):
    c=rng.uniform(.1,1); K=4/c**2; m=rng.integers(1,7); cx=it%2; al=10**rng.uniform(-1.5,0,m); B=rng.random(m)<.6
    if not B.any(): continue
    x=np.where(B,al*rng.random(m)**.3,K*al*10**rng.uniform(-1.5,.5,m))*np.exp(2j*np.pi*rng.random(m)*(1 if cx else 0))*rng.choice([-1,1],m)
    f=np.abs(rng.normal(size=m))*np.where(B,al,rng.random()*2); f/=np.linalg.norm(f)*(1+rng.random()*.1); b=np.where(B,al,0); b/=np.linalg.norm(b)
    s=(b*f).sum()
    if s<c: c=s; K=4/c**2; x=np.where(B,x,x)
    f=f*(np.exp(2j*np.pi*rng.random(m)) if cx else rng.choice([-1,1],m)); r=ratio(al,x,B,f,c); mn=min(mn,r)
print('  random configurations with m<=6: minimum of gain/(K w) = %.4f (>= 1 is proved)'%mn)
