# Curated by Paata Ivanisvili
# Toy version of the construction (small p, large X) : zeros of w from Q=h_I, leaves, greedy (Leja) run on the leaves.
import numpy as np, sys, time, itertools
p=int(sys.argv[1]); X=float(sys.argv[2]); M=int(sys.argv[3]); G=int(sys.argv[4]); eps0=float(sys.argv[5]); theta=float(sys.argv[6]); g=float(sys.argv[7]); Dmin=float(sys.argv[8]); alpha=float(sys.argv[9]); seed=int(sys.argv[10])
b=np.cos(alpha/2); th=np.pi*(np.arange(p)+.5)/p; t=2*np.arccos(b*np.cos(th)); Lam=np.exp(1j*t); dr=np.sin(th)/(p*np.sin(t/2))
r=X**(np.arange(M)-M)
sites=[(la,k,r[la]*Lam[k],r[la]*dr[k]) for la in range(M) for k in range(p)]
taus=[sum(8.0**-(i+1)*e for i,e in enumerate(et)) for et in itertools.product((0,1),repeat=G)]
C=[];Sg=[];lay=[];main=[]
for si,(la,k,c,d) in enumerate(sites):
    for tau in taus:
        C.append(c+d*tau/10);Sg.append(eps0*8.0**-G*d/10);lay.append(la);main.append(si if tau==0 else -1)
C.append(0);Sg.append(eps0*r[0]);lay.append(-1);main.append(-1)
C=np.array(C,complex);Sg=np.array(Sg);lay=np.array(lay);main=np.array(main);nI=len(C)
S=np.array([s[2] for s in sites]);Sl=np.array([s[0] for s in sites])
def Plog(mu,z): return np.sum(np.log(np.abs(1-z/S[Sl==mu])))
# levels beta (definition of Section 2, maximum over all states by brute force)
import itertools as it
states=[(la,sub) for la in range(M) for q in range(p) for sub in it.combinations(range(p),q)]
def u_at(la,sub,z):
    cs=S[Sl==la][list(sub)]
    return np.sum(np.log(np.abs(1-z/cs))) if len(sub) else 0.0
yv={}
for la,sub in states:
    cs=S[Sl==la]; rest=[k for k in range(p) if k not in sub]
    yv[(la,sub)]=-2*la-max(u_at(la,sub,cs[k]) for k in rest)
beta=np.zeros(nI)
for I in range(nI):
    if main[I]>=0:
        beta[I]=-2*lay[I]+sum(Plog(mu,C[I]) for mu in range(lay[I]))
    else:
        Pc=[Plog(mu,C[I]) for mu in range(M)]
        lu={la:np.log(np.abs(1-C[I]/S[Sl==la])) for la in range(M)}
        beta[I]=g+max(yv[(la,sub)]+sum(Pc[:la])+(sum(lu[la][k] for k in sub) if sub else 0)+abs(la-lay[I]) for la,sub in states)
# equilibrium masses
A=np.log(np.abs(C[:,None]-C[None,:])+np.diag(Sg))
sol=np.linalg.solve(np.block([[A,-np.ones((nI,1))],[np.ones((1,nI)),np.zeros((1,1))]]),np.r_[np.zeros(nI),1])
om=sol[:nI]; D=np.ceil(Dmin*om/om.min()).astype(int); N=D.sum()
print('clusters',nI,'omega min/max',om.min(),om.max(),'N',N,'D',D.min(),D.max(),'beta range',beta.min(),beta.max(),flush=True)
logC=-np.mean(A @ D)
# offsets o = z-c_I ; solve D_I log zeta + g_I(z) = 2 pi i l + D_I log rho
def solve(I,rho):
    l=np.arange(D[I]); o=Sg[I]*np.exp(2j*np.pi*l/D[I])
    dif=C[I]-np.delete(C,I); DJ=np.delete(D,I)
    lowS=S[Sl<lay[I]]
    for itn in range(60):
        gI=logC+D[I]*np.log(Sg[I])+(DJ[:,None]*(np.log(np.abs(dif))[:,None]+np.log1p(o[None,:]/dif[:,None]))).sum(0)
        lh=-beta[I]-(np.log1p(o[None,:]/(C[I]-lowS)[:,None]).sum(0) if len(lowS) else 0)
        gI=gI-lh
        new=Sg[I]*np.exp((2j*np.pi*l-gI)/D[I]+np.log(rho))
        err=np.max(np.abs(new-o))/Sg[I]; o=new
        if err<1e-14: break
    return o
off=[];cl=[];lf=[];kind=[];cnt=0
for I in range(nI):
    for q,rho in enumerate((1-theta/D[I],1-theta/(2*D[I]),1.0,1+theta/(2*D[I]),1+theta/D[I])):
        o=solve(I,rho); off.append(o);cl.append(np.full(D[I],I));lf.append(cnt+np.arange(D[I]));kind.append(np.full(D[I],q))
    cnt+=D[I]
off=np.concatenate(off);cl=np.concatenate(cl);lf=np.concatenate(lf);kind=np.concatenate(kind)
rad=np.abs(off)/Sg[cl]; print('radius |zeta| of leaves: min/max',rad.min(),rad.max(),flush=True)
cen=C[cl]
rng=np.random.default_rng(seed)
def dist(j): # |z - x_j| for all candidates z, accurate inside a cluster
    return np.abs((cen-cen[j])+(off-off[j]))
L=np.zeros(len(off)); visited=np.zeros(N,bool); first=0; sec=[]; j=rng.integers(len(off)); t0=time.time()
total=N+p*M
first_node=-np.ones(N,int); second_node={}
for tstep in range(total):
    if tstep>0: j=int(np.argmax(L))
    leaf=lf[j]
    if tstep==total-1: Lfinal=L.copy(); jlast=j
    if visited[leaf]:
        second_node[int(main[cl[j]])]=j
        unv=np.bincount(lay[cl[kind==2]][~visited[lf[kind==2]]]+1,minlength=M+1)
        sec.append((tstep,int(lay[cl[j]]),int(main[cl[j]]),int(first),unv.tolist()))
    else: visited[leaf]=True; first+=1; first_node[leaf]=j
    dd=dist(j)
    with np.errstate(divide='ignore'): L+=np.log(dd)
print('time',time.time()-t0,'first visits',first,'of',N)
print('not-first visits (time, layer, main site index or -1, first visits so far, unvisited per layer -1..M-1):')
for s in sec: print(s)

# --- check of Lemma 7 / Prop. 10 at the last step (state (M-1,S), all leaves visited) ---
if len(sec)==p*M and first==N:
    lastsite=int(main[cl[jlast]]); V=[c for c in range(len(S)) if c!=lastsite]
    idx=np.where(kind==0)[0]            # inner end points of leaves
    fn=first_node[lf[idx]]
    dself=np.abs(off[idx]-off[fn])
    ok=dself>0.4*theta*Sg[cl[idx]]/D[cl[idx]]
    idx=idx[ok]; dself=dself[ok]; I=cl[idx]; z=C[I]+off[idx]
    ell=beta[I].copy()
    for mu in range(M):
        m=lay[I]>mu
        for c in S[Sl==mu]:
            ell[m]+=np.log(np.abs(z[m]-c))-np.log(np.abs(C[I[m]]-c))
    for c in V:
        same=(main[I]==c)
        ell[~same]-=np.log(np.abs(1-z[~same]/S[c]))
        ell[same]+=np.log(np.abs(S[c])/(3*Sg[I[same]]))
    val=-(Lfinal[idx])+np.log(dself)-ell-np.log(Sg[I]/D[I])   # should be const+tau_I up to C_a
    inV=np.isin(main[I],V)
    print('Lemma 7(a): spread of F+log|z-x_i\'|-(l_I+log delta_I) over all clusters not in V:',val[~inV].min()-np.median(val[~inV]),val[~inV].max()-np.median(val[~inV]))
    print('Lemma 7(b): minimum over clusters in V (relative to the same median, must be >= -C_a):',val[inV].min()-np.median(val[~inV]))
    # Prop 10: log(|w_n|/|w_n'(x_k)|) for central leaves
    cen_l=[q for q in range(N) if lay[cl[np.where(lf==q)[0][0]]]==-1][:5]
    for q in cen_l:
        k=first_node[q]
        lw=sum(np.log(np.abs((C[cl[k]]-C[cl[first_node]])+(off[k]-off[first_node]))[np.arange(N)!=q]))
        lw+=sum(np.log(np.abs((C[cl[k]]-C[cl[second_node[c]]])+(off[k]-off[second_node[c]]))) for c in V)
        print('central leaf',q,'log(||w_n||/|w_n\'(x_k)|)=',Lfinal.max()-lw,' log n=',np.log(N+p*M-1),' 2(M-1)+beta_I0=',2*(M-1)+beta[-1],'log(theta delta)=',np.log(theta*Sg[-1]/D[-1]))
