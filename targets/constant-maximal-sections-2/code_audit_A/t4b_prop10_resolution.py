# Curated by Paata Ivanisvili
# Decide the residual spread of t4: which frequencies of T=grad g (x) grad g are nearly orthogonal to the line, and is the EXACT line mean
# (only frequencies parallel to u) constant? Exact mean: coefficient at frequency k nu_ij is B_k+2 m q_k, computed from raw pairs of modes.
import re
src=open('t4_prop10_A_modes.py').read(); i0=src.index("def mean("); exec(src[:i0])
import itertools
modes=[(i,j,k) for i in range(n) for j in range(n) if i!=j for k in range(1,Kmax+1)]           # k nu_ij, all signs through (i,j)<->(j,i)
XI=np.array([k*xi[i,j] for i,j,k in modes]); UU=np.array([u[i,j] for i,j,k in modes]); QQ=np.array([q[i,j,k] for i,j,k in modes])
for t in (0,7,20):
    i,j=I[t],J[t]; uu=u[i,j]; p=np.array([-uu[1],uu[0]])
    cp=XI @ p; cu=XI @ uu; w=QQ*(UU @ uu)
    big=np.nonzero(abs(QQ)>0.05)[0]
    S=cp[big][:,None]+cp[big][None]; Z=cu[big][:,None]+cu[big][None]; W=w[big][:,None]*w[big][None]
    exact=abs(S)<1e-9; near=(abs(S)<2e-3)&~exact&(abs(W)>1e-3)
    print("pair",(int(i),int(j)),"smallest |xi.p| of a non-parallel product frequency: %.2e"%np.min(np.where(exact,9,abs(S))),"; near-parallel weight %.2f"%abs(W[near]).sum())
    # exact Fourier coefficients in z of the exact line mean, by brute force over ALL pairs of modes
    freq=np.linalg.norm(xi[i,j]); coef=np.zeros(5)
    for a0 in range(len(modes)):
        s0=cp[a0]+cp; ok=np.nonzero(abs(s0)<1e-9)[0]
        kk=np.rint((cu[a0]+cu[ok])/freq).astype(int)
        for k in range(1,6): coef[k-1]+=w[a0]*np.sum(w[ok][kk==k])
    lin=np.array([2*m[t]*q[i,j,k] for k in range(1,6)])
    print("   B_k:",np.round(coef,6)," 2 m q_k:",np.round(lin,6)," sum:",np.array2string(coef+lin,precision=1))
