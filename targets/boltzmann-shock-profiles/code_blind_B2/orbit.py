# Connecting orbit of the finite model (evidence only): boundary value problem on [-L,L], implicit midpoint rule,
# stable part = 0 at the left end, unstable part = 0 at the right end, fluxes (1,1,e), one phase condition. Newton.
import re, functools, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
print=functools.partial(print,flush=True)
src=open('check_model.py').read()
exec(src[:src.index("rng=np.random.default_rng(0)")])
exec(src[src.index("# equilibria with fluxes"):src.index("for e in (")])
e=1.3; lam=np.array([1,1,e]); D=np.sqrt(25-16*e)
am,_=newton(start((5+D)/8,(5+D)/8*(3-D)/8,8/(5+D)),lam); ap,_=newton(start((5-D)/8,(5-D)/8*(3+D)/8,8/(5-D)),lam)
Em=np.exp(psi@am); Ep=np.exp(psi@ap)
def F(G):
    return coll(G)/(xi*h**3*G.sum())
def J(G):
    A=np.zeros((N,N)); G1=G[Q[:,1]];G0=G[Q[:,0]];G2=G[Q[:,2]];G3=G[Q[:,3]]
    for col,w in ((2,K*G3),(3,K*G2),(0,-K*G1),(1,-K*G0)): A+=np.bincount(Q[:,0]*N+Q[:,col],w,N*N).reshape(N,N)
    rho=h**3*G.sum(); f=coll(G)/(xi*rho)
    return A/(xi*rho)[:,None]-np.outer(f,np.full(N,h**3))/rho
def spaces(E):
    ev,V=np.linalg.eig(J(E).T)   # left eigenvectors
    return ev,V
def real_basis(V): 
    B=np.concatenate([V.real,V.imag],1); U,S,_=np.linalg.svd(B,full_matrices=False); return U[:,:V.shape[1]].T
evm,Vm=spaces(Em); evp,Vp=spaces(Ep)
Sm=real_basis(Vm[:,evm.real<-1e-6]); Up=real_basis(Vp[:,evp.real>1e-6])
print('Mach number about %.2f; boundary conditions: %d + %d + 3 fluxes + 1 phase = %d, N = %d'%(np.sqrt((am[1]/(-2*am[2]))**2/(5/3*(-0.5/am[2]))),len(Sm),len(Up),len(Sm)+len(Up)+4,N))
L=14.;M=90;s=np.linspace(-L,L,M+1);ds=s[1]-s[0]
t=0.5*(1+np.tanh(s/2)); G=np.outer(1-t,Em)+np.outer(t,Ep)
Fl=h**3*(psi*xi[:,None]).T
phase=(Ep-Em)/np.linalg.norm(Ep-Em); target=phase@(Em+Ep)/2; mid=M//2
for it in range(25):
    R=[Sm@(G[0]-Em),Fl@G[0]-lam]; Gm=(G[1:]+G[:-1])/2
    R+= [G[i+1]-G[i]-ds*F(Gm[i]) for i in range(M)]
    R+= [Up@(G[M]-Ep),np.array([phase@G[mid]-target])]
    R=np.concatenate(R); 
    print('Newton step',it,'residual %.2e'%np.abs(R).max(),' min G/E_max %.1e'%(G/np.maximum(Em,Ep)).min())
    if np.abs(R).max()<1e-11: break
    rows=[]; n0=len(Sm)+3
    blocks=[[None]*(M+1) for _ in range(M+2)]
    blocks[0][0]=sp.csr_matrix(np.concatenate([Sm,Fl]))
    for i in range(M):
        A=ds/2*J(Gm[i]); blocks[i+1][i]=sp.csr_matrix(-np.eye(N)-A); blocks[i+1][i+1]=sp.csr_matrix(np.eye(N)-A)
    blocks[M+1][M]=sp.csr_matrix(np.concatenate([Up,np.zeros((1,N))])); 
    P=np.zeros((len(Up)+1,N)); P[-1]=phase; blocks[M+1][mid]=sp.csr_matrix(P)
    X=sla.spsolve(sp.bmat(blocks,format='csc'),-R).reshape(M+1,N)
    tt=1.0
    while (G+tt*X).min()<=0 and tt>1e-3: tt/=2
    G=G+tt*X
H=np.array([h**3*(xi*g*np.log(g)).sum() for g in G]); rho=h**3*G.sum(1)
print('positive:',G.min()>0,' H decreasing:',bool((np.diff(H)<1e-12).all()),' H(-L)=%.5f H(L)=%.5f; H(E_-)=%.5f H(E_+)=%.5f'%(H[0],H[-1],am@lam,ap@lam))
print('fluxes, max deviation',np.abs(G@Fl.T-lam).max())
print('distance to the equilibria at the ends (relative)',np.abs(G[0]-Em).max()/Em.max(),np.abs(G[-1]-Ep).max()/Ep.max())
print('rho(s):',np.round(rho[::6],4))
