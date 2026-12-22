# Proposition 7.2: the inequality for one update, and max(f-h) at the time 2*kappa*n*delta/lam (A = 1; F <= h + delta/4 is checked)
# Lemma 10.2: smallest value of sum(Delta_u)*Theta/E^(p/(p-1)) for random profiles with osc <= 1
from graphs import *
rng=np.random.default_rng(11); T0=time.time()
def barrier(g,p,bv,delta):
    h,e=newton(g,p,bv,0.0,np.full(g.n,.5)); lam=delta/(4*g.nI**2*g.D**theta(p)) if p>=2 else (delta/(4*g.nI**p*g.D))**(1/(p-1))
    F,e2=newton(g,p,bv,lam,h+lam*g.nI); return h,F,lam,max(e,e2/lam)
fam=[path(4),path(6),cliqpath(3,3),manycl(3,1,3)]
for p,kap in ((2,2.0),(2.5,2.0),(3,2.0),(5,3.0),(1.7,3.0)):
    wst=-1e9; runs=late=0; top=0.0
    for g in fam:
        bv=np.zeros(g.n); 
        for b in g.B: bv[b]=0.3
        h,F,lam,e=barrier(g,p,bv,1.0)
        if e>1e-6 or (F-h).max()>.25+1e-9: print('skipped',p,g.nI); continue
        T=int(2*kap*g.nI/lam)+1
        if T>40000: print('skipped: T =',T); continue
        for rep in range(3):
            f=F.copy(); f[g.I]+=1.0; f0=f.copy()
            for t in range(T):
                u=g.I[int(rng.integers(g.nI))]; nb=g.N[u]; mF=F[u]-lam; a=(mF-F[nb])/lam; q=(1+abs(a))**(p-2); q/=q.sum(); X=(f[nb]-F[nb])/lam; y=g.M(f,u,p); Y=(y-mF)/lam
                m=X.max(); d=kap*(Y-.25)-(kap*m+math.log((q*np.exp(np.maximum(kap*(X-m),-700))).sum())); wst=max(wst,d); f[u]=y
            runs+=1; v=(f-h).max(); top=max(top,v); late+=v>.5
    print('Prop 7.2  p=%.1f kappa=%.0f: %d runs to the final time, max log(lhs/rhs) = %.3f (<= 0), max(f-h) = %.4f, runs with max(f-h) > 1/2: %d'%(p,kap,runs,wst,top,late),flush=True)
for p in (1.3,1.7,2,2.4,2.8,3.5,6):
    w=1e9
    for tr in range(400):
        n=int(rng.integers(2,14)); q=rng.random()**2; e=[(u,int(rng.integers(0,u))) for u in range(1,n)]+[(a,b) for a in range(n) for b in range(a) if rng.random()<q]
        g=G(n,[],e); D=sum(len(x) for x in g.N)/n; f=rng.random(n)**(10**rng.uniform(-1,1)) if tr%2 else np.round(rng.random(n)*3)/3
        if tr%5==0: f=np.sort(f)
        E=sum(abs(f[u]-f[v])**p for u in range(n) for v in g.N[u])/2
        if E<=0: continue
        S=0
        for u in range(n):
            v=f[g.N[u]]; S+=(abs(f[u]-v)**p).sum()-(abs(pmean(v,p)-v)**p).sum()
        Th=n*D**theta(p) if p>=2 else (n*D)**(1/(p-1)); w=min(w,S*Th/E**(p/(p-1)))
    print('Lemma 10.2  p=%.1f min %.3f'%(p,w),flush=True)
print('time %.0f s'%(time.time()-T0))
