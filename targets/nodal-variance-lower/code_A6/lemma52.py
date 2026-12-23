# Curated by Paata Ivanisvili
# numerical checks for A6: Lemma 5.2 (all bounds)
import numpy as np
from scipy.special import jv
rng=np.random.default_rng(1)
# g: spectral density uniform on the disc |xi|<=M0 (bounded, compact support): k(x)=2 J1(M0|x|)/(M0|x|)
M0=2.0
k=lambda r: np.where(r<1e-9,1.0,2*jv(1,M0*np.maximum(r,1e-9))/(M0*np.maximum(r,1e-9)))
def test(L,m):
    P0=[]; 
    while len(P0)<m:
        x=rng.uniform(0,L,2)
        if all(np.hypot(*(x-q))>=1 for q in P0): P0.append(x)
    X=np.array(P0); D=np.hypot(X[:,None,0]-X[None,:,0],X[:,None,1]-X[None,:,1]); Ga=k(D); n=len(X)
    E=np.sum(Ga**2)-n; g,V=np.linalg.eigh(Ga); ok=(g>=.5)&(g<=1.5); P=V[:,ok]@V[:,ok].T; Gi=(V[:,ok]/g[ok])@V[:,ok].T
    d=rng.choice([-1.,1.],n); De=np.diag(d); PDP=P@De@P
    r=.4; hs=[(0,0)]+[(r*np.cos(a),r*np.sin(a)) for a in np.arange(8)*np.pi/4]
    sb=np.zeros(n); ks=np.zeros((n,n))
    for h in hs:
        for p in range(n):
            x=X[p]+h; Kx=k(np.hypot(*(X-x).T)); v=PDP@Gi@Kx; v[p]-=d[p]*k(np.hypot(*h)); sb[p]=max(sb[p],v@Ga@v)
        ks=np.maximum(ks,abs(k(np.hypot(X[:,None,0]+h[0]-X[None,:,0],X[:,None,1]+h[1]-X[None,:,1]))))
    Es=np.sum(ks**2)-np.sum(np.diag(ks)**2)
    HS=np.trace(PDP@Gi@PDP@Ga); W=PDP@Gi-De; s=np.trace(W.T@Ga@W)
    print(f"L={L} n_I={n}: E={E:.2f} E*={Es:.2f}; |G|_HS^2/(3n)={HS/(3*n):.3f}; sum sup b_p^2={sb.sum():.2f} vs E+E*={E+Es:.2f}; sum <Gamma w_p,w_p>={s:.2f} <= 18E={18*E:.2f}; tr((1-P)Gamma)={np.trace((np.eye(n)-P)@Ga):.2f} <= 6E={6*E:.2f}")
for L,m in ((20,20),(40,40),(40,120),(60,200)): test(L,m)
