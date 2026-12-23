# Curated by Paata Ivanisvili
# Numerical check of the construction in Section 4 (n=1, truncated number of levels): averages of sigma_0, sparse sums, norm of H. Evidence only.
# sanity check of the construction of Section 4 of the paper, n=1, with Kp <= K levels (truncated)
import numpy as np
def build(N,r,Kp):
    eps=2.0**-(N-1)
    pieces=[]   # (a,b,level j, type): type C core, F target, S shell, L last level
    cubes=[(0.0,1.0)]
    fam=[]
    for j in range(Kp):
        nxt=[]
        for (p,l) in cubes:
            q=p+l/2
            h=2.0**-N*l
            pieces.append((q-h,q-h/2,j,'C')); pieces.append((q-h/2,q,j,'F')); pieces.append((q,q+h,j,'C'))
            fam.append((p,l,j)); 
            for i in range(2,N+1):
                for e in (0,1): fam.append((q-2.0**-i*l*e,2.0**-i*l,j))
            for i in range(1,N):
                s=2.0**(-r-i)*l
                for e in (0,1):
                    st = q-2.0**-i*l if e else q+2.0**-(i+1)*l
                    for t in range(2**(r-1)):
                        b=st+t*s
                        pieces.append((b,b+s/4,j,'S')); pieces.append((b+s/2,b+s,j,'S')); nxt.append((b+s/4,s/4))
        cubes=nxt
    for (p,l) in cubes: pieces.append((p,p+l,Kp,'L'))
    return eps,pieces,fam
def run(N,r,Kp):
    eps,P,fam=build(N,r,Kp); P.sort()
    a=np.array([x[0] for x in P]); b=np.array([x[1] for x in P]); lev=np.array([x[2] for x in P]); ty=np.array([x[3] for x in P])
    assert np.allclose(a[1:],b[:-1]) and a[0]==0 and b[-1]==1
    L=b-a; x=4.0**lev
    s0=np.where((ty=='C')|(ty=='F')|(ty=='L'),x,0.0)
    w=np.where(ty=='F',1/x,eps/x)
    cs=np.concatenate([[0],np.cumsum(s0*L)]); X=np.concatenate([a,[1.0]])
    # averages of sigma_0 over the family; sparse operator on F_0,F_1
    A=np.zeros(len(P)); mid=(a+b)/2
    bad=0
    for (p,l,j) in fam:
        i0=np.searchsorted(X,p+1e-15*0); i0=np.argmin(abs(X-p)); i1=np.argmin(abs(X-(p+l)))
        av=(cs[i1]-cs[i0])/l; bad=max(bad,abs(av/4.0**j-1)); A[i0:i1]+=av
    sp=min(A[(ty=='F')&(lev==j)].min()/4.0**j for j in range(Kp))
    # norm of H from L2(s0) to L2(w1_F) and L2(w), sources/targets piecewise constant
    src=np.where(s0>0)[0]
    def M(t):
        c=(a[t]+b[t])/2; h=L[t]
        d=c[:,None]-mid[src][None]; H=h[:,None]; J=L[src][None]
        F=lambda z: np.where(np.abs(z)>0,z*np.log(np.maximum(np.abs(z),1e-300)),0.0)
        sc=np.maximum(H,J); u,v,e=H/2/sc,J/2/sc,d/sc
        ex=sc*(F(e+u+v)-F(e-u+v)-F(e+u-v)+F(e-u-v)); far=np.abs(e)>50
        with np.errstate(divide='ignore',invalid='ignore'): fr=H*J/d
        G=np.where(far,fr,ex)
        return np.sqrt(w[t])[:,None]*G/np.sqrt(H*J)*np.sqrt(s0[src])[None]
    tF=np.where(ty=='F')[0]
    nF=np.linalg.norm(M(tF),2)
    nE=np.linalg.norm(M(np.where(ty!='F')[0]),2) if len(P)*len(src)<3e7 else float('nan')
    # H sigma_0 on F
    Hs=(M(tF)@np.sqrt(s0[src]*L[src]))/np.sqrt(w[tF]*L[tF])
    return bad,sp,nF,nE,np.max(np.abs(Hs)/4.0**lev[tF]),len(P)
print(" N  r Kp | max dev of averages | sparse on F_j / x_j | |H: s0->w on F| | |H: s0->w off F| | max |H s0|/x_j on F | pieces")
for N,r,Kp in ((4,4,1),(4,4,2),(5,5,1),(5,5,2),(6,6,1),(8,8,1),(10,10,1),(8,4,1),(16,4,1),(32,4,1),(48,4,1),(8,4,2),(6,4,2)):
    z=run(N,r,Kp); print("%2d %2d %d  |   %.1e   |  %6.2f  |  %6.3f  |  %6.3f  |  %6.3f  | %d"%(N,r,Kp,*z))
