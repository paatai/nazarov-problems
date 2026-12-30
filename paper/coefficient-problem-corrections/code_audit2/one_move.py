# Curated by Paata Ivanisvili
# Section 3 of coefficient-problem-corrections: the answer of the opponent, carried out literally for states given by
# divisible masses (limit m -> infinity: no rounding, both signs with half of the mass). S is a free parameter >= 1 here,
# so few levels are enough; rho_K = lambda/20 in place of 1/2 (Section 3.4 uses only rho_k <= rho_{k+1}/32 and kappa). Checked: existence of H_k, Q_k (chosen in the least favourable order), the price <= eta^2 b^2,
# (3.4), (3.6), and N_k >= rho_k-type conclusions for all kinds of levels.
import numpy as np
from fractions import Fraction
def setup(eta,K,S):
    lam=eta**2/30; c4=eta**4/9000; t=0.5*(1+lam)**np.arange(K+1); kap=c4/S**2; rho=[lam/20]   # small top mass: then every level can be critical
    for _ in range(K): rho.append(kap*rho[-1]**2)
    return lam,c4,t,kap,np.array(rho[::-1])
f=lambda y,tk: np.maximum(0,1-(y/tk)**2)
def move(x,mu,beta,eta,K,S,rng,bad):
    lam,c4,t,kap,rho=setup(eta,K,S); b=np.sqrt((mu*beta**2).sum()); n=np.array([(mu*f(x,tk)).sum() for tk in t])
    assert (n>=rho*(1-1e-12)).all()
    low=[k for k in range(K) if b*b>lam/4*rho[k+1]*t[k]**2]; k0=len(low); assert low==list(range(k0))
    act=[k for k in range(k0,K) if b>rho[k]*t[k]**2/(3*S)]; 
    if any(k>k0+1 for k in act): bad['active']+=1
    X=[x];M=[mu.copy()];free=mu.copy();price=0.0; parts=[]          # parts: (x,mass,w)
    def take(mask,mass,wfun,order):
        nonlocal price
        got=0.0
        for j in order:
            if mask[j] and free[j]>0 and got<mass:
                q=min(free[j],mass-got); free[j]-=q; got+=q; w=wfun(x[j]); parts.append((x[j],q,w)); price+=q*(w-beta[j])**2
        return got>=mass*(1-1e-9)
    for k in range(k0):
        order=np.lexsort((rng.random(len(x)),-np.abs(x-beta)))      # expensive indices first
        if not take((x<t[k+1])&(beta**2<=4*b*b/rho[k+1]),5*rho[k],lambda y:y,order): bad['H']+=1
    guarded=[]
    for k in act:
        if n[k]>=2*rho[k]+9/4*b*b/t[k]**2: continue
        order=np.lexsort((rng.random(len(x)),-np.abs(2*lam*t[k]-beta)))
        if not take((x<t[k+1])&(f(x,t[k])<=lam)&(beta<=4*lam*t[k]),3*b*b/(lam*t[k]**2),lambda y,k=k:2*lam*t[k],order): bad['Q']+=1
        guarded.append(k)
    if price>eta**2*b*b*(1+1e-9): bad['price']+=1
    xs=np.concatenate([x,[p[0] for p in parts]]); ms=np.concatenate([free,[p[1] for p in parts]]); ws=np.concatenate([beta,[p[2] for p in parts]])
    for k in range(K+1):
        N=(ms*0.5*(f(xs+ws,t[k])+f(xs-ws,t[k]))).sum()
        if k<k0 and N<2.5*rho[k]*(1-1e-9): bad['3.4']+=1
        if k in guarded and N<n[k]*(1-1e-9): bad['3.6']+=1
        if k>=k0 and N<n[k]-9/4*b*b/t[k]**2-1e-15: bad['3.2']+=1
        if k in act and N<min(2*rho[k],n[k])*(1-1e-9): bad['inv']+=1
    return k0,act,guarded,price/(eta*b)**2
rng=np.random.default_rng(1); bad=dict.fromkeys(['active','H','Q','price','3.4','3.6','3.2','inv'],0); stat={}; crit=0
for trial in range(120000):
    eta=float(rng.choice([0.5,0.3,0.1])); K=int(rng.integers(2,5)) if eta>.2 else int(rng.integers(2,4)); S=float(rng.choice([1.0,1.5,5.0])); lam,c4,t,kap,rho=setup(eta,K,S)
    x=[];mu=[]
    for k in range(K+1):                                             # shell t_{k-1} <= x < t_k; n_k = theta*rho_k, theta in [1,3]
        X=np.array(x);M=np.array(mu); cur=(M*f(X,t[k])).sum() if x else 0.0; target=rho[k]*(1+2*rng.random()*(rng.random()<.8))
        if cur>=target: continue
        fmax=1.0 if k==0 else float(f(t[k-1],t[k])); fv=fmax*np.where(rng.random(4)<.6,10**rng.uniform(-3,0,4),rng.random(4)); w=rng.random(4)+.01
        y=t[k]*np.sqrt(1-fv); x+=list(y); mu+=list(w*(target-cur)/(w*fv).sum()*(1+1e-6))
    s=sum(mu)
    if s>0.9: continue
    x+=[t[K]*(1+lam*rng.random()),t[K]*(2*rng.random()+1)]; mu+=[(1-s)/2]*2; x=np.array(x);mu=np.array(mu)
    i=int(rng.integers(K+2)); top=t[min(i,K)]
    kind=rng.integers(4)
    if kind==0: beta=np.where(x<top*(1+1e-12),(top*(1+lam*rng.random())-x)*rng.choice([1,1,2]),0)
    elif kind==1: beta=np.where(x<top*(1+1e-12),2*top,0)
    elif kind==2: beta=np.where(np.abs(x/top-1)<3*lam,10**rng.uniform(-3,0.3)*lam,0)*rng.random(len(x))
    else: beta=10**rng.uniform(-6,0.3,len(x))
    if rng.random()<.6:                                              # prescribed cost: near the borders of the kinds of levels
        b0=np.sqrt((mu*beta**2).sum())
        if not b0>1e-150: continue
        k=int(rng.integers(K)); lo=rho[k]*t[k]**2/(3*S); hi=np.sqrt(lam/4*rho[k+1])*t[k]; beta=beta*(lo*(hi/lo)**rng.uniform(-.2,1.2))/b0
    b=np.sqrt((mu*beta**2).sum())
    if not 1e-150<b<=S: continue
    k0,act,g,pr=move(np.repeat(x,3),np.repeat(mu/3,3),np.repeat(beta,3),eta,K,S,rng,bad)
    key=(k0,len(act),len(g)); stat[key]=max(stat.get(key,(0,0))[0],pr),stat.get(key,(0,0))[1]+1
print('violations',bad); print('(number of low levels, active, guarded by Q_k): max price/(eta b)^2, number of trials')
for k in sorted(stat): print(k,'%.3f'%stat[k][0],stat[k][1])
