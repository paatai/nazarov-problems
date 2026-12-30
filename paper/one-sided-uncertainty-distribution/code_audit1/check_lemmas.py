# Curated by Paata Ivanisvili
import numpy as np
rng=np.random.default_rng(3)
# 1. the sum in Step 4
taus=np.concatenate([np.linspace(1,60,200001),np.arange(1,61)]); best=max(((sum(1/k for k in range(int(np.ceil(t/2-1e-12)),int(np.floor(t+1e-12))+1) if k>=1)),t) for t in taus[::50].tolist()+list(range(1,61)))
print('sup of the sum over k:',best)
# 2. average harmonic measure of e_L, random sets E (many pieces)
def om(z,iv): x,y=z.real,z.imag; return sum(np.arctan((b-x)/y)-np.arctan((a-x)/y) for a,b in iv)/np.pi
def union(iv):
    iv=sorted(iv); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
w=0
for tr in range(40):
    n=rng.integers(1,8); le=rng.exponential(1,n); le*=0.0266/le.sum(); s=-rng.uniform(0,rng.choice([3,30]),n); E=[(a-l,a) for a,l in zip(s,le)]
    for z in [complex(-rng.uniform(0,3),10**rng.uniform(-3,0.5)) for _ in range(3)]:
        v=[]
        for L in np.linspace(1,2,400,endpoint=False)+0.00125:
            e=[]
            for a,b in E:
                for k in range(1,int(-a/L)+1): 
                    if a+k*L<0: e.append((a+k*L,min(b+k*L,0)))
            v.append(om(z,union(e)))
        w=max(w,np.mean(v)/(1.5*0.0266))
print('max of (average of om_z(e_L)) / (3/2|E|):',round(w,3))
# 3. two constants lemma and Lemma 2.2 for random functions in H^2(C_+)
t=np.concatenate([-np.logspace(-5,5,60001)[::-1],np.logspace(-5,5,60001)]); dt=np.gradient(t); worst=0; w2=0
for tr in range(300):
    m=rng.integers(1,6); p=-rng.uniform(-3,3,m)-1j*10**rng.uniform(-2,1,m); c=rng.normal(size=m)+1j*rng.normal(size=m)
    f=lambda z: sum(ci/(z-pi) for ci,pi in zip(c,p)); u=abs(f(t))
    z=complex(rng.uniform(-3,3),10**rng.uniform(-2,1)); P=z.imag/np.pi/((t-z.real)**2+z.imag**2)*dt
    a=np.sort(rng.uniform(-6,6,4)); S=((t>a[0])&(t<a[1]))|((t>a[2])&(t<a[3])); o=P[S].sum(); th=o*rng.uniform(0.05,1); pp=(P*u)[S].sum(); r=(P*u)[~S].sum()
    worst=max(worst,abs(f(z))/(2*pp**th*(pp+r)**(1-th)))
    y=np.logspace(-5,5,4001); lhs=np.sqrt(np.trapezoid(abs(f(1j*y))**2,y)); B=np.sqrt((u**2*dt).sum()); kap=np.sqrt((u**2*dt)[t<0].sum()); w2=max(w2,lhs/(2*kap**(7/16)*B**(9/16)))
print('Lemma 2.1: max quotient',round(worst,3),' Lemma 2.2 (E empty): max quotient',round(w2,3))
