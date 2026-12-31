# Curated by Paata Ivanisvili
# P4 Theorem 4: psi = sin(pi g/(2w)) for |g|<=w, sgn outside, C = (pi/2w)^2+1; (i) e^{-tN}psi >= e^{-Ct}psi, (ii) final inequality for random multilinear f, n = 3; psi = sgn: s <= 1; Theorem 3 on the cube, n = 5
import numpy as np, itertools
from scipy.special import erf
rng=np.random.default_rng(4); G=np.linspace(-9,9,3601); dg=G[1]-G[0]; gam=np.exp(-G*G/2)*dg/np.sqrt(2*np.pi)
def law(w,m=40):      # half law of psi(g): nodes in (0,1], weights
    x,c=np.polynomial.legendre.leggauss(m); g=(x+1)*w/2; c=c*w/2*np.exp(-g*g/2)*2/np.sqrt(2*np.pi); y=np.append(np.sin(np.pi*g/2/w),1.); q=np.append(c,1-c.sum()); return y,q
n=3; S=[s for k in range(n+1) for s in itertools.combinations(range(n),k)]
for w in (.3,1.,2.):
    C=(np.pi/2/w)**2+1; psi=lambda g:np.where(abs(g)<w,np.sin(np.pi*np.clip(g,-w,w)/2/w),np.sign(g)); bad=9
    for t in (.01,.05,.2,1,3):
        for g in (.01*w,.3*w,.8*w,w,1.2*w,3*w): v=(psi(np.exp(-t)*g+np.sqrt(1-np.exp(-2*t))*G)*gam).sum(); bad=min(bad,v/(np.exp(-C*t)*psi(g)))
    y,q=law(w,14); y1=np.concatenate([y,-y]); q1=np.concatenate([q,q])/2; Y=np.stack(np.meshgrid(y1,y1,y1,indexing="ij")).reshape(3,-1); QQ=np.einsum("i,j,k->ijk",q1,q1,q1).ravel(); mono=np.array([np.prod(Y[list(s)],0) if s else np.ones(Y.shape[1]) for s in S]); rate=9
    for it in range(300):
        d=rng.integers(1,4); idx=[i for i,s in enumerate(S) if len(s)>=d]; c=rng.normal(size=len(idx))*np.exp(rng.normal(size=len(idx))); p=rng.choice([2,3,4,8.]); s=rng.choice([.01,.1,1]); nr=lambda s_:((abs((c*np.exp(-s_*np.array([len(S[i]) for i in idx]))) @ mono[idx])**p) @ QQ)**(1/p); rate=min(rate,np.log(nr(0)/nr(s))/(d*s)/(2/(C*p)))
    print("w",w,"C %.2f"%C,"min e^{-tN}psi/(e^{-Ct}psi) = %.4f (>=1)"%bad,"min observed rate/(2/(Cp)) = %.2f (>=1)"%rate)
s=np.linspace(1e-3,1,1000); t=-np.log(np.sin(np.pi/2*np.exp(-s))); print("psi = sgn: rho_t = (2/pi)arcsin e^{-t} = e^{-s}; min 2t/s^2 on (0,1] = %.3f, so exponent c = that number"%(2*t/s**2).min())
n=5; X=np.array(list(itertools.product([1,-1],repeat=n))); SS=[s for k in range(n+1) for s in itertools.combinations(range(n),k)]; H=np.array([np.prod(X[:,list(s)],1) if s else np.ones(2**n) for s in SS]).T; deg=np.array([len(s) for s in SS]); wmin=9
flip=[np.array([int(np.where((X==np.where(np.arange(n)==k,-x,x)).all(1))[0][0]) for x in X]) for k in range(n)]
for it in range(3000):
    d=rng.integers(1,n+1); r=rng.integers(0,d); f=H[:,deg>=d] @ (rng.normal(size=(deg>=d).sum())+1j*rng.normal(size=(deg>=d).sum())); Nf=H @ (deg*(H.T @ f)/2**n); R=H[:,deg<=r] @ (rng.normal(size=((deg<=r).sum(),2))*np.exp(rng.normal())); Sg=(R**2).sum(1); Ga=sum(((R-R[k])**2).sum(1) for k in flip)/4; a=(d-r)*(Sg*abs(f)**2).mean(); b=(Sg*np.conj(f)*Nf).real.mean()+(abs(f)**2*Ga).mean(); wmin=min(wmin,(b-a)/(abs(a)+abs(b)))
print("Theorem 3, n = 5: min (right-left)/(sum) = %.4f (>=0)"%wmin)
