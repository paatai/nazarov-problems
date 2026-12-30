# Curated by Paata Ivanisvili
# Anatomy of near-optimal systems for s(N): self terms and cross terms x (differences), y (sums).
import numpy as np, sys, time
import l2_search as Q
Q.M=1024; rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); T=float(sys.argv[3]); L=60
t=time.time(); b=0
while time.time()-t<T:
    r=Q.run(N,20+2*N,L,rng)
    if r[0]>b: b,V,U=r
M=Q.M; w=np.zeros(M,complex)
for u in U:
    for v in V: c=rng.normal()+.3j*rng.normal(); w[(u-v)%M]+=c; w[(v-u)%M]+=np.conj(c)
best=0
for k in range(30):
    for u in U:
        for v in V: c=rng.normal()+1j*rng.normal(); w[(u-v)%M]+=.3*c; w[(v-u)%M]+=.3*np.conj(c)
    w/=np.linalg.norm(w); val,w1,a,bh=Q.opt(V,U,w,N,200)
    if val>best: best=val; W=w1; A=a; B=bh
    w=W.copy()
x=np.arange(M); EU=np.exp(2j*np.pi*np.outer(x,np.array(U))/M); EV=np.exp(2j*np.pi*np.outer(x,np.array(V))/M)
al=EU @ A; be=EV @ np.conj(B.T)      # columns: alpha_i, beta_i
G=al*np.conj(be); X=(np.conj(G).T @ G).real/M; Y=(G.T @ G).real/M
print('N',N,'best',round(best,4),'check',round(float(np.mean(np.real(G.mean(1))**2)),4))
print('self |ab|^2',np.round(np.diag(X),2),' self Re a^2 b^-2',np.round(np.diag(Y),2))
off=~np.eye(N,dtype=bool); print('mean x offdiag',round(X[off].mean(),3),'mean y offdiag',round(Y[off].mean(),3))
if N<=6: print('x+y'); print(np.round(X+Y,2))
g=G.mean(1); print('law of Re g quantiles',np.round(np.quantile(g.real,[0,.05,.25,.5,.75,.95,1]),2))
