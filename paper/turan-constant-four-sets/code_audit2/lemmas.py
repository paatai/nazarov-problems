# Curated by Paata Ivanisvili
# Tests of Section 1.3(b), Lemma 2.2, Lemma 2.3, Lemma 3.3, Lemma 3.4 (paper turan-constant-four-sets)
import numpy as np
rng=np.random.default_rng(7)
def beta(d,n=200000):
    v=(np.arange(n)+.5)/n*d; return np.mean(-np.log(np.sin(np.pi*v/2)))
ds=np.linspace(.002,1,500); b=np.array([beta(d,20000) for d in ds])
print('1.3(b): min of beta-log cot(pi d/4) =',(b-np.log(1/np.tan(np.pi*ds/4))).min(),'; max of beta-log(2/d) =',(b-np.log(2/ds)).max(),'; d->0: 2e/pi=',2*np.e/np.pi,' exp(beta)*d at d=.002:',np.exp(b[0])*ds[0])
# Lemma 2.2
bad=0; worst=0
for it in range(300):
    m=rng.integers(1,7); N=rng.integers(m,40); fr=np.sort(np.concatenate([[0],rng.choice(np.arange(1,N),m-1,replace=False),[N]])) if m>1 else np.array([0,N])
    c=(rng.normal(size=m+1)+1j*rng.normal(size=m+1))*np.exp(rng.normal(size=m+1)*3)
    P=np.zeros(N+1,complex); P[fr]=c; w=np.roots(P[::-1]); ws=np.where(abs(w)>1,1/np.conj(w),w)
    t=rng.uniform(0,2*np.pi,400); z=np.exp(1j*t)
    V=lambda u: np.mean(u[:,None]/(u[:,None]-ws[None,:]),axis=1)
    Q=(c[None,:]*z[:,None]**fr[None,:]).sum(1); dQ=(1j*fr[None,:]*c[None,:]*z[:,None]**fr[None,:]).sum(1)
    q=abs(dQ)/(N*abs(Q)*abs(V(z)))
    bad+= (q>1+1e-6).sum()+(V(z).real<.5-1e-6).sum()
    y=10**rng.uniform(-2,1,400); worst=max(worst,(abs(V(np.exp(1j*(t-1j*y)))-1)*N*y/m).max())
print('Lemma 2.2: violations',bad,'; largest value of |V-1| S y/m =',worst)
# Lemma 3.3
def k(z): 
    z=z.astype(complex); return np.log(abs(z))-(((1-z)*np.log(1-z)+z*np.log(-z)).real-1)
s=np.exp(np.linspace(np.log(1e-4),np.log(1e6),400001)); L=np.log(s[1]/s[0])
v=[(np.maximum(k(s*np.exp(1j*ph)+0j),0).sum()*L,ph) for ph in np.linspace(1e-6,np.pi-1e-6,61)]
print('Lemma 3.3: largest integral =',max(v)); x=np.linspace(.5001,.9999,100000); print('Remark 4.1: max k =',k(x+1e-13j).max(),'at',x[np.argmax(k(x+1e-13j))])
# Lemma 2.3(b),(c): adversarial, weight = bathtub
def cost(fr,c,d,n=20001):
    t=(np.arange(n)+.5)/n; E=np.exp(1j*np.outer(t,fr)); Q=E @ c; dQ=E @ (1j*fr*c); f=np.log(2*abs(dQ)/(fr[-1]*abs(Q)+1e-300)+1e-300)
    f=np.sort(f)[::-1][:int(d*n)]; return np.maximum(f,0).sum()/n/d
for KK in (20,100,1000):
  for d in (.1,.5,1.):
    best=-9
    for st in range(12):
        m=rng.integers(1,6); S=KK*m; fr=np.concatenate([[0],np.sort(rng.uniform(0,S,m-1)),[S]]); c=rng.normal(size=m+1)+1j*rng.normal(size=m+1); val=cost(fr,c,d); sg=.5
        for it in range(150):
            c2=c*np.exp(sg*(rng.normal(size=m+1)+1j*rng.normal(size=m+1))); f2=fr.copy(); 
            if m>1: f2[1:-1]=np.sort(np.clip(fr[1:-1]+sg*rng.normal(size=m-1)*S*.1,S*1e-3,S*(1-1e-3)))
            v2=cost(f2,c2,d)
            if v2>val: val,c,fr=v2,c2,f2
            else: sg=max(sg*.97,1e-3)
        best=max(best,val)
    print(f'Lemma 2.3(b): S/m={KK} delta={d}: largest cost {best:.4f}, beta={beta(d):.4f}, excess {best-beta(d):+.4f}')
