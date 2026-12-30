# Curated by Paata Ivanisvili
# The function f = sum_k s_k d_k e(R_k t) D_{n_k}(P_k t + a_k/2) E_{L_k}(t) of constructor_A.md, Section 4, with L_k = 2^k, a_k = alpha/k,
# n_k = ceil(beta*k/alpha), d_k = 1/n_k, evaluated at random points t with exact integer arithmetic for the phases mod 1.
# Printed: M = sum 1/n_k, the integral of |f| over (0,1) (stratified Monte Carlo), W = sum |a_lambda|/rank, and the quotients.
import random, math, cmath, sys
def run(K, alpha, beta, seed, npts0, npts1, k0=2):
    rnd=random.Random(seed); B=K+90; mask=(1<<B)-1; mask2=(1<<(B+1))-1; sc=2.0**-B
    ks=list(range(k0,K+1)); a={k:alpha/k for k in ks}; n={k:math.ceil(beta*k/alpha) for k in ks}
    s={k:rnd.choice((-1,1)) for k in ks}
    R={};r=0
    for k in ks:
        R[k]=r; r+=4*n[k]*((1<<k)+1)
    def f(T):
        sh=max(0,T.bit_length()-60); t=math.ldexp(T>>sh,sh-B)
        st=math.sin(math.pi*t); tot=0j
        for k in ks:
            y=(((T<<k)+T)&mask)
            y=math.ldexp(y>>max(0,B-60),max(0,B-60)-B) if B>60 else y*sc
            y=y-a[k]*t+a[k]/2
            sy=math.sin(math.pi*y); nk=n[k]
            q=nk if abs(sy)<1e-12 else math.sin(math.pi*nk*y)/sy
            D=(q/nk)**4*nk
            if D<1e-7: continue
            x=(T<<k)&mask2; x=math.ldexp(x>>max(0,B-60),max(0,B-60)-B)
            E=math.sin(math.pi*x)/st
            z=(R[k]*T)&mask; z=math.ldexp(z>>max(0,B-60),max(0,B-60)-B)
            # phases: e(2(n-1)y) from D, (L-1)t/2 = (x - t)/2 from E
            tot+=s[k]/nk*D*E*cmath.exp(2j*math.pi*(z+2*(nk-1)*y+(x-t)/2))
        return abs(tot)
    I=0.0
    for shell in range(0,K+8):
        m=npts0 if shell<6 else npts1
        lo=2.0**(-shell-2)
        acc=0.0
        for _ in range(m):
            T=(1<<(B-shell-2))+rnd.getrandbits(B-shell-2)
            acc+=f(T)
        I+=2*lo*acc/m
    # right-hand side with ranks
    W=0.0; ratioN=0.0  # N_{k-1}/L_k
    M=sum(1/n[k] for k in ks)
    for k in ks:
        nk=n[k]; one=[1.0]*nk; c=[1.0]
        import numpy as np
        c=np.convolve(np.convolve(one,one),np.convolve(one,one))/nk**3
        i=np.arange(len(c)); W+=float((c*np.log1p(1/(ratioN+i+1e-300)) if ratioN>0 else np.r_[c[0]*k*math.log(2),c[1:]*np.log1p(1/i[1:])]).sum())/nk
        ratioN=(ratioN+len(c))/2
    return M,I,W
if __name__=="__main__":
    print("   K   M=sum 1/n_k   int|f|   int|f|/M     W    int|f|/W",flush=True)
    cases=((10,3000,300),(30,2500,150),(100,1200,30),(300,500,8),(900,250,2))
    if len(sys.argv)>1: cases=[c for c in cases if c[0]==int(sys.argv[1])]
    for K,p0,p1 in cases:
        M,I,W=run(K,1.0,2.0,K,p0,p1)
        print(f"{K:5d} {M:10.4f} {I:10.4f} {I/M:10.4f} {W:8.4f} {I/W:9.4f}",flush=True)
