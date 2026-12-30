# Curated by Paata Ivanisvili
# Section 4 of leja-graphs-cantor on a finite model of a planar Cantor set: the cells of level n are conducting discs. The matrix G_ij = value on
# disc i of the potential with unit charge on disc j (all discs equipotential) is computed with multipoles, so the model is the trace of the
# Brownian motion on a true domain. mu: G mu = const; L by L G = 1 - diag(1/mu) (Lemma 4.9). Checked: J_1 > 0 and J_1 rho^2 bounded from both
# sides; J > 0 for the kernel of -L^{1+s}, s small, J rho^{2+s} bounded from both sides; k_X > 0; -L^{1+s} f_X = -k_X off X.
import numpy as np
from math import comb
def green(z,a,M):
    N=len(z); D=z[:,None]-z[None,:]+np.eye(N); off=~np.eye(N,dtype=bool)
    A=np.zeros((N*M,N*M),complex); B=np.zeros((N*M,N),complex)     # conj(c_il) + a_i^l t_il = 0, t_il from charges (B) and multipoles (A)
    for l in range(1,M+1):
        B[(l-1)*N:l*N]=np.where(off,(-1)**(l-1)/(l*D**l),0)*a[:,None]**l
        for m in range(1,M+1): A[(l-1)*N:l*N,(m-1)*N:m*N]=np.where(off,(-1)**l*comb(m+l-1,l)/D**(m+l),0)*a[:,None]**l*a[None,:]**m
    I=np.eye(N*M); R=np.block([[I+A.real,-A.imag],[A.imag,-I+A.real]]); c=np.linalg.solve(R,-np.vstack([B.real,B.imag])); c=c[:N*M]+1j*c[N*M:]
    G=np.where(off,np.log(np.abs(D)),0.0)+np.diag(np.log(a))
    for m in range(1,M+1): G=G+(np.where(off,1/D**m,0)*a[None,:]**m @ c[(m-1)*N:m*N]).real
    return (G+G.T)/2,abs(G-G.T).max()
def run(name,maps,n,ss,M=6,frac=0.5):
    z=np.array([0j]); r=np.array([1.0]); path=np.zeros((1,0),int)
    for l in range(n):
        path=np.vstack([np.hstack([np.full((len(path),1),k),path]) for k in range(len(maps))]); z=np.concatenate([a*z+b for a,b in maps]); r=np.concatenate([a*r for a,b in maps])
    N=len(z); z=z+r*frac*(1+1j)*0; G,asy=green(z,frac*r,M)
    m=np.linalg.solve(G,np.ones(N)); mu=m/m.sum(); L=(np.ones((N,N))-np.diag(1/mu)) @ np.linalg.inv(G); J1=-L/mu[None,:]; off=~np.eye(N,dtype=bool)
    rho=np.zeros((N,N)); same=np.ones((N,N),bool)
    for l in range(n+1):
        if l: same=same&(path[:,None,l-1]==path[None,:,l-1])
        rho=np.where(same,(same*mu[None,:]).sum(1)[:,None],rho)
    q=J1[off]*rho[off]**2; print(f'{name}: N={N}, symmetry error of G {asy:.0e}, min mu/max mu {mu.min()/mu.max():.3f}; J_1 rho^2 in [{q.min():.3f},{q.max():.1f}]')
    S=np.sqrt(mu)[:,None]*L/np.sqrt(mu)[None,:]; w,U=np.linalg.eigh((S+S.T)/2); w=np.maximum(w,0); w[0]=0; T=lambda P:(P/np.sqrt(mu)[:,None])*np.sqrt(mu)[None,:]
    for s in ss:
        P=T((U*w**(1+s)) @ U.T); k=-T((U*w**s) @ U.T)/mu[None,:]; a=(-P/mu[None,:])[off]*rho[off]**(2+s); b=k[off]*rho[off]**(1+s)
        print(f'   s={s}: J rho^(2+s) in [{a.min():.3f},{a.max():.1f}]; k rho^(1+s) in [{b.min():.4f},{b.max():.2f}]; |L^(1+s)f_X-k_X|/k_X <= {(abs(P @ G-k)/abs(k))[off].max():.0e}')
sq=lambda t:(0,t,1j*t,t*(1+1j))
S=(0.02,0.05,0.1,0.2,0.4)
for n in (2,3,4): run(f'four corners, ratio 0.3, level {n}',[(.3,b) for b in sq(.7)],n,S)
run('four corners, ratio 0.2, level 4',[(.2,b) for b in sq(.8)],4,S)
run('three maps .4,.25,.15, level 5',[(.4,0),(.25,.75),(.15,.8j)],5,S)
run('two maps .33,.33 (line), level 8',[(1/3,0),(1/3,2/3)],8,S)
