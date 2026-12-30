# Curated by Paata Ivanisvili
import numpy as np, sys
exec(open('test_lemma3.py').read().split("def mk(kind)")[0])
def search(W,delta,val_from,iters=350):
    mA=np.diff(W(grid)); best=9; bA=None
    def val(A):
        b=Adelta_measure(A,W,delta)
        return 9 if b<=1e-9 else val_from(mA[A].sum(),b,delta)
    s=rng.integers(0,4)
    if s==0: A=rng.uniform(size=n)<rng.uniform(0.8,0.99)
    elif s==1: A=np.arange(n)<rng.integers(n//2,n)
    elif s==2: A=np.arange(n)>=rng.integers(1,n//2)
    else: A=np.ones(n,bool); i=rng.integers(0,n-5); A[i:i+rng.integers(1,n//4)]=False
    v=val(A); T=0.01
    for it in range(iters):
        B=A.copy()
        for _ in range(rng.integers(1,3)): j=rng.integers(0,n); B[j]=~B[j]
        if rng.uniform()<0.3: B=np.roll(B,rng.choice([-1,1]))
        vb=val(B)
        if vb<v or rng.uniform()<np.exp(-(vb-v)/T): A,v=B,vb
        T*=0.98; 
        if v<best: best=v; bA=A.copy()
    return best,bA
def Wof(phi):
    t=np.linspace(0,1,4001); f=phi(t); w=np.exp(f-f.max()); cum=np.concatenate([[0],np.cumsum((w[1:]+w[:-1])/2)])*(t[1]-t[0]); return lambda x:np.interp(x,t,cum/cum[-1])
wc=wb=9; wbd=9
for trial in range(int(sys.argv[2])):
    d=10**rng.uniform(-1,2.5); 
    # (c): eps at the threshold, transversal needle, arbitrary N and slope
    eps=min(0.16,(1000*d)**-0.5); th0=rng.uniform(np.pi/4,3*np.pi/4); th1=th0+2*eps; u0,u1=1/np.tan(th1),1/np.tan(th0); N=int(10**rng.uniform(0.4,6)); 
    rho0=rng.uniform(0,1) if rng.uniform()<.3 else 1; sl=rng.normal()*rng.choice([1/N,3/N,30/N,1/np.sqrt(N)]); 
    rho=lambda t: np.maximum(1+sl*(t-0.5)*1.0,1e-300)
    phi=lambda t: d/2*np.log(1+(u0+(u1-u0)*t)**2)+(N-1)*np.log(rho(t))
    delta=rng.uniform(0.03,0.97); W=Wof(phi)
    v,_=search(W,delta,lambda a,b,de:a-(1-de*(1-b)-2.5*de*(1-b)**2) if b>=.68 else 9); wc=min(wc,v)
    # also how badly (D) itself can fail here
    v,_=search(W,delta,lambda a,b,de:a-b**de); wbd=min(wbd,v)
    # Lemma 6
    k=rng.uniform(-.25,.25,size=5); knots=np.linspace(0,1,5)
    sl_=lambda t:np.interp(t,knots,k); tt=np.linspace(0,1,4001); prim=np.concatenate([[0],np.cumsum((sl_(tt[1:])+sl_(tt[:-1]))/2)])*(tt[1]-tt[0])
    W=Wof(lambda t:np.interp(t,tt,prim)); v,_=search(W,delta,lambda a,b,de:a-b**de); wb=min(wb,v)
print("seed",sys.argv[1],"(c) min slack %.2e | Lemma 6 min slack %.2e | (D) on (c)-needles, min %.2e"%(wc,wb,wbd))
