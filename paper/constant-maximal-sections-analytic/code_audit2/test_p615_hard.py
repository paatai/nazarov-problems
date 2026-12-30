# Curated by Paata Ivanisvili
# Hard cases for Proposition 6.15 and Lemma 6.7:
# (1) f = f1 + tau f2 with f1 symmetric in u^perp (d_u f1 = 0 on C_u), tau -> 0: V_f is then much smaller than eps^2, and the RELATIVE error must stay O(eps).
# (2) one harmonic of high degree k at a fixed C^2-norm eps: (ratio-1)/eps must stay bounded in k.
# (3) complex f (as for complex directions g): |E_f(s_f) - V/2| / (eps r^-2 int |beta|^2), eps = bound of |f| on Q_r, must be bounded for r -> 0 (degree about 1/r).
import numpy as np
from bodies import *
from test_p615 import c2
rng=np.random.default_rng(5)
def sym(terms):
    "add the mirror image in u^perp: a -> (a1,..,-ad)"
    out=[]
    for c,a,k in terms:
        b=a.copy();b[-1]=-b[-1]; out+=[(c/2,a,k),(c/2,b,k)]
    return out
def run(T,X,W):
    K=Body(T); P,b=projection(K,X,W); b=b.real; V=(W*b*b).sum()-(W*b).sum()**2/W.sum(); M,s=critical(K,X,W,(W*b).sum()/W.sum()); return (P-M).real,V
print('(1) V_f << eps^2')
for d,m in ((3,60),(4,26)):
    X,W=sphere(d-1,m); f1=sym([(rng.normal()+1j*rng.normal(),null(rng,d),k) for k in (2,3,4) for _ in range(2)]); f2=[(rng.normal()+1j*rng.normal(),null(rng,d),k) for k in (2,3,5)]; n1=c2(f1,d);n2=c2(f2,d)
    for eps in (.1,.05):
        o=[]
        for tau in (1,.1,.01,.001):
            D,V=run([(c*eps/n1,a,k) for c,a,k in f1]+[(c*eps*tau/n2,a,k) for c,a,k in f2],X,W); o.append('%.4f (V/eps^2=%.1e)'%((D/(V/2)-1)/eps,V/eps**2))
        print('  d=%d eps=%.3g tau=1,.1,.01,.001: (ratio-1)/eps = %s'%(d,eps,'  '.join(o)),flush=True)
print('(2) high degree, eps = 0.05')
for d,m in ((3,240),(4,44)):
    X,W=sphere(d-1,m)
    for ks in ((4,5),(9,10),(18,19)) if d==4 else ((4,5),(9,10),(20,21),(40,41)):
        f=[(rng.normal()+1j*rng.normal(),null(rng,d),k) for k in ks for _ in range(2)]; n=c2(f,d); D,V=run([(c*.05/n,a,k) for c,a,k in f],X,W); print('  d=%d degrees %s: V/eps^2 = %.2e, (ratio-1)/eps = %.4f'%(d,ks,V/.05**2,(D/(V/2)-1)/.05),flush=True)
