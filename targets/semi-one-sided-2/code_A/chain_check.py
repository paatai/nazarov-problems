# Curated by Paata Ivanisvili
# Numerical check of Theorem 1 for the head {N-2^j}. Evidence only, not used in the proof.
# f = c_0 + sum_j a_j e(-k_j x) + sum_{m<=tail} c_m e(mx) on a grid of M points; maximize |c_0| subject to
# int_F|f|^2 + rho^2 int_{T\F}|f|^2 <= 2 rho^2, which is implied by int_F|f|^2<=rho^2 and int|f|^2<=1.
import numpy as np
rng=np.random.default_rng(1)
def worst(ks,beta,rho,M=1024,tail=160,trials=3,arcs=20):
    x=np.arange(M)/M; best=0
    fr=[0]+[-k for k in ks]+list(range(1,tail+1)); A=np.exp(2j*np.pi*np.outer(x,fr))/np.sqrt(M)
    for t in range(trials):
        B=np.zeros(M,bool)
        if t==0: B[:int(beta*M)]=True
        else:
            L=max(1,int(beta*M/arcs))
            for s in rng.choice(M//L,int(beta*M/L),replace=False): B[s*L:(s+1)*L]=True
        w=np.where(B,rho**2,1.0); G=(A.conj().T*w)@A; e=np.zeros(len(fr)); e[0]=1
        best=max(best,np.sqrt(abs(np.linalg.solve(G,e)[0])*2)*rho)
    return best
ok=True
for beta in (0.1,0.25):
    for rho in (1e-2,1e-3,1e-4):
        out=[]
        for n in (1,2,4,6,8):
            v=worst([2**j for j in range(1,n+1)],beta,rho); bd=2**.5*(3*n*rho**(1-2*beta))**(1-beta); ok&=(v<=max(bd,1)); out.append('n=%d %.1e (%.1e)'%(n,v,bd))
        print('beta',beta,'rho',rho,'| value (bound):',', '.join(out))
print('all below the bound:',ok)
