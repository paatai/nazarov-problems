# Curated by Paata Ivanisvili
"""(1) Lemma 2.3 of the audit: f0=(x1x2+x2x3+x3x4-x4x1)/2 is +-1 valued, homogeneous of degree 2 on {-1,1}^4: (Q^{-1})'' >= 0 for all sigma, alpha.
(2) Proposition B: if sum_h A_h(x) q^h has no zeros in Re q>0 for all x, then E f (P_s u)^a P_s v <= e^{-ds}||f||_p||u||^a||v|| on T_d.
    Random test on {-1,1}^3 with u satisfying A1A2>=A0A3, and count how often random u satisfy it."""
import numpy as np, itertools
rng=np.random.default_rng(0)
def cube(n):
    pts=np.array(list(itertools.product([1,-1],repeat=n))); S=list(itertools.product([0,1],repeat=n)); W=np.array([[np.prod([p[i] for i in range(n) if s[i]] or [1]) for s in S] for p in pts],float); return pts,W,np.array([sum(s) for s in S])
pts,W,lev=cube(4); K=16; x=pts.T; f0=(x[0]*x[1]+x[1]*x[2]+x[2]*x[3]-x[3]*x[0])/2; assert set(f0)=={1.0,-1.0}
N=W @ np.diag(lev) @ W.T/K; assert np.allclose(N @ f0,2*f0); S=np.diag(f0); B=S @ N @ S-2*np.eye(K)
def fm(M,f):
    w,V=np.linalg.eigh(M); return V @ np.diag(f(w)) @ V.T
U=np.linalg.svd(np.ones((1,K)))[2][1:]; mn=1e9; loc=1e9
sech2=lambda y:1/np.cosh(y)**2
for a in (0.05,0.3,0.6,0.9,0.99,0.999):
    for s in (0.05,0.2,0.5,1,2,3):
        T,TB=fm(s*N,np.tanh),fm(s*B,np.tanh); Q=(1-a)*np.eye(K)+a*T+TB
        Q1=a*fm(N,lambda y:y*sech2(s*y))+fm(B,lambda y:y*sech2(s*y)); Q2=a*fm(N,lambda y:-2*y*y*np.tanh(s*y)*sech2(s*y))+fm(B,lambda y:-2*y*y*np.tanh(s*y)*sech2(s*y))
        q,q1,q2=(U @ M @ U.T for M in (Q,Q1,Q2)); e=np.linalg.eigvalsh(q)[0]; assert e>0
        L=np.linalg.inv(np.linalg.cholesky(q)); mn=min(mn,np.linalg.eigvalsh(L @ (2*q1 @ np.linalg.inv(q) @ q1-q2) @ L.T)[0])
        loc=min(loc,np.linalg.eigvalsh(U @ (fm(N,lambda y:np.exp(2*s*y))-a*fm(B,lambda y:np.exp(-2*s*y))-(1-a)*np.eye(K)) @ U.T)[0])
print("noncommuting: ||[N,B]|| = %.3f ; min generalized eigenvalue of (Q^-1)'': %.3e ; min eigenvalue of e^{2sA}-a e^{-2sB}-(1-a): %.3e"%(np.linalg.norm(N @ B-B @ N),mn,loc))
pts,W,lev=cube(3); K=8; dist=np.array([[int((p!=q).sum()) for q in pts] for p in pts]); good=0; worst=-1e9
for it in range(4000):
    u=np.exp(rng.normal(size=K)*rng.choice([.5,1,3])); A=np.array([[u[dist[i]==h].sum() for h in range(4)] for i in range(K)]); ok=np.all(A[:,1]*A[:,2]>=A[:,0]*A[:,3]); good+=ok
    if not ok: continue
    d=rng.integers(1,4); a=rng.uniform(0,1); p=2/(1-a) if a<0.995 else 400; a=1-2/p; s=rng.uniform(.05,2); P=(W*np.exp(-s*lev)) @ W.T/K
    c=rng.normal(size=K)*(lev>=d); f=W @ c; r=np.linalg.norm(P @ (f*(P @ u)**a))/np.sqrt(K)/(np.max(abs(f))*np.mean((abs(f)/np.max(abs(f)))**p)**(1/p))/(np.sqrt(np.mean(u*u))**a)*np.exp(d*s); worst=max(worst,r)
print("n=3: %d of 4000 random u satisfy the zero-free condition; max of quotient*e^{ds} = %.6f (<=1)"%(good,worst))
