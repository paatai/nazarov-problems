# Algebra check of Section 10 (Theorem C) in a finite model: 3 levels, 2 cells per cell, 2 cubes P per cell of level 3 (16 cubes P), Phi=1.
# T_0^(i): random non-symmetric matrices acting inside the cells of level i-1; b_R^1, b_R^2: random with mean 1 on R.
# All kernels (C1)-(C5) are assembled; for random "cubes" Q (level, set RR(Q), types t(Q,R), cut places) the outputs T_1 b_Q^1, T_1^* b_Q^2 are compared
# with -sum a_kap(P) theta_P (resp. a') plus the terms -|R| psi'_2, -|R| psi_2 on the ball B_{m+2} of every cut ray.
import numpy as np
rng=np.random.default_rng(11); K=3; nP=16; I_=3; M=6
cells={k:[list(range(a,a+nP//2**k)) for a in range(0,nP,nP//2**k)] for k in range(0,K+1)}
def run(seed):
    rng=np.random.default_rng(seed)
    T0={i:np.zeros((nP,nP)) for i in range(1,K+1)}
    for i in T0:
        for R in cells[i-1]: T0[i][np.ix_(R,R)]=rng.normal(size=(len(R),len(R)))
    b={};
    for k in range(1,K+1):
        for s in (1,2):
            v=np.zeros(nP)
            for R in cells[k]:
                w=rng.normal(size=len(R)); v[R]=w-w.mean()+1
            b[k,s]=v
    types=[(k,t) for k in range(1,K+1) for t in (0,1) if not (k==K and t==1)]
    loc=lambda A,k,f: sum((A@(f*np.isin(np.arange(nP),R)))*np.isin(np.arange(nP),R) for R in cells[k])
    al={}; alp={}
    for (k,t) in types:
        al[k,t]=sum([T0[i]@b[k,1] for i in range(k+t+1,K+1)],np.zeros(nP)); alp[k,t]=sum([T0[i].T@b[k,2] for i in range(k+t+1,K+1)],np.zeros(nP))
    F={(P,c,e):al[c][P]*b[e[0],2][P]-b[c[0],1][P]*alp[e][P] for P in range(nP) for c in types for e in types}
    # points
    n=0; idx={}
    def new(name,m):
        nonlocal n; idx[name]=np.arange(n,n+m); n+=m
    for P in range(nP):
        new(('main',P),3)
        for i in range(I_): new(('w',P,i),4)
    KK={j:[c for c in types if c[0]<=j] for j in range(1,K+1)}
    path={}; rays={}
    for j in range(1,K+1):
        for r,R in enumerate(cells[j]):
            seq=[]
            for P in R: seq+= [('p',j,r,'C',P),('p',j,r,'x',P)]
            vs=[v for v in (1,2,3) if (v==1 and j>=2) or (v==2 and 2<=j<K) or (v==3 and j<K)]
            for v in vs: seq.append(('p',j,r,'G',v))
            for g in seq: new(g,2*len(KK[j]))
            path[j,r]=seq; rays[j,r]=vs
            for v in vs:
                for i in range(M+1): new(('r',j,r,v,i),4)
    E={k:np.exp(rng.uniform(0,1.5)) for k in idx}; Ep={k:np.exp(rng.uniform(0,1.5)) for k in idx}
    def vec(name,entries):
        f=np.zeros(n)
        for a,x in entries: f[idx[name][a]]=x
        return f
    e1=lambda B,A:vec(B,[(0,A[B]),(1,-A[B])]); e2=lambda B,A:vec(B,[(2,A[B]),(3,-A[B])]); ps2=lambda B,A:vec(B,[(2,1/A[B])]); d1=lambda B,A:vec(B,[(0,1/A[B])])
    u=lambda G,j,c,A:vec(G,[(2*KK[j].index(c),A[G]),(2*KK[j].index(c)+1,-A[G])]) if c in KK[j] else np.zeros(n)
    du=lambda G,j,c,A:vec(G,[(2*KK[j].index(c),1/A[G])])
    T1=np.zeros((n,n))
    def add(x,y):
        a,b_=np.nonzero(x)[0],np.nonzero(y)[0]; T1[np.ix_(a,b_)]+=np.outer(x[a],y[b_])
    def lemma2(f,g,be,bg,ps,pg):
        G1=be@g.T; G2=f@bg.T; assert abs(G1-G2).max()<1e-8*(1+abs(G1).max()),abs(G1-G2).max()
        assert abs(f@ps.T-np.eye(len(f))).max()<1e-10 and abs(g@pg.T-np.eye(len(f))).max()<1e-10
        a=np.nonzero(abs(be).sum(0)+abs(pg).sum(0))[0]; b_=np.nonzero(abs(bg).sum(0)+abs(ps).sum(0))[0]
        T1[np.ix_(a,b_)]+=be[:,a].T@ps[:,b_]+pg[:,a].T@bg[:,b_]-pg[:,a].T@G1.T@ps[:,b_]
    theta={}
    for P in range(nP):
        th=np.zeros(n); th[idx['main',P]]=1
        for i in range(I_): th[idx['w',P,i]]=1
        theta[P]=th; psi=vec(('main',P),[(1,1.)]); B=[('w',P,i) for i in range(I_)]
        add(-th+d1(B[0],Ep),psi); add(psi,-th+d1(B[0],E))
        for i in range(I_-1): add(-d1(B[i],Ep)+d1(B[i+1],Ep),ps2(B[i+1],E)); add(ps2(B[i+1],Ep),-d1(B[i],E)+d1(B[i+1],E))
        C={j:('p',j,next(r for r,R in enumerate(cells[j]) if P in R),'C',P) for j in range(1,K+1)}; L=B[-1]
        f=np.array([b[c[0],1][P]*e1(L,E)+al[c][P]*e2(L,E)+sum(u(C[j],j,c,E) for j in C) for c in types])
        g=np.array([b[c[0],2][P]*e1(L,Ep)+alp[c][P]*e2(L,Ep)+sum(u(C[j],j,c,Ep) for j in C) for c in types])
        be=np.array([-al[c][P]*d1(L,Ep)+sum(F[P,c,e]*du(C[max(c[0],e[0])],max(c[0],e[0]),e,Ep) for e in types) for c in types]); bg=np.array([-alp[c][P]*d1(L,E) for c in types])
        lemma2(f,g,be,bg,np.array([du(C[K],K,c,E) for c in types]),np.array([du(C[K],K,c,Ep) for c in types]))
    co={}; X={}
    for (j,r),vs in rays.items():
        R=cells[j][r]; b1,b2=b[j,1],b[j,2]; av=lambda w:w[R].mean(); Tn=T0.get(j+1,np.zeros((nP,nP)))
        for v in vs:
            X[j,v]=[c for c in types if c[0]==j] if v==1 else [(j,1)]; y={c:0. for c in KK[j]}; yp=dict(y)
            for c in KK[j]:
                k,t=c
                if v==1 and k<j: y[c]=av(b2*sum([T0[i]@b[k,1] for i in range(k+t+1,j+1)],np.zeros(nP))); yp[c]=av(b1*sum([T0[i].T@b[k,2] for i in range(k+t+1,j+1)],np.zeros(nP)))
                if v==2 and k<j: y[c]=av(b2*(Tn@b[k,1])); yp[c]=av(b1*(Tn.T@b[k,2]))
                if v==3 and c==(j,0): y[c]=av(b2*(Tn@b1)); yp[c]=y[c]
            co[j,r,v]=(y,yp)
    for (j,r),seq in path.items():
        R=cells[j][r]; S=len(R); kk=KK[j]; Fm=np.zeros((len(kk),len(kk)))
        Fv={v:np.array([[co[j,r,v][0][c]*(e in X[j,v])-(c in X[j,v])*co[j,r,v][1][e] for e in kk] for c in kk]) for v in rays[j,r]}
        for a,G in enumerate(seq):
            if G[3]=='C': Fm=Fm+np.array([[F[G[4],c,e] if max(c[0],e[0])==j else 0. for e in kk] for c in kk])
            if G[3]=='G':
                v=G[4]; Fm=Fm-S*Fv[v]; B0=('r',j,r,v,0); y,yp=co[j,r,v]
                f=np.array([u(G,j,c,E)+(e1(B0,E) if c in X[j,v] else y[c]*e2(B0,E)) for c in kk]); g=np.array([u(G,j,c,Ep)+(e1(B0,Ep) if c in X[j,v] else yp[c]*e2(B0,Ep)) for c in kk])
                be=np.array([-S*sum(Fv[v][ic,ie]*du(G,j,e,Ep) for ie,e in enumerate(kk))+y[c]*S*d1(B0,Ep) for ic,c in enumerate(kk)]); bg=np.array([yp[c]*S*d1(B0,E) for c in kk])
                lemma2(f,g,be,bg,np.array([du(G,j,c,E) for c in kk]),np.array([du(G,j,c,Ep) for c in kk]))
                BB=[('r',j,r,v,i) for i in range(M+1)]
                for i in range(M-1):
                    o=(i<=M-3); add(S*(-d1(BB[i],Ep)+o*d1(BB[i+1],Ep)),ps2(BB[i+2],E)); add(S*ps2(BB[i+2],Ep),-d1(BB[i],E)+o*d1(BB[i+1],E))
            if a+1<len(seq):
                H=seq[a+1]
                for ic,c in enumerate(kk): add(sum(Fm[ic,ie]*(-du(G,j,e,Ep)+du(H,j,e,Ep)) for ie,e in enumerate(kk)),du(H,j,c,E))
            else: assert abs(Fm).max()<1e-9,('flux left',j,r,abs(Fm).max())
    worst=0
    for trial in range(40):
        k=int(rng.integers(1,K+1)); f=np.zeros(n); g=np.zeros(n); tf=np.zeros(n); tg=np.zeros(n)
        for r,R in enumerate(cells[k]):
            if rng.random()<.35: continue
            c=(k,0 if k==K else int(rng.integers(0,2)))
            for P in R:
                m=('main',P); f+=vec(m,[(0,b[k,1][P]),(1,al[c][P]),(2,-al[c][P])]); g+=vec(m,[(0,b[k,2][P]),(1,alp[c][P]),(2,-alp[c][P])])
                for i in range(I_): B=('w',P,i); f+=b[k,1][P]*e1(B,E)+al[c][P]*e2(B,E); g+=b[k,2][P]*e1(B,Ep)+alp[c][P]*e2(B,Ep)
                tf-=al[c][P]*theta[P]; tg-=alp[c][P]*theta[P]
            for j in range(k,K+1):
                for r2,R2 in enumerate(cells[j]):
                    if R2[0] not in R: continue
                    for G in path[j,r2]: f+=u(G,j,c,E); g+=u(G,j,c,Ep)
                    for v in rays[j,r2]:
                        BB=[('r',j,r2,v,i) for i in range(M+1)]; y,yp=co[j,r2,v]
                        if c in X[j,v]:
                            m=int(rng.integers(0,M-1)); f+=sum(e1(B,E) for B in BB[:m+1]); g+=sum(e1(B,Ep) for B in BB[:m+1]); tf-=len(R2)*ps2(BB[m+2],Ep); tg-=len(R2)*ps2(BB[m+2],E)
                        else: f+=y[c]*sum(e2(B,E) for B in BB); g+=yp[c]*sum(e2(B,Ep) for B in BB)
        worst=max(worst,abs(T1@f-tf).max(),abs(T1.T@g-tg).max())
    return worst,n,abs(T1).max()
W=[run(s) for s in range(4)]
print('points: %d, largest kernel entry %.1e; largest error over 4 random models x 40 random cubes: %.1e'%(W[0][1],max(w[2] for w in W),max(w[0] for w in W)))
