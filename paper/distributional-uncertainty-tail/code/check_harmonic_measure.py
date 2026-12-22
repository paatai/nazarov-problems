# Curated by Paata Ivanisvili
# numerical test of Lemma 3.1 with random unions of intervals
import numpy as np
rng=np.random.default_rng(5)
def om(z,ints):   # harmonic measure of a union of intervals
    x,y=z; s=0
    for (p,q) in ints:
        s+=(np.arctan((q-x)/y)-np.arctan((p-x)/y))/np.pi
    return s
def rand_set(a,lo,hi,m):
    L=rng.dirichlet(np.ones(m))*a
    # random disjoint placement
    free=(hi-lo)-a
    g=np.sort(rng.random(m))*free
    ints=[];off=0
    for i in range(m):
        p=lo+g[i]+off; ints.append((p,p+L[i])); off+=L[i]
    return ints
w1=1e9;w2=1e9
for t in range(60000):
    a=rng.uniform(1,60); m=rng.integers(1,6)
    # (i)
    x=rng.uniform(-a/2,a/2); y=10**rng.uniform(-2,1)
    E=rand_set(a,-a*rng.uniform(1.0001,3),0,m)
    left=om((x,y),[(-1e12,0)])-om((x,y),E)
    w1=min(w1,left/(np.arctan(y/(a+x))/np.pi))
    # (ii)
    x1=rng.uniform(-3,3); d=rng.uniform(0,a/3); x2=x1+d
    y1,y2=10**rng.uniform(-3,0,2)
    c=rng.uniform(1.0001,2.5); mid=(x1+x2)/2+rng.normal()*0.1*a*(rng.random()<0.5)
    E=rand_set(a,mid-c*a/2,mid+c*a/2,m)
    tot=(1-om((x1,y1),E))/y1+(1-om((x2,y2),E))/y2
    rhs=8/(np.pi*a)*(1+(d*d-5)/a**2)
    w2=min(w2,tot-rhs if rhs>0 else 1)
    if rhs>0: w2r=min(globals().get('w2r',9),tot/rhs); globals()['w2r']=w2r
print('min ratio (i)',w1,'  min diff (ii)',w2,' min ratio (ii)',w2r)
# equality case of (ii): E centred at the midpoint
for a,d in((30,2.5),(100,10),(300,3)):
    E=[(-a/2,a/2)]; z1=(-d/2,1.);z2=(d/2,1.)
    tot=(1-om(z1,E))+(1-om(z2,E)); print(a,d,tot,8/(np.pi*a)*(1+(d*d-5)/a**2),8/(np.pi*a)*(1+(d*d-4/3)/a**2))
