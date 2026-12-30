# Curated by Paata Ivanisvili
# Theorems 7, 8, 9: tests of every identity with random data (nothing about positivity)
import numpy as np, itertools
rng=np.random.default_rng(3)
def herm(A): return A.conj().T
# ---------- Theorem 7
def X(y): return np.array([[0,np.exp(1j*y)],[np.exp(-1j*y),0]])
for n in (2,3,4):
    sets=[tuple(b) for b in itertools.product((0,1),repeat=n)]
    fh={S:rng.normal()+1j*rng.normal() for S in sets}
    def F(y,w=lambda S:1):
        M=np.zeros((2**n,2**n),complex)
        for S in sets:
            K=np.eye(1)
            for j in range(n): K=np.kron(K,X(y[j]) if S[j] else np.eye(2))
            M+=fh[S]*w(S)*K
        return M
    y=rng.uniform(0,2*np.pi,n); M=F(y)
    vals=[sum(fh[S]*np.prod([x[j] for j in range(n) if S[j]]) for S in sets) for x in itertools.product((1,-1),repeat=n)]
    ev=np.linalg.eigvals(M); d=max(min(abs(ev-v)) for v in vals); d2=max(min(abs(np.array(vals)-e)) for e in ev)
    h=1e-3; lap=sum((-F(y+2*h*np.eye(n)[j])+16*F(y+h*np.eye(n)[j])-30*M+16*F(y-h*np.eye(n)[j])-F(y-2*h*np.eye(n)[j]))/(12*h*h) for j in range(n))
    print("Thm 7 n",n,"normal",np.abs(M @ herm(M)-herm(M) @ M).max(),"spectrum",d,d2,"-Lap F = F_{Nf}:",np.abs(-lap-F(y,lambda S:sum(S))).max(),"tr|F|^3-E|f|^3:",abs((np.linalg.svd(M,compute_uv=False)**3).mean()-np.mean(np.abs(vals)**3)))
# ---------- Theorem 8
def symm(levels):
    raw={}
    def orb(s): a,b,c,d=s; return min([(a,b,c,d),(d,c,b,a),(b,a,d,c),(c,d,a,b)])
    def g(*s):
        k=orb(s)
        if k not in raw: raw[k]=rng.normal()
        return raw[k]
    return g
for (nd,L) in ((1,2),(2,2),(3,3)):
    pts=[p for p in itertools.product(range(-2,3),repeat=nd) if any(p)]; pts=[pts[i] for i in rng.permutation(len(pts))[:9]]; Lam=[np.array(p) for p in pts]
    H={tuple(p):rng.normal(size=(L,L))+1j*rng.normal(size=(L,L)) for p in Lam}; lev=lambda p:int(p @ p)
    beta=symm(None); a0=symm(None); c=rng.uniform(.1,1)
    a=lambda s1,s2,s3,s4:(s1+s2+s3+s4)/4-c+.5*(a0(s1,s2,s3,s4)-a0(s2,s3,s4,s1))
    lhs4=0;lhsE=0;S1=0;S2=0;err=0;quad=[]
    for p1 in Lam:
        for p2 in Lam:
            for p3 in Lam:
                p4=tuple(p2-p1+p3-0*p3) if False else tuple(-p1+p2-p3+0*p1)  # -xi1+xi2-xi3+xi4=0
                p4=tuple(p1-p2+p3)
                if p4 not in H: continue
                p4=np.array(p4); T=np.trace(herm(H[tuple(p1)]) @ H[tuple(p2)] @ herm(H[tuple(p3)]) @ H[tuple(p4)])/L
                s=[lev(p1),lev(p2),lev(p3),lev(p4)]; u=lev(p1-p2); v=lev(p2-p3); assert u==lev(p4-p3) and v==lev(p1-p4)
                lhs4+=T; lhsE+=lev(p4)*T
                G=a(*s)+beta(s[1],s[2],s[3],s[0])*u-beta(*s)*v; sh=(s[1],s[2],s[3],s[0]); Gs=a(*sh)+beta(*(sh[1],sh[2],sh[3],sh[0]))*v-beta(*sh)*u
                S1+=G*T; S2+=Gs*T
                if u>0:
                    eta=(p1-p2).astype(float); z=p1-eta/2; zt=p4-eta/2; zp=z-(z @ eta)/u*eta; ztp=zt-(zt @ eta)/u*eta; dp=(s[0]-s[1])/2; dq=(s[3]-s[2])/2; S=sum(s)
                    K=a(*s)+(beta(*sh)+.5*beta(*s))*u-.5*beta(*s)*S+2*beta(*s)*dp*dq/u
                    err=max(err,abs(G-K-2*beta(*s)*(zp @ ztp)))
                    assert dp**2<=u*((s[0]+s[1])/2-u/4)+1e-9 and dq**2<=u*((s[2]+s[3])/2-u/4)+1e-9
                else: err=max(err,abs(G-(a(*s)-.5*beta(*s)*sum(s))-2*beta(*s)*(p1 @ p4)))
    # independent evaluation of the integrals on a grid
    m=9; g=2*np.pi*np.arange(m)/m; I4=0; IE=0
    for y in itertools.product(g,repeat=nd):
        FM=sum(H[tuple(p)]*np.exp(1j*(p @ np.array(y))) for p in Lam); LM=sum(lev(p)*H[tuple(p)]*np.exp(1j*(p @ np.array(y))) for p in Lam)
        I4+=np.trace(herm(FM) @ FM @ herm(FM) @ FM)/L/m**nd; IE+=np.trace(herm(FM) @ FM @ herm(FM) @ LM)/L/m**nd
    print("Thm 8 dim",nd,"L",L,"int tr|F|^4 (sum vs grid):",abs(lhs4-I4),"energy:",abs(lhsE-IE),"identity 2[E-c I]=S1+S2:",abs(2*(lhsE.real-c*lhs4.real)-(S1+S2).real),abs((S1+S2).imag),"kernel identity:",err,"size",abs(lhs4))
# ---------- Theorem 9
for (n,L) in ((3,2),(4,2)):
    sets=[S for S in itertools.product((0,1),repeat=n) if any(S)]; H={S:rng.normal(size=(L,L))+1j*rng.normal(size=(L,L)) for S in sets}
    beta=symm(None); a0=symm(None); g0=symm(None); c=.37
    a=lambda *s:sum(s)/2-c+.5*(a0(*s)-a0(s[1],s[2],s[3],s[0])); gam=lambda *s:g0(*s)-g0(s[1],s[2],s[3],s[0])
    xor=lambda A,B:tuple((x+y)%2 for x,y in zip(A,B)); tot=0;U=0;E=0;k4=0;M1=0;M2=0;err=0
    for S1_ in sets:
        for S2_ in sets:
            for S3_ in sets:
                S4_=xor(xor(S1_,S2_),S3_)
                if S4_ not in H: continue
                T=np.trace(herm(H[S1_]) @ H[S2_] @ herm(H[S3_]) @ H[S4_])/L; Q=(S1_,S2_,S3_,S4_); s=[sum(x) for x in Q]
                un=sum(max(x[j] for x in Q) for j in range(n)); k=sum(min(x[j] for x in Q) for j in range(n)); TT=xor(S1_,S2_); TP=xor(S2_,S3_); t=sum(TT); tp=sum(TP)
                assert un==sum(s)/2-k
                tot+=T; U+=un*T; E+=s[3]*T; k4+=k*T; sh=(s[1],s[2],s[3],s[0])
                M=a(*s)+beta(*sh)*t-beta(*s)*tp+(gam(*s)-1)*k; Ms=a(*sh)+beta(*s)*tp-beta(*sh)*t+(gam(*sh)-1)*k; M1+=M*T; M2+=Ms*T
                dp=(s[0]-s[1])/2; dq=(s[3]-s[2])/2
                chi=lambda S,i:1 if S[i] else -1
                r=sum((chi(S1_,i)-2*dp/t)*(chi(S4_,i)-2*dq/t) for i in range(n) if TT[i]) if t else 0
                K=a(*s)+(beta(*sh)+.5*beta(*s))*t-.5*beta(*s)*sum(s)+(2*beta(*s)*dp*dq/t if t else 0)
                ab=sum(1 for j in range(n) if not TT[j] and S1_[j] and S4_[j]); assert ab==k
                err=max(err,abs(M-K-.5*beta(*s)*r-(2*beta(*s)+gam(*s)-1)*k))
    # direct evaluation on the cube
    xs=list(itertools.product((1,-1),repeat=n)); W=lambda S,x:np.prod([x[j] for j in range(n) if S[j]])
    f={x:sum(H[S]*W(S,x) for S in sets) for x in xs}; Nf={x:sum(sum(S)*H[S]*W(S,x) for S in sets) for x in xs}
    q=lambda A:np.trace(herm(A) @ A @ herm(A) @ A).real/L
    flip=lambda x,j:tuple(-x[i] if i==j else x[i] for i in range(n))
    EE=np.mean([sum(q((f[x]+f[flip(x,j)])/2) for j in range(n)) for x in xs]); D4=np.mean([sum(q((f[x]-f[flip(x,j)])/2) for j in range(n)) for x in xs]); F4=np.mean([q(f[x]) for x in xs]); EN=np.mean([np.trace(herm(f[x]) @ f[x] @ herm(f[x]) @ Nf[x]).real/L for x in xs])
    print("Thm 9 n",n,"n E tr|f|^4-sum E tr|E_jf|^4 = sum |union| tr:",abs(n*F4-EE-U.real),"2(U-c tot)=M1+M2:",abs(2*(U-c*tot)-(M1+M2)),"kernel identity",err,"2Re E|f|^2f*Nf = U+K:",abs(2*EN-(U+k4).real),"K = sum E tr|D_jf|^4:",abs(k4.real-D4))
