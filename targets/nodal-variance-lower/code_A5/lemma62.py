# Curated by Paata Ivanisvili
# numerical test of Lemma 6.2: random points on the sphere at mutual distance >= 9/nu (also from antipodes), kernel P_n
import numpy as np
from scipy.special import eval_legendre
rng=np.random.default_rng(3); worst=0
for n,m in ((60,30),(120,60),(120,200),(240,120),(240,400)):
    nu=np.sqrt(n*(n+1)); pts=[]
    while len(pts)<m:
        x=rng.normal(size=3); x/=np.linalg.norm(x)
        if all(min(np.arccos(np.clip(x@q,-1,1)),np.arccos(np.clip(-x@q,-1,1)))*nu>=9 for q in pts): pts.append(x)
        if len(pts)<m and rng.random()<1e-5: break
    X=np.array(pts); k=len(X); Ga=eval_legendre(n,np.clip(X@X.T,-1,1)); np.fill_diagonal(Ga,1)
    E=np.sum(Ga**2)-k; g,V=np.linalg.eigh(Ga); ok=(g>=.5)&(g<=1.5); P=V[:,ok]@V[:,ok].T; Gi=V[:,ok]@np.diag(1/g[ok])@V[:,ok].T
    d=rng.choice([-1.,1.],size=k); D=np.diag(d); PDP=P@D@P
    HS2=np.trace(PDP@Gi@PDP@Ga)                         # |G|_HS^2
    M=Gi@PDP; op2=np.max(np.linalg.eigvals(PDP@Gi@Ga@Gi@PDP@Ga).real)  # |G|_op^2 (non-zero spectrum of G*G)
    A=PDP@Ga; e=np.diag(A)-d; ep=np.diag(PDP@Ga@PDP)
    Y=rng.normal(size=(200,3)); Y/=np.linalg.norm(Y,axis=1)[:,None]; K=eval_legendre(n,np.clip(X@Y.T,-1,1))
    c=PDP@Gi@K; v=np.sum(c*(Ga@c),0); q=np.max(v/(6*np.sum(K**2,0)))
    print(f"n={n} k={k}: E={E:.1f} (k^2/(2n+1)={k*k/(2*n+1):.1f}); rank(1-P)={k-ok.sum()} <= 4E; |G|_op={np.sqrt(op2):.3f}<=1.732; |G|_HS^2/(3k)={HS2/(3*k):.3f}; sum|e_p|/(5 sqrt(kE))={np.sum(abs(e))/(5*np.sqrt(k*E)):.3f}; max|e_p|={abs(e).max():.2f}; e' in [{ep.min():.2f},{ep.max():.2f}]; max E|Gf(x)|^2/(6 sum K^2)={q:.3f}")
