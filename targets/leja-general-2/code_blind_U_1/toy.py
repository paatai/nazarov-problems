# Curated by Paata Ivanisvili
# toy test of the chain reaction: main clusters and central cluster only
import numpy as np, sys
p=int(sys.argv[1]); X=float(sys.argv[2]); M=int(sys.argv[3]); Dmin=float(sys.argv[4]); s=float(sys.argv[5]); th=float(sys.argv[6]); eps=float(sys.argv[7])
al=2/np.sqrt(p); b=np.cos(al/2); vt=np.pi*(np.arange(p)+.5)/p
t=2*np.arccos(b*np.cos(vt)); d=np.sin(vt)/(p*np.sin(t/2)); L=np.exp(1j*t)
c=[0j]; rad=[eps*X**(-M)*0.5]; lay=[-1]; beta=[3.0]
for lam in range(M):
    r=X**(lam-M)
    for j in range(p):
        z=r*L[j]; c.append(z); rad.append(eps*r*d[j]); lay.append(lam)
        beta.append(-s*lam+sum(np.log(abs(1-z/(X**(l2-M)*L))).sum() for l2 in range(lam)))
c=np.array(c); rad=np.array(rad); lay=np.array(lay); beta=np.array(beta); n=len(c)
A=np.abs(c[:,None]-c[None,:]); np.fill_diagonal(A,rad); A=np.log(A)
# D0: equilibrium, D1: correction by beta;  A D + q = -beta, sum D = N
B=np.block([[A,np.ones((n,1))],[np.ones((1,n)),np.zeros((1,1))]])
s0=np.linalg.solve(B,np.r_[np.zeros(n),1.0]); s1=np.linalg.solve(B,np.r_[-beta,0.0])
N0=Dmin/s0[:n].min(); D=np.maximum(np.round(N0*s0[:n]+s1[:n]),3).astype(int); N=D.sum(); q=N0*s0[n]+s1[n]
print("clusters",n,"N",N,"min D",D.min(),"omega by layer",[round(float(s0[:n][lay==l].sum()),5) for l in range(-1,M)])
def lnh(I,z):   # log h_I, analytic near c_I (branch by continuity from c_I)
    v=-beta[I]+0j
    for l2 in range(max(lay[I],0)):
        S=X**(l2-M)*L; v=v+np.log((c[I]-S)[None,:]/(z[:,None]-S[None,:])).sum(1)
    return v
pts=[];leaf=[];cl=[]
nl=0
for I in range(n):
    DI=D[I]; oth=np.arange(n)!=I
    for tt in (-1,-.5,0,.5,1):
        lt=np.log1p(tt*th/DI)*DI; l=np.arange(DI)
        z=c[I]+rad[I]*np.exp(2j*np.pi*l/DI)
        for _ in range(60):
            f=DI*np.log((z-c[I])/rad[I])+(D[oth]*np.log((z[:,None]-c[oth])/(c[I]-c[oth]))).sum(1)-(lnh(I,z)+beta[I])
            f=f+ (q+(D[oth]*np.log(abs(c[I]-c[oth]))).sum()+DI*np.log(rad[I])+beta[I])
            fp=DI/(z-c[I])+(D[oth]/(z[:,None]-c[oth])).sum(1)
            g=f-lt-2j*np.pi*l; g=g.real+1j*((g.imag+np.pi*DI)%(2*np.pi*DI)-np.pi*DI)
            z=z-g/fp
        pts.append(z); leaf.append(nl+l); cl.append(np.full(DI,I))
    nl+=DI
pts=np.concatenate(pts); leaf=np.concatenate(leaf); cl=np.concatenate(cl)
print("newton residual ok:",np.isfinite(pts).all(),"max |zeta|",max(abs((pts-c[cl])/rad[cl])),"min",min(abs((pts-c[cl])/rad[cl])))
rng=np.random.default_rng(int(sys.argv[8]))
u=np.zeros(len(pts)); vis=np.zeros(nl,int); seq=[]; logM=[]; second=[]
k=rng.integers(len(pts)); T=0
while len(second)<p*M:
    if T>0: k=int(np.argmax(u))
    logM.append(u[k]); i=leaf[k]
    if vis[i]>0: second.append((T,int(lay[cl[k]]),int(cl[k]),int((vis==0).sum())))
    vis[i]+=1; seq.append(k)
    with np.errstate(divide='ignore'): u+=np.log(np.abs(pts-pts[k]))
    T+=1
nT=second[-1][0]
print("second visits (time, layer, cluster, unvisited leaves):"); print(second)
sq=np.array(seq); w0=[j for j in range(nT) if cl[sq[j]]==0]
val=min(np.log(np.abs(pts[sq[j]]-np.delete(pts[sq[:nT]],j))).sum() for j in w0)
print("n",nT,"log min_central |w_n'| - log||w_n|| =",val-logM[nT],"  same with factor radius:",val-logM[nT]+np.log(rad[0]/D[0]))
