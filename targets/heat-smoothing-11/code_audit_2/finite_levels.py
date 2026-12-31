# Curated by Paata Ivanisvili
# FINITE_LEVELS: Theorem F (a), low energy lemma, (b); Lemma 1; Theorem 2 (field, polynomial q in exact arithmetic of 40 digits, random two-level functions)
import numpy as np, mpmath as mp
mp.mp.dps=40
rng=np.random.default_rng(5); W_=dict(Fa=0,low=0,Fb=9,L1=9,L1id=0,T2field=9,T2=9,T2chain=9)
def chain(n):
    pi=rng.dirichlet(np.ones(n)*rng.choice([.5,2])); W=np.triu(np.exp(rng.normal(size=(n,n))*rng.choice([0,1,2])),1); W=W+W.T; N=(np.diag(W.sum(1))-W)/pi[:,None]; S=np.sqrt(pi)[:,None]*N/np.sqrt(pi)[None,:]; lam,V=np.linalg.eigh((S+S.T)/2); return pi,W,lam,V/np.sqrt(pi)[:,None]
x=(1+mp.sqrt(3))/4; a=mp.sqrt(x); k=(1-x*x)/(mp.sqrt(3)*a**3); w3=mp.expjpi(mp.mpf(1)/3)
def Q(t,r): W=a+1j*k*t; WL=a+r*t*(a+1j*k); return 1+r*t-2*abs(W)**2*mp.re(w3*W*mp.conj(WL))
y=1-x*x; co=[y,y,y-2*y*y/(3*x*x),(y**3-y*y)/(3*x**4),y**3/(3*x**4)-y**4/(9*x**6)]; q=lambda t:sum(c*t**i for i,c in enumerate(co))
print("coefficients of q:",[mp.nstr(c,7) for c in co]," max |q-Q(t,1)| on a grid:",mp.nstr(max(abs(q(t)-Q(t,1)) for t in mp.linspace(-3,3,61)),3))
ts=mp.linspace(-4,4,4001); print("min q = %s at t = %s; min Q(t,r)-q(t) over r in {1.2,2,10}: %s"%(mp.nstr(min(q(t) for t in ts),8),mp.nstr(min(ts,key=q),5),mp.nstr(min(Q(t,r)-q(t) for t in ts[::20] for r in (1.2,2,10)),3)))
A,K=float(a),float(k)
for it in range(4000):
    n=rng.integers(3,9); pi,WW,lam,U=chain(n); E=lambda f:(pi*f).sum(); idx=np.sort(rng.choice(np.arange(1,n),size=rng.integers(1,n),replace=False)); L=len(idx); d=lam[idx[0]]; c=rng.normal(size=L)*np.exp(rng.normal(size=L)); f=U[:,idx] @ c; Nf=U[:,idx] @ (lam[idx]*c); P=lambda t:U[:,idx] @ (np.exp(-t*lam[idx])*c)
    p=rng.choice([2,2.5,3,4,6,10.]); nr=lambda g:E(abs(g)**p)**(1/p); t=5*L/d; W_['Fa']=max(W_['Fa'],nr(P(t))/nr(f),abs(P(t)).max()/abs(f).max(),E(abs(P(t)))/E(abs(f))); en=E(np.sign(f)*abs(f)**(p-1)*Nf); s=np.exp(rng.normal()*2)/d; W_['low']=max(W_['low'],nr(f-P(s))**p/(2**(p-1)*s*p*p/(4*(p-1))*en)); W_['Fb']=min(W_['Fb'],en*L/d/nr(f)**p/((4*(p-1)/p**2)*2**(1-2*p)/5))
    i,j=np.sort(rng.choice(np.arange(1,n),2,replace=False)); f=U[:,[i,j]] @ rng.normal(size=2); co2=[E(f*U[:,i]),E(f*U[:,j])]; W_['T2chain']=min(W_['T2chain'],E(f**3*(lam[i]*co2[0]*U[:,i]+lam[j]*co2[1]*U[:,j]))/(lam[i]*E(f**4)))
    m=rng.integers(1,5); w=rng.normal(size=m)+1j*rng.normal(size=m); z,z2=rng.normal(size=(2,m))*np.exp(rng.normal()); p=2+np.exp(rng.normal()*2); ph=np.arccos(1-2/p)*rng.choice([-1,1,rng.uniform(-1,1)]); h=lambda z:np.real(np.exp(1j*ph)*w.conj()*abs(w @ z)**(p-2)*(w @ z)); W_['L1']=min(W_['L1'],(z-z2) @ (h(z)-h(z2))/(np.linalg.norm(z-z2)*np.linalg.norm(h(z)-h(z2))))
    r=1+np.exp(rng.normal()*2); w=np.array([A,A+1j*K*(r-1)/r]); g=lambda z:z.sum()**3-2*np.real(np.exp(1j*np.pi/3)*w.conj()*abs(w @ z)**2*(w @ z)); z,z2=rng.normal(size=(2,2)); W_['T2field']=min(W_['T2field'],(z.sum()-z2.sum())*(z.sum()**3-z2.sum()**3)-(z-z2) @ (g(z)-g(z2))); W_['T2']=min(W_['T2'],((np.array([1,r])*z) @ g(z))/z.sum()**4)
print({k:float('%.5g'%v) for k,v in W_.items()}); print("needed: Fa<=.5 low<=1 Fb>=1 L1>=0 T2field>=0 T2>=.32 T2chain>=.32")
