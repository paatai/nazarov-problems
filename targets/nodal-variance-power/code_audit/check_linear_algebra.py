# Curated by Paata Ivanisvili
# N096, hostile audit: Sections 3-5 of constructor.md. (1) derivative of Z_{p,tau} (T_a+...+T_e) against finite differences, with s_y(v)=|v-a_y|-r_y
# (unit gradient P_y, symmetric second derivative U_y); (2) facts (F1)-(F3) and the bound of 5.3(c) in random and in nearly degenerate configurations;
# (3) Lemma 3.1: colouring identity and exponential bound on random graphs.
import numpy as np
rng=np.random.default_rng(0); R=50.0; tau=1.0
def bump(t):                       # smooth decreasing beta: 1 on [0,1], 0 on [2,oo)
    t=np.abs(t); f=lambda x: np.exp(-1/x) if x>0 else 0.0
    return 1.0 if t<=1 else 0.0 if t>=2 else f(2-t)/(f(2-t)+f(t-1))
def chi(t):
    t=abs(t); f=lambda x: np.exp(-1/x) if x>0 else 0.0
    return 1.0 if t<=2 else 0.0 if t>=3 else f(3-t)/(f(3-t)+f(t-2))
alpha=lambda s: bump(s/tau)-bump(2*s/tau); m=lambda s: chi(s/tau)**2*((s/tau)**2+R**-6)**(-1/3)
d=lambda f,s: (f(s+1e-6)-f(s-1e-6))/2e-6
def dm(s):
    if abs(s)<1.9*tau: r=s/tau; return -(2/3)*r*(r*r+R**-6)**(-4/3)/tau
    return d(m,s)
# (1)
D=9; Y=5; worst=0
for _ in range(40):
    a=rng.normal(size=(Y,D))*2; v0=rng.normal(size=D); r=np.linalg.norm(v0-a,axis=1)-rng.uniform(-1.5,1.5,Y); r[0]=np.linalg.norm(v0-a[0])-rng.choice([-1,1])*rng.uniform(.6,1.8); p=0
    def Z(v):
        w=v-a; n=np.linalg.norm(w,axis=1); P=w/n[:,None]; s=n-r; A=np.eye(D)+sum(m(s[y])*np.outer(P[y],P[y]) for y in range(Y) if y!=p); return alpha(s[p])*(np.linalg.solve(A,P[p])-P[p])
    w=v0-a; n=np.linalg.norm(w,axis=1); P=w/n[:,None]; s=n-r; U=[(np.eye(D)-np.outer(P[y],P[y]))/n[y] for y in range(Y)]
    B=np.linalg.inv(np.eye(D)+sum(m(s[y])*np.outer(P[y],P[y]) for y in range(Y) if y!=p)); h=B @ P[p]; c=P @ h; al=alpha(s[p]); I=np.eye(D); oth=[y for y in range(Y) if y!=p]
    T=d(alpha,s[p])*np.outer(h-P[p],P[p])+al*(B-I) @ U[p]-al*B @ sum(dm(s[y])*c[y]*np.outer(P[y],P[y])+m(s[y])*c[y]*U[y]+m(s[y])*np.outer(P[y],U[y] @ h) for y in oth)
    e=1e-5; J=np.array([(Z(v0+e*x)-Z(v0-e*x))/(2*e) for x in I]).T; worst=max(worst,np.abs(J-T).max()/(1e-3+np.abs(T).max()))
print("(1) derivative of Z_{p,tau}: relative difference to finite differences %.1e"%worst)
# (2)
r1=r2=r3=rc=0.0
for it in range(4000):
    Y=rng.integers(2,12); D=rng.integers(2,14); P=rng.normal(size=(Y,D)); k=rng.integers(0,3)
    if k==1: P=P[0]+10**rng.uniform(-3,0)*rng.normal(size=(Y,D))          # nearly parallel
    P/=np.linalg.norm(P,axis=1)[:,None]; s=rng.choice([-1,1],Y)*10**rng.uniform(-9,.45,Y); M=np.array([m(x) for x in s]); dM=np.array([dm(x) for x in s]); I=np.eye(D); full=I+(P.T*M) @ P
    Ainv=lambda S: np.linalg.inv(I+(P[S].T*M[S]) @ P[S]); idx=np.arange(Y); G=np.array([sum(M[z]*(P[z] @ P[y])**2 for z in idx if z!=y) for y in idx]); dd=np.array([P[y] @ Ainv(idx!=y) @ P[y] for y in idx])
    r1=max(r1,(1-dd-G).max(),(1/(1+G)-dd).max()); lhs=0; Sig=np.zeros(Y); H={}
    for p in idx:
        if not .5<=abs(s[p])<=2: continue
        B=Ainv(idx!=p); h=B @ P[p]; c=P @ h; Sig+=np.where(idx!=p,c**2,0); o=idx!=p; L=P[o] @ B @ P[o].T; ay=dM[o]*c[o]; lhs+=ay @ (L**2) @ ay
        y0=rng.integers(Y)
        if y0!=p: M2=M.copy(); M2[y0]=R**2; B2=np.linalg.inv(I+(P[o].T*M2[o]) @ P[o]); r2=max(r2,abs(P[y0] @ B2 @ P[p])*2*R)
    b=np.minimum(dd,G)/(1+M*dd)**2; r3=max(r3,(Sig[b>0]/b[b>0]).max() if (b>0).any() else 0); rhs=((1+M)*(np.abs(s)<=3)*G).sum(); rc=max(rc,lhs/rhs if rhs>0 else 0)
print("(2) (F1): max violation %.1e; (F2): max of 2R|<P_y,h_p>| = %.3f (<=1); (F3): max ratio %.2f; 5.3(c): max of sum|S_c|^2/[tau^-2 sum(1+m_y)1{|s_y|<=3tau}G_y] = %.2f"%(r1,r2,r3,rc))
# (3)
bad=0; mx=0
for _ in range(200):
    V=rng.integers(2,9); l=rng.integers(1,9); E=rng.integers(0,V,(l,2)); k=rng.integers(1,V+1); term=set(rng.permutation(V)[:k]); logs=[]
    for code in range(2**l):
        sg=np.array([1-2*((code>>i)&1) for i in range(l)]); par=list(range(V))
        def f(x):
            while par[x]!=x: x=par[x]
            return x
        for i in range(l):
            if sg[i]==-1: par[f(E[i][0])]=f(E[i][1])
        root=[f(x) for x in range(V)]; T=sorted({root[t] for t in term}); b=[len({root[e] for e in E[i]}&set(T)) for i in range(l)]; Ds=[]
        for sub in range(2**len(T)):
            S={T[j] for j in range(len(T)) if (sub>>j)&1}; Ds.append(sum(sg[i] for i in range(l) if {root[e] for e in E[i]}&S))
        if abs(4*np.mean(Ds)-Ds[-1]-(sg @ np.array(b)))>1e-9: bad+=1
        logs.append(max(abs(x) for x in Ds))
    for t in (.3,1.,2.): mx=max(mx,np.log(np.mean(np.exp(t*np.array(logs))))-((k+1)*np.log(2)+l*t*t/2))
print("(3) Lemma 3.1: colouring identity violated %d times; max of log E e^{tX}-[(k+1)log2+l t^2/2] = %.3f (<=0)"%(bad,mx))
