# Curated by Paata Ivanisvili
# sanity checks for Lemma S, bound (2) in K1, K1, K2, K3 (small-disc approximation for harmonic measures)
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1])); kind=sys.argv[2]; n=int(sys.argv[3]); A=float(sys.argv[4]); Mc=float(sys.argv[5])
def cloud(m): 
    z=rng.normal(size=m)+1j*rng.normal(size=m); return z/np.abs(z)*np.sqrt(rng.random(m))
if kind=="cantor":
    q=1/2000.; K=(cloud(12)[:,None,None]+q*cloud(12)[None,:,None]+q*q*cloud(12)[None,None,:]).ravel()
elif kind=="cloud": K=cloud(4000)
else:
    q=1/4.; K=np.zeros(1,complex)
    for l in range(6): K=(K[:,None]+q**l*np.array([0,1,1j,1+1j])[None,:]).ravel()
K=K/np.abs(K[:,None][:1]-K).max()/2.0; K=K/ max(1e-300,np.abs(K-K.mean()).max()*2)
# exact Leja sequence
u=np.zeros(len(K)); idx=[rng.integers(len(K))]; Mt=[0.0]
for t in range(n):
    with np.errstate(divide='ignore'): u+=np.log(np.abs(K-K[idx[-1]]))
    k=int(np.argmax(u)); Mt.append(u[k]); idx.append(k)
x=K[idx]; Mt=np.array(Mt); D=np.abs(x[:,None]-x[None,:]); np.fill_diagonal(D,1); LD=-np.log(D)
dN=(D+10*np.eye(n+1)).min(); eps=(dN/A)**2/100; two=np.log(1/eps); k=LD+two*np.eye(n+1); lam=two/2
h=lambda t,i: Mt[t]+k[:t,i].sum()
H=max(h(t,i) for t in range(1,n+1) for i in range(t)); 
t0,j=max(((t,i) for t in range(1,n+1) for i in range(t)),key=lambda q:h(*q)); n=t0
print(kind,"n",n,"j",j,"H",round(H,2),"lam",round(lam,2),"delta_N",dN)
def bal(S,zrow,diag):   # weights and constant: sum pi_i k(i,l)=row_l+c
    S=np.array(S); m=len(S); B=np.zeros((m+1,m+1)); B[:m,:m]=LD[np.ix_(S,S)]; B[range(m),range(m)]=diag; B[:m,m]=-1; B[m,:m]=1
    s=np.linalg.solve(B,np.r_[zrow,1.0]); return s[:m],s[m]
# exact chain
ph=np.zeros(n+1); ph[j]=1; pi={}; c={}
for s in range(j,n):
    S=list(range(s+1,n+1)); w,cs=bal(S,k[s,S],two); pi[s]=w; c[s]=cs; ph[s+1:]+=ph[s]*w
Vh=ph[j:n].sum(); Gam=sum((n-t)*ph[t]*c[t] for t in range(j,n))
kap=1+int(np.log2(len(x)-1)); worst=-9; rows=[]; psi={}
def two_eps_diag(): return np.log(1/(2*eps))
for kp in range(kap):
    S=[s for s in range(n+1) if n-s<2**kp]
    if min(S)<=j: break
    w,cs=bal(S,LD[j,S],two_eps_diag()); psi[kp]={l:LD[j,l]+cs-(w*LD[l,S]).sum() for l in range(j+1,min(S))}
for kp in psi:
    for kk in range(kp,kap):
        I=[l for l in psi[kp] if n-l<2**(kk+1)]
        if not I: continue
        lhs=sum(psi[kp][l] for l in I); rhs=H+4*lam*ph[I].sum()+2**(kk-kp+1)*sum((n-t)*ph[t]*c[t] for t in I); worst=max(worst,lhs/rhs)
print("Lemma S: max lhs/rhs",round(worst,3)," Vhat",round(Vh,2),"Gam",round(Gam,2))
# bound (2) of K1 at random points
bad=0
for _ in range(4000):
    b=rng.integers(0,n-1); z=x[rng.integers(n)]+10**rng.uniform(-8,0)*np.exp(2j*np.pi*rng.random())
    val=np.log(np.abs(z-x[b+1:n])).sum(); bad=max(bad,Mt[n]-Mt[b]-H-val)
print("bound (2): max violation",round(bad,4))
# clusters: maximal isolated subsets via single linkage
def clusters(b):
    E=list(range(b+1,n+1)); 
    def rec(C):           # C subset of E, returns maximal isolated subsets of C
        rest=[q for q in range(b,n+1) if q not in set(C)]
        dist=D[np.ix_(C,rest)].min(); sub=D[np.ix_(C,C)]-np.eye(len(C)); diam=sub.max()
        if 20*A*diam<=dist: return [(C,dist)]
        # split at the largest single-linkage gap
        m=len(C); vis=[0]; dd=sub[0].copy(); order=[]; par=np.zeros(m,int); inn=np.zeros(m,bool); inn[0]=True
        for _ in range(m-1):
            dd2=np.where(inn,np.inf,dd); q=int(np.argmin(dd2)); order.append((dd2[q],par[q],q)); inn[q]=True
            upd=sub[q]<dd; par[upd]=q; dd=np.minimum(dd,sub[q])
        big=max(e[0] for e in order); g=list(range(m))
        def f(a):
            while g[a]!=a: a=g[a]
            return a
        for w_,p_,q_ in order:
            if w_<big: g[f(p_)]=f(q_)
        comp={}
        for a in range(m): comp.setdefault(f(a),[]).append(C[a])
        out=[]
        for C2 in comp.values(): out+=rec(C2)
        return out
    return rec(E)
p=np.zeros(n+1); p[j]=1; Cost=0; eta=2/(Mc+1); P={}; ncl=0
for b in range(j,n):
    cl=clusters(b); Y=[max(C) for C,_ in cl]; d=np.array([T/A for _,T in cl]); ncl=max(ncl,max(len(C) for C,_ in cl))
    w,_=bal(Y,LD[b,Y],np.log(1/d)); P[b]=(Y,w*(1-eta)); p[Y]+=p[b]*w*(1-eta)
    for y,wi,di in zip(Y,w,d):
        if y<n: Cost+=p[b]*wi*(1-eta)*np.log(D[b,y]/di)
V=p[j:n].sum(); Djn=H-two
print("K1: D",round(Djn,2)," V",round(V,2)," Cost",round(Cost,2)," rhs",round(V+Cost+eta*H*V,2)," largest cluster",ncl)
gam=np.log(A/(2*Mc)); r2=0; r3=0
for kp in psi:
    r2=max(r2,max(p[l]*gam/psi[kp][l] for l in psi[kp]))
    lev={}
    for l in psi[kp]:
        if n-l<2**(kp+1): lev.setdefault(int(np.floor(-np.log2(psi[kp][l]))),[]).append(l)
    for T in lev.values():
        Ts=set(T); q=np.zeros(n+1); q[j]=1; th=0
        for b in range(j,n):
            if b in Ts: th+=q[b]; continue
            Y,w=P[b]; q[Y]+=q[b]*w
        r3=max(r3,p[T].sum()/np.sqrt(4/gam*th*sum(psi[kp][l] for l in T)))
print("K2: max p_s gam/psi",round(r2,3)," K3: max ratio",round(r3,3))
