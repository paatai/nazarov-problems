# Curated by Paata Ivanisvili
# n017 B, Theorem B1 / Corollary B2 for n=2, one Riesz transform k=(x1-y1)/|x-y|^3 (no truncation), discrete measures in the plane. Ratio rho=N^2/(B^2+B*^2), tests on 1_R q, deg q<=4=n+2,
# over a finite family of squares (so B is underestimated and rho overestimated), and N^2/A_P. Random multiscale sets, sets near a line x1=const, common points; then the masses are changed to make rho large.
import numpy as np, sys
rng=np.random.default_rng(7)
def cascade(K,depth,mode):
    P=np.zeros((K,2)); sel=[rng.choice(4,2,replace=False) for _ in range(depth)]
    for j in range(depth):
        c=rng.choice(sel[j],K) if mode=='cantor' else rng.integers(0,4,K); P[:,0]+=2.**-(j+1)*(c%2); P[:,1]+=2.**-(j+1)*(c//2)
    P+=rng.uniform(0,2.**-depth,(K,2)); 
    if mode=='slab': P[:,0]=.5+1e-3*P[:,0]
    return P
def nn(P): D=np.linalg.norm(P[:,None]-P[None],axis=2); np.fill_diagonal(D,9); return D.min(1)
EXPO=[(i,j) for i in range(5) for j in range(5-i)]
def squares(P,Q,m):
    S=[]; A=np.concatenate([P,Q])
    for _ in range(m): l=2.**-rng.uniform(-1,9); c=A[rng.integers(len(A))]+rng.uniform(-.5,.5,2)*l; S.append((c,l))
    D=np.linalg.norm(P[:,None]-Q[None],axis=2); D[D==0]=9
    for i in range(len(P)): j=D[i].argmin(); S.append(((P[i]+Q[j])/2,2.2*D[i,j]))        # squares around the closest pairs
    return S+[(np.array([.5,.5]),2.)]
def test(G,P,m,S):
    b=0
    for c,l in S:
        I=np.where(np.abs(P-c).max(1)<=l/2)[0]
        if len(I)==0: continue
        U=(P[I]-c)*2/l; V=np.stack([U[:,0]**i*U[:,1]**j for i,j in EXPO],1)*np.sqrt(m[I])[:,None]; q,s,_=np.linalg.svd(V,full_matrices=False); q=q[:,s>1e-9*s[0]]; b=max(b,np.linalg.eigvalsh(q.T @ G[np.ix_(I,I)] @ q)[-1])
    return b
def AP(P,Q,sg,w,S):
    d1=(P[:,None,0]-Q[None,:,0])**2; a=0
    for c,l in S:
        i=np.abs(P-c).max(1)<=l/2; j=np.abs(Q-c).max(1)<=l/2
        a=max(a,(w[i] @ d1[i] @ (sg/(l+np.linalg.norm(Q-c,axis=1))**6)) if i.any() else 0,((w/(l+np.linalg.norm(P-c,axis=1))**6) @ d1[:,j] @ sg[j]) if j.any() else 0)
    return a
def evaluate(P,Q,sg,w,S):
    D=P[:,None]-Q[None]; r=np.linalg.norm(D,axis=2); r[r==0]=np.inf; M=np.sqrt(w)[:,None]*D[:,:,0]/r**3*np.sqrt(sg)[None]; N2=np.linalg.norm(M,2)**2; return N2,test(M.T @ M,Q,sg,S)+test(M @ M.T,P,w,S),AP(P,Q,sg,w,S)
if __name__=='__main__': print('set, K: N^2/(B^2+B*^2) at start and after optimization of the masses; N^2/A_P')
for mode in () if __name__!='__main__' else ('uniform','cantor','slab','common points'):
    for K in (40,90):
        best=None
        for rep in range(2):
            P=cascade(K,7,'cantor' if mode=='common points' else mode); Q=P[rng.permutation(K)].copy() if mode=='common points' else cascade(K,7,mode); S=squares(P,Q,220 if K<60 else 160); w=nn(P)**2; sg=nn(Q)**2; e=evaluate(P,Q,sg,w,S); r0=e[0]/e[1]; r=r0
            for it in range(220 if K<60 else 90):
                h=1.0 if it%2 else .4; w1=w*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); s1=sg*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); e1=evaluate(P,Q,s1,w1,S)
                if e1[0]/e1[1]>r: w,sg,e,r=w1,s1,e1,e1[0]/e1[1]
            if best is None or r>best[1]: best=(r0,r,e[0]/e[2])
        print('  %-14s K=%3d: %.2f -> %.2f;  N^2/A_P = %.2f'%(mode,K,best[0],best[1],best[2])); sys.stdout.flush()
