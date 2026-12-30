# Curated by Paata Ivanisvili
# L2 version for unions of intervals: ratio K_{Lambda,E}(T,T) / K_pol,[0,delta](1,1), maximize over Lambda, E (m intervals, |E|=delta), T in [0,1]
import sys, numpy as np
from flint import acb, arb, acb_mat, ctx
from scipy.optimize import minimize
ctx.prec=260
I=acb(0,1)
def K(lam,ivs,T):
    n=len(lam)
    G=acb_mat(n,n)
    for i in range(n):
        for j in range(n):
            d=arb(lam[j]-lam[i]) if False else arb(lam[j])-arb(lam[i])
            s=acb(0)
            for (a,b) in ivs:
                if i==j: s+=acb(arb(b)-arb(a))
                else:
                    # int_a^b e^{i d (t-T)} dt
                    m=(arb(a)+arb(b))/2-arb(T); h=(arb(b)-arb(a))/2
                    s+=acb(0,d*m).exp()*2*(d*h).sin()/d
            G[i,j]=s
    rhs=acb_mat(n,1,[acb(1)]*n)
    x=G.solve(rhs)
    r=acb(0)
    for i in range(n): r+=x[i,0]
    return r.real
def legendre(n,x):
    p=[arb(1),arb(x)]
    for k in range(1,n):
        p.append(((2*k+1)*arb(x)*p[k]-k*p[k-1])/(k+1))
    return p[:n]
def Kpol(n,delta):
    x=arb(2)/arb(delta)-1
    return sum((2*k+1)*p*p for k,p in enumerate(legendre(n,x)))/arb(delta)
def decode(z,n,m,delta,freeT):
    lamg=np.abs(z[:n-1])+1e-3
    lam=[0.0]
    for g in lamg: lam.append(lam[-1]+float(g))
    w=np.exp(np.clip(z[n-1:n-1+m],-12,12)); w=w/w.sum()*delta
    g=np.exp(np.clip(z[n-1+m:n-1+2*m+1],-12,12)); g=g/g.sum()*(1-delta)
    ivs=[];x=0.0
    for i in range(m):
        x+=g[i]; ivs.append((x,x+w[i])); x+=w[i]
    T=1.0
    if freeT: T=0.5*(1+np.tanh(z[-1]))
    return lam,ivs,T
def run(n,m,delta,freeT,tries,seed):
    rng=np.random.default_rng(seed)
    base=Kpol(n,delta)
    dim=n-1+2*m+1+(1 if freeT else 0)
    best=(0,None)
    def f(z):
        lam,ivs,T=decode(z,n,m,delta,freeT)
        try: v=float((K(lam,ivs,T)/base).mid())
        except Exception: return 0.0
        if not np.isfinite(v) or v<0: return 0.0
        return -np.log(v+1e-300)
    for tr in range(tries):
        z=np.concatenate([rng.uniform(0.1,12,size=n-1)*rng.choice([0.2,1,2]),rng.normal(size=2*m+1),rng.normal(size=1 if freeT else 0)])
        r=minimize(f,z,method='Nelder-Mead',options=dict(maxiter=400,xatol=1e-3,fatol=1e-6))
        if best[1] is None or -r.fun>best[0]:
            best=(-r.fun,r.x)
    lam,ivs,T=decode(best[1],n,m,delta,freeT)
    print('n',n,'m',m,'delta',delta,'freeT',freeT,'max log-ratio %.6f'%best[0],'per degree %.5f'%(best[0]/(2*(n-1))),'lam',np.round(lam,3),'E',[tuple(np.round(i,3)) for i in ivs],'T',round(T,3)); sys.stdout.flush()
if __name__=='__main__':
    for n in (2,3,4):
        for delta in (0.7,0.3,0.05):
            for m in (2,3):
                run(n,m,delta,True,6,n*100+m)
