# Curated by Paata Ivanisvili
# Lemmas 3.1, 3.2, 4.1 (gap form), 4.2, 4.3 on l_p balls and on their intersections with a ball (isotropic by symmetry)
from lpcore import *
rng=np.random.default_rng(11)
for n in (5,6):
    D=Dim(n); m=120000; Z=rng.normal(size=(m,n)); w=Z/np.linalg.norm(Z,axis=1)[:,None]; worst={}
    def upd(k,v): worst[k]=min(worst.get(k,9),v)
    for p in (1,1.2,1.5,2,3,6,np.inf):
        for cut in (None,.8):
            nr=lambda w:np.linalg.norm(w,ord=p,axis=1); R=1/nr(w[:20000]); mx=1/min(1,n**(1/p-.5)) if p!=np.inf else sqrt(n); mn=1/max(1,n**(1/p-.5)) if p!=np.inf else 1.
            cR=None if cut is None else mn+cut*(mx-mn)
            rho=lambda w: 1/nr(w) if cR is None else np.minimum(1/nr(w),cR)
            r=rho(w); s0=np.mean(r**(n-1))**(-1/(n-1)); rr=r*s0; N=np.mean(rr**n); lam=np.mean(rr**(n+2))/N; q=sqrt(lam/(n+2)); s=sqrt(lam)/N
            q1=1/(1-1/p) if p>1 and p!=np.inf else (np.inf if p==1 else 1.)
            U=rng.normal(size=(60,n)); U/=np.linalg.norm(U,axis=1)[:,None]; U[:n]=np.eye(n); U[n]=np.ones(n)/sqrt(n); U[n+1]=np.r_[1,1,np.zeros(n-2)]/sqrt(2)
            a=[]
            for u in U:
                G=Z[:80000]-np.outer(Z[:80000]@u,u); G/=np.linalg.norm(G,axis=1)[:,None]; a.append(np.mean((rho(G)*s0)**(n-1)))
            a=np.array(a); er=.012
            h=np.linalg.norm(U,ord=q1,axis=1)*s0 if cR is None else None
            upd('(b) rho>=r',rr.min()/sqrt(3*lam/(n+2))-1); upd('(b) rho<=R',sqrt((n+1)*lam/2)/rr.max()-1); upd('(c)',min(N-1,sqrt(lam)-N,(n+2)/3-lam)); upd('(d) low',(s*a).min()/D.Y-1+er); upd('(d) up',D.M/(s*a).max()-1+er)
            if h is not None: upd('(e)',(h/(D.chistar(s*a*(1-er))*q)).min()-1); upd('(b) h',min(h.min()/sqrt(3*lam/(n+2)),sqrt((n+1)*lam/2)/h.max())-1)
            for k in (3,4,6,8,12): upd('3.2(a) p=%d'%k,D.c(k)*lam**(k/2)*N/np.mean(rr**(n+k))-1+.01); upd('3.2(b) p=%d'%k,D.joint(k,s)*lam**(k/2)*N/np.mean(rr**(n+k))-1+.01)
            upd('3.2(a) p=1',np.mean(rr**(n+1))/(D.c(1)*sqrt(lam)*N)-1+.003); upd('3.2(b) p=1',np.mean(rr**(n+1))/(D.joint(1,s)*sqrt(lam)*N)-1+.003)
            if h is not None:
                hh=np.linalg.norm(w,ord=q1,axis=1)*s0
                for X in np.quantile(rr,(.5,.8,.95,.99)):
                    mu=np.mean(rr>X)
                    if mu<=0: continue
                    for yy in (.95*X,.85*X,.7*X):
                        for mb in (mu,min(1,2*mu),1.): upd('Lemma 4.3',np.mean(hh>=yy)-D.cap(D.capr(mb)+math.acos(yy/X))/mb*mu+.004)
    print('n=%d; relative margins (should be >=0, Monte Carlo tolerance included):'%n,{k:round(float(v),4) for k,v in worst.items()})
