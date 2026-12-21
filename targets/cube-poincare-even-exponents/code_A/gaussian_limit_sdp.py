# Curated by Paata Ivanisvili
"""Evidence only (floating-point semidefinite programs; not part of any proof).

Section 7 of constructor_A.md: can the q = 4 certificate scheme of targets/cube-poincare-duality be repeated at q = 6 ?
A dimension-free certificate on the cube restricts to sextuples of finite sets (A_1,...,A_6) in which every element lies in exactly
two of the sets (the central limit regime).  For these sextuples and Eg = 0 the script asks for which gamma there is an identity

   (*)  (s/6 + c_1)...(s/6 + c_J) (gamma*[g^6] - [|b|^6])  =  sum_j prod_{i != j}(s/6 + c_i) K_{G_j}  +  prod_i (s/6 + c_i) K_{G_0} ,
   G_0, G_j >= 0 ,    [.] = symmetrised kernels ,

where K_G is the kernel of a sum of squares of local cubic features.  gamma = 1 is necessary for the scheme.  (The factor s/6 + c comes
from the flow F(P_t g) with parameter c, the term K_{G_0} from a sum of squares without flow.)
Values below 0.71 are impossible (test functions of two_block_search.py); such output, or a residual above 1e-6, means that double
precision was not sufficient, and is marked UNRELIABLE.
Needs numpy, scipy, clarabel.   usage: python3 gaussian_limit_sdp.py
"""
import itertools, sys, time, pickle, numpy as np, scipy.linalg as sl
from collections import defaultdict
t0=time.time()
def log(*a): print("[%.1f]"%(time.time()-t0),*a,flush=True)
PERM={0:list(itertools.permutations(range(3))),1:list(itertools.permutations(range(2))),2:[(0,)]}
NS={0:3,1:2,2:1}
def ptype(t,pi): return sum(((t>>i)&1)<<pi[i] for i in range(len(pi)))
# monomial = (alpha tuple for sets, tuple of contraction masks sorted) ; contraction masks: subsets with >=2 bits
def pmono(m,pi): 
    a=[0]*len(pi)
    for i,x in enumerate(m[0]): a[pi[i]]=x
    return (tuple(a),tuple(sorted(ptype(c,pi) for c in m[1])))
def deg(m): return sum(m[0])+len(m[1])
def touched(tau,m,ns):
    x=0
    for t in tau: x|=t
    for i,a in enumerate(m[0]):
        if a: x|=1<<i
    for c in m[1]: x|=c
    return x==(1<<ns)-1
def monos(ns,maxdeg,maxcon,amax=1):
    cons=[c for c in range(1<<ns) if bin(c).count("1")>=2]
    out=[]
    for a in itertools.product(range(amax+1),repeat=ns):
        for k in range(maxcon+1):
            for c in itertools.combinations_with_replacement(cons,k):
                m=(a,tuple(c))
                if deg(m)<=maxdeg: out.append(m)
    return out
odd=lambda t: bin(t).count("1")%2==1
class Block: pass
def build(conf):
    """conf: function (e,k,tau,m)->bool deciding inclusion"""
    blocks=[]
    for k in range(conf['K']+1):
        for u in range(k,-1,-1):          # u odd marks first, then k-u even marks
            raw=[]; idx={}
            for e in (0,1,2):
                ns=NS[e]; types=range(1,1<<ns)
                ms=monos(ns,3,2)
                for tau in itertools.product(types,repeat=k):
                    if any(odd(tau[j])!=(j<u) for j in range(k)): continue
                    for m in ms:
                        if not touched(tau,m,ns) or not conf['ok'](e,k,u,tau,m): continue
                        orb=set((tuple(ptype(t,pi) for t in tau),pmono(m,pi)) for pi in PERM[e])
                        key=(e,min(orb))
                        if key in idx: continue
                        idx[key]=len(raw); raw.append((e,sorted(orb)))
            if not raw: continue
            n=len(raw)
            # action of permutations of marks on raw features
            def act(s):
                P=np.zeros((n,n))
                for f,(e,orb) in enumerate(raw):
                    tau,m=orb[0]; t2=tuple(tau[s[j]] for j in range(k))
                    o2=min((tuple(ptype(t,pi) for t in t2),pmono(m,pi)) for pi in PERM[e])
                    P[idx[(e,o2)],f]=1
                return P
            def young(pos):
                """list of (name, operator) on raw features for symmetric group on positions pos"""
                r=len(pos); I=np.eye(n)
                def tr(a,b):
                    s=list(range(k)); s[pos[a]],s[pos[b]]=s[pos[b]],s[pos[a]]; return act(s)
                if r<=1: return [("",I)]
                if r==2: T=tr(0,1); return [("+",I+T),("-",I-T)]
                if r==3:
                    A,B,C=tr(0,1),tr(0,2),tr(1,2); c1=A@B; c2=B@A
                    return [("s",I+A+B+C+c1+c2),("a",I-A-B-C+c1+c2),("m",(I+A)@(I-B))]
                # general: Young symmetrizers for one standard tableau per partition
                def parts(m,mx):
                    if m==0: yield (); return
                    for a in range(min(m,mx),0,-1):
                        for rest in parts(m-a,a): yield (a,)+rest
                def sgn(p): return -1 if sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2 else 1
                res=[]
                allp=list(itertools.permutations(range(r)))
                mats={}
                def mat(p):
                    if p not in mats:
                        s=list(range(k)); 
                        for i in range(r): s[pos[i]]=pos[p[i]]
                        mats[p]=act(s)
                    return mats[p]
                for la in parts(r,r):
                    rowsT=[];c=0
                    for a in la: rowsT.append(list(range(c,c+a))); c+=a
                    colsT=[[R_[j] for R_ in rowsT if len(R_)>j] for j in range(la[0])]
                    rg=[p for p in allp if all(set(p[i] for i in R_)==set(R_) for R_ in rowsT)]; cg=[p for p in allp if all(set(p[i] for i in R_)==set(R_) for R_ in colsT)]
                    Yr=sum(mat(p) for p in rg); Yc=sum(sgn(p)*mat(p) for p in cg); res.append(("("+"".join(map(str,la))+")",Yr@Yc))
                return res
            for n1,Y1 in young(list(range(u))):
                for n2,Y2 in young(list(range(u,k))):
                    Y=Y1@Y2
                    if np.abs(Y).max()==0: continue
                    # column space basis with small integer entries: pick independent columns
                    Q,R,p=sl.qr(Y,pivoting=True); d=np.abs(np.diag(R)); r=int((d>1e-9*d[0]).sum())
                    # prefer sparse natural columns greedily
                    B=Y[:,sorted(p[:r])]
                    b=Block(); b.k=k; b.u=u; b.name=f"{'o'*u}{'e'*(k-u)}{n1}{n2}"; b.raw=raw; b.B=B; b.rawid=(k,u); blocks.append(b)
    return blocks
def evalmono(m,sz,con):
    v=1
    for i,a in enumerate(m[0]):
        if a: v*=sz[i]**a
    for c in m[1]: v*=con[c]
    return v
class Assembler:
    def __init__(self,blocks):
        self.blocks=blocks; self.raws={b.rawid:b.raw for b in blocks}; self.terms={}
        for rid,raw in self.raws.items():
            k,u=rid
            for e in (0,1,2):
                L=[]
                for f,(ee,orb) in enumerate(raw):
                    if ee!=e: continue
                    for tau,m in orb: L.append((sum(t*8**j for j,t in enumerate(tau)),f,m))
                ms=sorted(set(x[2] for x in L)); mi={m:i for i,m in enumerate(ms)}
                self.terms[rid,e]=(np.array([x[0] for x in L],int),np.array([x[1] for x in L],int),np.array([mi[x[2]] for x in L],int),ms)
        self.cache={}
    def table(self,rid,e,r):
        key=(rid,e,r)
        if key in self.cache: return self.cache[key]
        ns=NS[e]; sz=[sum(r[t] for t in range(1,1<<ns) if (t>>i)&1) for i in range(ns)]
        con={c:sum(r[t] for t in range(1,1<<ns) if t&c==c) for c in range(1<<ns) if bin(c).count("1")>=2}
        ti,fi,mi,ms=self.terms[rid,e]; k=rid[0]; T=np.zeros((8**k,len(self.raws[rid])))
        if len(ti):
            mv=np.array([evalmono(m,sz,con) for m in ms],float); np.add.at(T,(ti,fi),mv[mi])
        self.cache[key]=T; return T
    def K(self,cnt,nsets):
        """cnt: dict sigma(bitmask over 6 sets)->count ; empties are sets not covered"""
        el=[s for s,c in cnt.items() for _ in range(c)]; cov=0
        for s in el: cov|=s
        out={rid:np.zeros((len(raw),)*2) for rid,raw in self.raws.items()}
        full=63
        for T in itertools.combinations(range(6),3):
            if 0 not in T: continue
            Tm=sum(1<<i for i in T); Tc=full^Tm
            sideset=[]
            for M in (Tm,Tc):
                ne=[i for i in range(6) if (M>>i)&1 and (cov>>i)&1]
                sideset.append(ne)
            if not sideset[0] or not sideset[1]: continue
            typ=[]; tabs=[]
            for ne in sideset:
                ty=[sum(((s>>i)&1)<<j for j,i in enumerate(ne)) for s in el]; r=[0]*(1<<len(ne))
                for t in ty: r[t]+=1
                typ.append(ty); tabs.append((3-len(ne),tuple(r)))
            cross=[x for x in range(len(el)) if typ[0][x] and typ[1][x]]
            O=[x for x in cross if odd(typ[0][x])]; E=[x for x in cross if not odd(typ[0][x])]
            for rid in self.raws:
                k,u=rid
                if u>len(O) or k-u>len(E): continue
                A=self.table(rid,*tabs[0]); Bt=self.table(rid,*tabs[1])
                if k==0: out[rid]+=np.outer(A[0],Bt[0]); continue
                i0=[];i1=[]
                for I1 in itertools.permutations(O,u):
                    for I2 in itertools.permutations(E,k-u):
                        I=I1+I2; i0.append(sum(typ[0][x]*8**j for j,x in enumerate(I))); i1.append(sum(typ[1][x]*8**j for j,x in enumerate(I)))
                out[rid]+=A[i0].T@Bt[i1]
        res=[]
        for b in self.blocks:
            M=b.B.T@out[b.rawid]@b.B; res.append((M+M.T)/2)
        return res
MATCH=[]
def _m(l,acc):
    if not l: MATCH.append(tuple(acc)); return
    for i in range(1,len(l)): _m(l[1:i]+l[i+1:],acc+[(l[0],l[i])])
_m(list(range(6)),[])
def lhs(cnt):
    sz=[0]*6; P=np.zeros((6,6),int)
    for s,c in cnt.items():
        for i in range(6):
            if (s>>i)&1:
                sz[i]+=c
                for j in range(6):
                    if (s>>j)&1: P[i,j]+=c
    pw=1
    for a in sz: pw*=max(1,a)
    X=15*pw-sum(P[a]*P[b]*P[c] for a,b,c in MATCH)
    return sum(sz),X
EVEN=[s for s in range(64) if s and bin(s).count("1")%2==0]
S6=np.array(list(itertools.permutations(range(6))))
MAPS=np.array([[sum(((s>>i)&1)<<p[i] for i in range(6)) for s in range(64)] for p in S6])
def canon(cnt):
    ks=np.array(list(cnt.keys())); vs=np.array(list(cnt.values()))
    M=np.zeros((720,64),np.int8); 
    M[np.arange(720)[:,None],MAPS[:,ks]]=vs[None,:]
    o=np.lexsort(M.T[::-1]); return tuple(M[o[-1]])
def points(npts,seed=0,sizes=(1,2,3,4,5,6,7),weights=None,maxe=4):
    rng=np.random.default_rng(seed); seen={}; tries=0
    # all orbits with total <=3 first
    for tot in (1,2,3):
        for c in itertools.combinations_with_replacement(EVEN,tot):
            d=defaultdict(int)
            for s in c: d[s]+=1
            k=canon(d)
            if k not in seen: seen[k]=dict(d)
    log("small orbits",len(seen))
    weights=np.array(weights if weights is not None else [0,0,0,2,3,3,2],float); weights/=weights.sum()
    while len(seen)<npts and tries<60*npts:
        tries+=1; tot=rng.choice(sizes,p=weights); d=defaultdict(int)
        m=rng.integers(1,6)     # repeated regions: choose from a small pool sometimes
        pool=rng.choice(EVEN,size=m) if rng.random()<.5 else EVEN
        for s in rng.choice(pool,size=tot): d[int(s)]+=1
        k=canon(d)
        if k not in seen: seen[k]=dict(d)
    return list(seen.values())

import scipy.sparse as sp
import clarabel

R2=np.sqrt(2)
def svec_idx(d):
    J,I=np.triu_indices(d)[::-1],None
    cols=[];rows=[]
    for j in range(d):
        for i in range(j+1): rows.append(i); cols.append(j)
    return np.array(rows),np.array(cols)
R2=np.sqrt(2)
def prep(blocksM,extra,rhs,sc):
    """blocksM: list of (E,d,d) symmetric arrays; extra: (E,m) scalar columns; rows scaled by sc. returns orthonormalised rows"""
    parts=[]; info=[]
    for M in blocksM:
        d=M.shape[1]; i,j=svec_idx(d); parts.append(M[:,i,j]*np.where(i==j,1,R2)); info.append((d,i,j))
    big=np.hstack(parts+[extra])*sc[:,None]
    G=big@big.T if big.shape[0]<big.shape[1] else None
    U,sv,Vt=np.linalg.svd(big,full_matrices=False); r=int((sv>1e-10*sv[0]).sum()); L=Vt[:r]; rh=(U[:,:r].T@(rhs*sc))/sv[:r]
    off=np.abs(big@(L.T@rh)-rhs*sc).max()
    return L,rh,info,r,off
def smat(v,inf):
    d,i,j=inf; H=np.zeros((d,d)); x=v/np.where(i==j,1,R2); H[i,j]=x; H[j,i]=x; return H
def scale(M,sc):
    g=np.sqrt(np.maximum(1e-9,np.einsum('e,eaa->a',sc,np.abs(M))/np.maximum(1,(np.abs(np.einsum('eaa->ea',M))>0).sum(0))))
    return M/g[None,:,None]/g[None,None,:],g

A_,B_,C_=1,2,4; AB,AC,BC,ABC=3,5,6,7
def F(marks,*summed): return (tuple(sorted(marks)),tuple(sorted(summed)))
GAUSS=[F((),AB,AC),F((),C_,AB),F((),C_,AB,AB),F((),A_,B_,C_),
 F((A_,),BC),F((A_,),BC,BC),F((A_,),C_,AB),F((A_,),C_,BC),F((A_,),B_,C_),F((A_,),A_,BC),F((A_,),A_,B_,C_),
 F((A_,A_),BC),F((A_,A_),BC,BC),F((A_,A_),B_,C_),F((A_,B_),AC),F((A_,B_),C_),F((A_,B_),A_,C_),F((A_,B_,C_))]

pc=lambda t: bin(t).count("1")
EVEN[:]=[s for s in range(64) if pc(s)==2]


def canonf(f):
    return min(F(tuple(ptype(t,pi) for t in f[0]),*(ptype(t,pi) for t in f[1])) for pi in PERM[0])


def mkok(S):
    C=set(canonf(f) for f in S)
    def ok(e,k,u,tau,m):
        if e!=0: return False
        sm=tuple(1<<i for i in range(3) for _ in range(m[0][i]))+tuple(m[1])
        return canonf(F(tau,*sm)) in C
    return ok,C


def split(blocks,R):
    dims=[b.B.shape[1] for b in blocks]; off=np.cumsum([0]+[d*d for d in dims])
    return [R[:,off[i]:off[i+1]].reshape(len(R),d,d) for i,d in enumerate(dims)]


PAIRS=list(itertools.combinations(range(6),2)); FOUR=[(a,b) for a,b in itertools.combinations(PAIRS,2) if not set(a)&set(b)]
def forms(cnt):
    sz=[0]*6; P=np.zeros((6,6))
    for s,c in cnt.items():
        for i in range(6):
            if (s>>i)&1:
                sz[i]+=c
                for j in range(6):
                    if (s>>j)&1: P[i,j]+=c
    w=np.maximum(1,np.array(sz,float)); pw=w.prod()
    t0=pw; t1=np.mean([P[i,j]*pw/w[i]/w[j] for i,j in PAIRS]); t2=np.mean([P[a]*P[b]*pw/w[a[0]]/w[a[1]]/w[b[0]]/w[b[1]] for a,b in FOUR]); t3=np.mean([P[a]*P[b]*P[c] for a,b,c in MATCH])
    return sum(sz),t0,t1,t2,t3

def min_gamma(Mraw,v,cs,T=100.,tol=1e-9,maxit=200):
    """minimal gamma with an identity (*) and trace(G_0)+sum trace(G_j) <= T (features normalised).  The bound on the trace excludes
    solutions that satisfy (*) only approximately with huge matrices.  Also returned: solver status and residual of the equations."""
    s,t0,t1,t2,t3=v.T; sp_=s/6; J=len(cs)
    weights=[np.prod([sp_+cs[i] for i in range(J) if i!=j],axis=0) if J>1 else np.ones(len(s)) for j in range(J)]
    mult=np.prod([sp_+c for c in cs],axis=0); weights.append(mult); sc=1/np.maximum(1,mult*t0)
    Ms=[scale(M*wt[:,None,None],sc)[0] for wt in weights for M in Mraw]
    L,rh,info,r,off=prep(Ms,(-mult*t0)[:,None],-mult*t3,sc); n0=sum(len(i[1]) for i in info); nv=n0+1; I=sp.identity(nv,format='csr')
    trv=np.zeros(nv); o=0
    for d,i,j in info: trv[o:o+len(i)][i==j]=1; o+=len(i)
    A=[sp.csr_matrix(L),sp.csr_matrix(trv/T)]; bb=[rh,np.array([1.])]; cones=[clarabel.ZeroConeT(r),clarabel.NonnegativeConeT(1)]; o=0
    for d,i,j in info: A.append(-I[o:o+len(i)]); bb.append(np.zeros(len(i))); cones.append(clarabel.PSDTriangleConeT(d)); o+=len(i)
    q=np.zeros(nv); q[-1]=1; st=clarabel.DefaultSettings(); st.verbose=False; st.tol_gap_abs=st.tol_gap_rel=st.tol_feas=tol; st.max_iter=maxit
    sol=clarabel.DefaultSolver(sp.csc_matrix((nv,nv)),q,sp.vstack(A).tocsc(),np.concatenate(bb),cones,st).solve(); x=np.array(sol.x)
    return x[-1],str(sol.status),np.abs(L@x-rh).max()


def allf(K,rules):
    """all features with k marks, na size factors, nc pairwise contractions, (k,na,nc) in rules, every set touched"""
    S=set()
    for k in range(K+1):
        for mk in itertools.product((1,2,4),repeat=k):
            for na in range(4):
                for nc in range(4):
                    if (k,na,nc) not in rules: continue
                    for a in itertools.combinations((1,2,4),na):
                        for c in itertools.combinations_with_replacement((3,5,6),nc):
                            f=F(mk,*(a+c)); x=0
                            for t in f[0]+f[1]: x|=t
                            if x==7: S.add(canonf(f))
    return S


if __name__=="__main__":
    six=lambda p: len(set(i for s in p for i in range(6) if (s>>i)&1))==6
    P=[p for p in points(900,seed=3,weights=[0,0,0,2,3,3,2]) if six(p)]; V=np.array([forms(p) for p in P])
    R0={(0,3,0),(0,1,1),(0,0,2),(0,1,2),(0,2,1),(0,0,3),(1,0,1),(1,1,1),(1,2,0),(1,3,0),(1,0,2),(1,1,0),(2,0,1),(2,1,0),(2,2,0),(3,0,0)}
    print("Curated by Paata Ivanisvili\nOutput of gaussian_limit_sdp.py; number of sextuples used:",len(P))
    for name,S in (("18 features",GAUSS),("24 features",allf(3,R0)),("30 features",allf(3,R0|{(2,0,2)})),("43 features",allf(3,R0|{(2,0,2),(2,1,1),(3,0,1),(3,1,0)}))):
        ok,C=mkok(S); K=max(len(f[0]) for f in C); blocks=build({'K':K,'ok':ok}); A=Assembler(blocks)
        R=np.array([np.concatenate([M.ravel() for M in A.K(c,6)]) for c in P]); Mr=split(blocks,R)
        for cs in ((2.,),(1.,4.),(1.5,5.),(2.,6.),(0.,1.,2.,4.,8.)):
            g,st,res=min_gamma(Mr,V,cs)
            note="" if res<1e-6 and g>0.75 else "   UNRELIABLE"
            print(f"{name}, flows {cs} and static: minimal gamma = {g:.4f} ({st}, residual {res:.0e}){note}",flush=True)
