# Curated by Paata Ivanisvili
# Test of Proposition 5.5 (a) (arbitrary base point, zeros on both sides; small gaps and small spread) and of Lemma 6.5; 60 digits. Evidence only.
import mpmath as mp, random, time
mp.mp.dps=60; random.seed(5)
def det_row(lam,t,x):
    n=len(lam); M=mp.matrix(n,n)
    for j in range(n):
        for k in range(n-1): M[k,j]=mp.expj(lam[j]*t[k])
        M[n-1,j]=mp.expj(lam[j]*x)
    return M
def val(lam,t,x): return abs(mp.det(det_row(lam,t,x)))
w1=w2=1e9; t0=time.time(); c=0
while time.time()-t0<150:
    m=random.randint(1,6); kind=random.random()
    if kind<.5: lam=[0]; 
    if kind<.5:
        for _ in range(m): lam.append(lam[-1]+random.choice([.65,random.uniform(.01,.65)]))
    else:
        S=.35*m*random.random(); lam=[0,S]+[random.choice([random.uniform(0,S),random.uniform(0,.01*S),S-random.uniform(0,.01*S)]) for _ in range(m-1)]
    lam=[mp.mpf(l)+mp.mpf(random.random())*mp.mpf(10)**-6 for l in lam]
    mode=random.random()
    t=[random.random()**(1 if mode<.4 else 6) for _ in range(m)]
    if mode>.7: t=[1-u for u in t]
    if mode>.9: t=[u if random.random()<.5 else 1-u for u in t]
    t=[mp.mpf(u)*(1-mp.mpf(10)**-5)+mp.mpf(random.random())*mp.mpf(10)**-5 for u in t]
    b=mp.mpf(random.random() if random.random()<.6 else random.choice([0,1])); x=mp.mpf(random.random() if random.random()<.7 else random.choice([0,1]))
    if min(abs(b-u) for u in t)<1e-6 or min(abs(x-u) for u in t)<1e-6: continue
    r=mp.log(val(lam,t,x)/val(lam,t,b))-sum(mp.log(abs(x-u)) for u in t); w1=min(w1,r/m); c+=1
    if b>=.5 and x<=b and kind>=.5:
        K1=sum(1 for u in t if u>b); r2=r+m*mp.log(b)+K1; w2=min(w2,r2/m)
print(c,'cases; smallest value of (log|q(x)/q(b)| - sum log|x-t_k|)/m: %.5f; Lemma 6.5 (must be >= 0): %.5f'%(w1,w2))
