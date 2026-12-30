# Curated by Paata Ivanisvili
# Lemma 2.2 of coefficient-problem-corrections against strong opponents, real and complex scalars.
# (1) pointwise: sup over the answers of the mean of P minus P + ||beta||^2/8 (Lagrange multiplier, exact up to the grid);
# (2) the whole fine step: total cost and number of moves against the bounds of the lemma.
import numpy as np
rng=np.random.default_rng(5)
def phi(t,eta):
    r=1/(1+2*eta**2); t=np.abs(t)
    return np.where(t<=r,r/2-t*t/2,np.where(t<=1,(1-t)**2/(4*eta**2),0.0))
def worst_answer(ax,beta,mu,eta,grid=401,span=None):
    # maximise sum mu*psi(|u|) subject to sum mu*(|u|-beta)^2 <= eta^2 ||beta||^2, for collinear u (worst case by (2.2))
    b2=(mu*beta**2).sum(); 
    if span is None: span=0.6
    z=np.linspace(-span,span,grid)[None,:]; w=np.maximum(beta[:,None]+z,0); zz=w-beta[:,None]
    val=0.5*(phi(ax[:,None]+w,eta)+phi(ax[:,None]-w,eta))
    lo,hi=0.0,1e4/eta**2
    for _ in range(70):
        lam=(lo+hi)/2; k=np.argmax(val-lam*zz**2,axis=1); e=(mu*zz[np.arange(len(ax)),k]**2).sum()
        if e>eta**2*b2: lo=lam
        else: hi=lam
    k=np.argmax(val-hi*zz**2,axis=1); return w[np.arange(len(ax)),k]
def run(eta,rho,m,cplx,mode,seed):
    rng=np.random.default_rng(seed); r=1/(1+2*eta**2)
    mu=rng.random(m)**2+1e-3; mu/=mu.sum(); low=np.zeros(m,bool); s=0
    for j in rng.permutation(m):
        if s+mu[j]<=rho: low[j]=True; s+=mu[j]
    x=np.where(low,rng.random(m)*(1 if mode%2 else 0.0),1+eta**2*3*rng.random(m)*(mode<2)+(mode>=2)*rng.random(m))
    xi=x*(np.exp(2j*np.pi*rng.random(m)) if cplx else rng.choice([-1,1],m)).astype(complex)
    cost=0;n=0;worst=-9
    while True:
        ax=np.abs(xi); B=ax<(1-eta**2)*r
        if mu[B].sum()<=rho**1.5: break
        beta=np.where(B,r-ax,0.0); b=np.sqrt((mu*beta**2).sum()); w=worst_answer(ax,beta,mu,eta)
        assert (mu*(w-beta)**2).sum()<=eta**2*b*b*(1+1e-9)
        if cplx and mode==3: ph=np.exp(1j*np.angle(xi)+1j*rng.random(m)*np.pi)   # directions not collinear
        else: ph=np.exp(1j*np.angle(xi))*rng.choice([-1,1],m)
        u=w*ph; P0=(mu*phi(ax,eta)).sum(); Pp=(mu*phi(np.abs(xi+u),eta)).sum(); Pm=(mu*phi(np.abs(xi-u),eta)).sum()
        worst=max(worst,((Pp+Pm)/2-P0)/(b*b)+1/8)     # must be <= 0 by (2.1)
        xi=xi+u if Pp<=Pm else xi-u
        cost+=b;n+=1
    return cost,6*eta**-2*rho**.25,n,8*eta**-4*rho**-.5,worst,mu[np.abs(xi)<1-3*eta**2].sum()<=rho**1.5
bad=0
for eta in (1/8,1/12,1/20):
    for cplx in (False,True):
        for mode in range(4):
            for rho in (0.3,0.05):
                c,C,n,N,w,ok=run(eta,rho,1500,cplx,mode,int(1e6*eta)+mode); bad+=not(c<=C and n<=N and w<=1e-6 and ok)
                if mode in (1,3): print(f'eta={eta:.3f} {"C" if cplx else "R"} mode {mode} rho={rho}: cost {c:.3f} <= {C:.1f}, moves {n} <= {N:.0f}, max of (2.1) {w:.4f}, end {ok}')
print('violations:',bad)
# Harder states: part of the mass below 1 lies in the convex zone [r,1], where phi''=1/(2 eta^2); the opponent uses it.
def zone(eta,share,m=4000,seed=1):
    rng=np.random.default_rng(seed); r=1/(1+2*eta**2); mu=np.full(m,1/m); k=int(.1*m); z=int(share*k)
    x=np.concatenate([(1-eta**2)*r*np.sqrt(rng.random(k-z)),r+(1-r)*rng.random(z)*.5,1+eta**2*rng.random(m-k)])
    B=x<(1-eta**2)*r; beta=np.where(B,r-x,0); b2=(mu*beta**2).sum(); w=worst_answer(x,beta,mu,eta,grid=4001,span=4*eta)
    return ((mu*.5*(phi(x+w,eta)+phi(x-w,eta))).sum()-(mu*phi(x,eta)).sum())/b2
print('zone states: change of the mean of P / ||beta||^2 (lemma: <= -0.125; its proof: <= -(1/4-eta))')
for eta in (1/8,1/12,1/20): print('eta=%.3f'%eta,['%.3f'%zone(eta,s) for s in (.2,.5,.8,.95)],'bound %.3f'%-(.25-eta))
