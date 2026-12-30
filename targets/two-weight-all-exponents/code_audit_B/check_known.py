# Curated by Paata Ivanisvili
# n017 B, further examples with known behaviour, n=2, k=(x1-y1)/|x-y|^3.
# (a) sigma=w=Lebesgue measure on a grid (R_1 is bounded); (b) products sigma_1 x dx2, w_1 x dx2 against the Hilbert transform sigma_1 -> w_1 (kernel 2/(x1-y1)); (c) parallel lines x1=0, x1=h: positive kernel h/(h^2+u^2)^(3/2).
# rho=N^2/(B^2+B*^2) with tests on squares, deg<=4.
import numpy as np
from check_plane import evaluate,EXPO,test,AP
rng=np.random.default_rng(3)
def fam(l0,c0,m): return [(c0+rng.uniform(-.5,.5,2),2.**-rng.uniform(-1,5)) for _ in range(m)]+[(c0,2.5),(c0,1.01),(c0,.5)]
print('(a) grid m x m:  N^2, rho, N^2/A_P')
for m in (10,14,18):
    g=(np.arange(m)+.5)/m; X,Y=np.meshgrid(g,g,indexing='ij'); P=np.stack([X.ravel(),Y.ravel()],1); w=np.full(m*m,1/m**2); e=evaluate(P,P,w,w,fam(1,np.array([.5,.5]),60)); print('   m=%2d  %.2f  %.2f  %.2f'%(m,e[0],e[0]/e[1],e[0]/e[2]))
print('(b) products, 6 points in x1, an interval of length 2, 8, 32 in x2: N(R_1)^2 against N(H)^2, H the kernel 2/(x1-y1) between sigma_1, w_1')
for case in range(4):
    K=6; a=np.sort(rng.uniform(0,1,K)); b=np.sort(rng.uniform(0,1,K)); gap=np.abs(a[:,None]-b[None]).min(); s1=np.exp(rng.normal(0,1,K))*.1; w1=np.exp(rng.normal(0,1,K))*.1; H=np.sqrt(w1)[:,None]*2/(a[:,None]-b[None])*np.sqrt(s1)[None]; r=[]
    for Lx in (2.,8.,32.):
        n2=160; h=Lx/n2; u=(np.arange(-n2+1,n2))*h; d=a[:,None]-b[None]                                  # exact cell integrals of the kernel in x2: d/(d^2+u^2)^(3/2) -> [u/(|d|sqrt)]/|d| sign
        F=lambda v: np.sign(d)[:,:,None]*v/np.sqrt(d[:,:,None]**2+v**2)/np.abs(d)[:,:,None]; T=F(u+h/2)-F(u-h/2); Tm=np.zeros((K*n2,K*n2)); idx=np.arange(n2)[:,None]-np.arange(n2)[None]+n2-1
        for i in range(K):
            for j in range(K): Tm[i*n2:(i+1)*n2,j*n2:(j+1)*n2]=T[i,j][idx]*np.sqrt(w1[i]*s1[j])
        r.append(np.linalg.norm(Tm,2)**2)
    print('   N(H)^2=%.3f;  N(R_1)^2 for x2-length 2, 8, 32: %s'%(np.linalg.norm(H,2)**2,' '.join('%.3f'%x for x in r)))
print('(c) parallel lines at distance h=1, unit-scale masses: N^2, rho with indicators and with deg<=4 on intervals')
for case in range(4):
    K=30; y=np.sort(rng.uniform(0,30,K)); x=np.sort(rng.uniform(0,30,K)); sg=np.exp(rng.normal(0,1.5,K)); w=np.exp(rng.normal(0,1.5,K)); P=np.stack([np.ones(K),x],1); Q=np.stack([np.zeros(K),y],1)
    S=[(np.array([.5,(p+q)/2]),max(abs(p-q),1)*1.001) for p in np.concatenate([x,y])[::3] for q in np.concatenate([x,y])[::3]]; e=evaluate(P,Q,sg,w,S)
    M=np.sqrt(w)[:,None]/(1+(x[:,None]-y[None])**2)**1.5*np.sqrt(sg)[None]; b0=max(((M[:,(np.abs(y-c[1])<=l/2)] @ np.sqrt(sg[np.abs(y-c[1])<=l/2]))**2).sum()/max(sg[np.abs(y-c[1])<=l/2].sum(),1e-300) for c,l in S)+max(((M.T[:,(np.abs(x-c[1])<=l/2)] @ np.sqrt(w[np.abs(x-c[1])<=l/2]))**2).sum()/max(w[np.abs(x-c[1])<=l/2].sum(),1e-300) for c,l in S)
    print('   N^2=%.3f  rho(indicators)=%.2f  rho(deg 4)=%.2f  N^2/A_P=%.2f'%(e[0],e[0]/b0,e[0]/e[1],e[0]/e[2]))
