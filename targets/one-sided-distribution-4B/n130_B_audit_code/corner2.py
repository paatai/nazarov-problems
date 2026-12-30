# Curated by Paata Ivanisvili
# finite model of Proposition 7: x, xi in h*Z, |x|,|xi| <= sqrt(N)/2, h = N^{-1/2}; unitary DFT.
# sup of ||P_{<S}(f 1_{<T})|| and ||1_{<T}P_{<S}f|| over ||f||<=1 under the constraints of size eps (exact up to the factor sqrt(7))
import numpy as np, sys
N=int(sys.argv[1]); h=N**-.5; j=np.arange(N)-N//2
U=np.exp(-2j*np.pi*np.outer(j,j)/N)/N**.5; V=U.conj().T; x=j*h; I=np.eye(N)
def run(E,Sg,Tp,T,Sp,S,R,eps,corner=True):
    e=np.zeros(N,bool); e[E]=True; s=np.zeros(N,bool); s[Sg]=True
    rows=[I[((x<0)&~e)|(x>R)], U[((x<0)&~s)|(x>R)]]
    if corner:
        rows+= [U[x<S]*(x<Tp)[None,:]]                       # P_{<S}(f 1_{<T'})
        rows+= [(V[x<T][:,x<Sp]) @ U[x<Sp]]                    # 1_{<T} P_{<S'} f
    K=np.vstack([np.vstack(rows)/eps,I]); r=np.linalg.qr(K,mode='r')
    b1=U[x<S]*(x<T)[None,:]; b2=(V[x<T][:,x<S]) @ U[x<S]
    f=lambda b: np.linalg.norm(np.linalg.solve(r.conj().T,b.conj().T),2)
    return f(b1),f(b2)
NE=int(sys.argv[4]); rng=np.random.default_rng(int(sys.argv[2])); R=N**.5/4; X=N**.5/2
for tr in range(int(sys.argv[3])):
    T,S=-X*rng.uniform(.12,.2,2); Tp,Sp=-X*rng.uniform(.4,.5,2)
    def pts(lo,hi,n):   # n grid points in (lo,hi), away from the end points
        c=np.where((x>lo+.03*X)&(x<hi-.03*X))[0]; return rng.choice(c,n,replace=False)
    n1,n2=rng.integers(1,3,2)
    E=np.r_[pts(-X,Tp,NE),pts(Tp,T,n1),pts(T,0,1)]; Sg=np.r_[pts(-X,Sp,NE),pts(Sp,S,n2),pts(S,0,1)]
    out=[]
    for eps in (1e-2,1e-3,1e-4,1e-5,1e-6):
        a=run(E,Sg,Tp,T,Sp,S,R,eps); out.append(a)
    c=run(E,Sg,Tp,T,Sp,S,R,1e-6,False)
    l=np.log10(np.array(out)); print("chunk product %.4f, |E||Sigma| %.4f; log10 sup, first half:"%(n1*n2/N,len(E)*len(Sg)/N),np.round(l[:,0],2),"second half:",np.round(l[:,1],2),"| no corner data, eps=1e-6: %.2f %.2f"%tuple(np.log10(c)),flush=True)
