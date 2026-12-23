# Proposition 4.1, p >= 2: max(F-h)/(n^2 D^theta lam)
from graphs import *
rng=np.random.default_rng(7); T0=time.time()
fams={'path':[path(L) for L in (5,10,20,40)],'clique+path':[cliqpath(m,m) for m in (4,8,16,28)],'cliques':[manycl(d,k,L) for d,k,L in((3,4,12),(6,3,18),(6,6,36))],'accordion':[accordion(m,d,L) for m,d,L in((3,3,10),(4,4,18),(5,5,28))],'random':[rnd(rng) for _ in range(25)]}
for p in (2,2.2,2.5,2.8,3,3.5,5,8):
    out=[]
    for name,gs in fams.items():
        w=0;bad=0
        for g in gs:
            bv=rng.random(g.n) if name=='random' else np.zeros(g.n)
            st=np.full(g.n,.5) if name=='random' else np.zeros(g.n)
            h,e0=newton(g,p,bv,0.0,st) if name=='random' else (np.zeros(g.n),0.0)
            for lam in ((1.0,.01) if name=='random' else (1.0,)):
                F,e=newton(g,p,bv,lam,h+lam*g.nI**1.5)
                if e>1e-6*lam or e0>1e-9: bad+=1; continue
                w=max(w,(F-h).max()/(g.nI**2*g.D**theta(p)*lam))
        out.append('%s %.3f%s'%(name,w,'(%d unsolved)'%bad if bad else ''))
    print('p=%.1f  '%p+'  '.join(out),flush=True)
print('time %.0f s'%(time.time()-T0))
