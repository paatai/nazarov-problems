# Curated by Paata Ivanisvili
# Morse indices for the finite hard-disc model of dvm_shock.py and random fluxes J.  The index argument of Section 7.6 is consistent only if
# (number of Maxwellians with flux J) = 2 and dim W^u(M_-) = dim W^u(M_+) + 1; checked for xi f' = Q(f,f)/rho + kappa(M[f]-f), kappa = 0.01, and for kappa only (BGK).
import numpy as np
from scipy import sparse, optimize
from scipy.optimize import linprog
rng=np.random.default_rng(3); m=4
g=np.arange(-m,m)+0.5; X,Y=np.meshgrid(g,g,indexing='ij'); xi=X.ravel(); eta=Y.ravel(); K=len(xi); Phi=np.stack([np.ones(K),xi,xi**2+eta**2])
pairs={}
for i in range(K):
    for j in range(i+1,K): pairs.setdefault((xi[i]+xi[j],eta[i]+eta[j],xi[i]**2+eta[i]**2+xi[j]**2+eta[j]**2),[]).append((i,j))
I,J_,Kk,Ll,W=[],[],[],[],[]
for ps in pairs.values():
    for a in range(len(ps)):
        for b in range(a+1,len(ps)):
            (i,j),(k,l)=ps[a],ps[b]; I.append(i);J_.append(j);Kk.append(k);Ll.append(l);W.append(np.hypot(xi[i]-xi[j],eta[i]-eta[j])/len(ps))
I,J_,Kk,Ll,W=map(np.array,(I,J_,Kk,Ll,W)); Nc=len(W)
B=sparse.csr_matrix((np.concatenate([W,W,-W,-W]),(np.concatenate([I,J_,Kk,Ll]),np.tile(np.arange(Nc),4))),shape=(K,Nc))
def dQ(f): return (B@sparse.csr_matrix((np.concatenate([f[Ll],f[Kk],-f[J_],-f[I]]),(np.tile(np.arange(Nc),4),np.concatenate([Kk,Ll,I,J_]))),shape=(Nc,K))).toarray()
ev=[]; 
for a in g:
    for b in g[g>0]:
        e=np.zeros(K); e[(xi==a)&(abs(eta)==b)]=1/np.sqrt(2); ev.append(e)
ev=np.array(ev).T
flux=lambda f:(Phi*xi)@f
def index(M,kap,useQ):
    rho=M.sum(); L=((dQ(M)/rho if useQ else 0)+kap*(M[:,None]*(Phi.T@np.linalg.solve((Phi*M)@Phi.T,Phi))-np.eye(K)))/xi[:,None]
    Vt=np.linalg.svd((Phi*xi)@ev)[2]; N=ev@Vt[3:].T; w=np.linalg.eigvals(N.T@L@N).real; return int((w>1e-9).sum()),abs(w).min()
stat={}
for t in range(120):
    um=rng.uniform(0.8,3); Tm=10**rng.uniform(-0.7,0.6); al=np.array([0,um/Tm,-1/2/Tm]); al[0]-=np.log(np.exp(al@Phi).sum()); M0=np.exp(al@Phi); J=flux(M0)
    if J[0]<0.05: continue
    F=lambda p:(flux(np.exp(np.clip(p@Phi,-200,200)))-J)/abs(J)
    sols=[]
    for q in range(250):
        T=10**rng.uniform(-0.8,1.5)*rng.choice([1,1,1,-1]); u=rng.uniform(-1,1.3)*3; p0=np.array([0,u/T,-1/2/T]); e=p0@Phi; p0[0]=-e.max(); jj=flux(np.exp(p0@Phi))[0]; p0[0]+=np.log(J[0]/abs(jj)+1e-300)
        s=optimize.root(F,p0,tol=1e-12)
        if s.success and abs(F(s.x)).max()<1e-9 and not any(np.allclose(s.x,r,rtol=1e-4,atol=1e-6) for r in sols): sols.append(s.x)
    Ms=sorted([np.exp(p@Phi) for p in sols],key=lambda M:-np.sum(xi*M*np.log(M)))
    a=tuple(index(M,0.01,True)[0] for M in Ms); b=tuple(index(M,1.0,False)[0] for M in Ms)
    # hypothesis (3.1) of the first report: J = sum g_k phi_k with all g_k > 0  (maximise eps with g_k >= eps)
    r=linprog(np.r_[np.zeros(K),-1],A_eq=np.c_[Phi,np.zeros(3)],b_eq=J,A_ub=np.c_[-np.eye(K),np.ones(K)],b_ub=np.zeros(K),bounds=[(None,None)]*K+[(None,1)])
    key=("(3.1) holds" if -r.fun>0 else "(3.1) fails",len(Ms),a[0]-a[1] if len(a)==2 else a,b[0]-b[1] if len(b)==2 else b); stat[key]=stat.get(key,0)+1
print("(hypothesis (3.1), number of Maxwellians with flux J, k_- - k_+ for the collision model, k_- - k_+ for BGK): number of cases"); 
for k,v in stat.items(): print(k,":",v)
