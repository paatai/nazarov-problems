# Curated by Paata Ivanisvili
# N004 with arbitrary coefficients, p > 2: Sawyer-type testing conditions for the family sum_J sigma_J a_J (Delta_J f) h_J, f -> T(fw), L^p(w) -> L^p(v).
#  (B)  example of the forward audit: v = 1, phases;   (B') auditor's example: w = 1, v = 1 + 2^N chi_{C_N} (Cantor type).
# Testing, all dyadic I in [0,1), integrals over [0,1): upper bound for every sigma by  (sum_{J in I} a^2|Delta|^2 chi_J)^(1/2)  [measure dx: dyadic square function theorem]
#  plus the positive sum over J strictly containing I.  Norm: square function (Khintchine).
import numpy as np, sys
def levels(f):
    L=[np.asarray(f,float)]
    while len(L[-1])>1: L.append((L[-1][0::2]+L[-1][1::2])/2)
    return L[::-1]
def testing(g,mu,a,q,D):
    """sup_I int U_I^q dmu / g(I),  U_I = (sum_{J in I} a_J^2 (Delta_J g)^2)^(1/2) + sum_{J strictly containing I} a_J g(I)/|J| chi_J ; g, mu step functions with 2^D cells"""
    G,M=levels(g),levels(mu); h=2.0**-D; best=0; both=[0,0]
    dl=[(G[l+1][1::2]-G[l+1][0::2])/2 for l in range(D)]
    S=np.zeros(2**D); T=[None]*(D+1); T[D]=S.copy()
    for l in range(D-1,-1,-1): S=S+np.repeat((a[l]*dl[l])**2,2**(D-l)); T[l]=S.copy()          # T[l] on an interval of level l: sum over J in I
    muc=np.asarray(mu,float)
    for l in range(D+1):
        n=2**(D-l)
        for i in range(2**l):
            m=G[l][i]*2.0**-l; loc=np.sqrt(T[l][i*n:(i+1)*n]); up=[a[k][i>>(l-k)]*m*2.0**k for k in range(l)]; s=sum(up)
            inn=((loc+s)**q*muc[i*n:(i+1)*n]).sum()*h; c=0; out=0
            for k in range(l): c+=up[k]; out+=c**q*(M[k][i>>(l-k)]*2.0**-k-M[k+1][i>>(l-k-1)]*2.0**-(k+1))
            best=max(best,(inn+out)/m); both[0]=max(both[0],(loc**q*muc[i*n:(i+1)*n]).sum()*h/m)
    return best,both[0]
def norm_quot(F,mu,w,f,a,p,D):       # ||S_a(fw)||_{L^p(mu)} / ||f||_{L^p(w)}
    G=levels(np.asarray(f)*w); S=np.zeros(2**D)
    for l in range(D): S+=np.repeat((a[l]*(G[l+1][1::2]-G[l+1][0::2])/2)**2,2**(D-l))
    return ((S**(p/2)*mu).sum()/2**D)**(1/p)/((np.abs(f)**p*w).sum()/2**D)**(1/p)
def exB(N,M,p):
    D=N*M; w=np.zeros(2**D); f=np.zeros(2**D); ph={}
    def rec(l,i,ph_i,y):
        n=2**(D-l)
        if ph_i==N: w[i*n:(i+1)*n]=y; f[i*n:(i+1)*n]=2.0**(N/p); return
        ph[(l,i)]=y; ll,ii=l,i
        for m in range(1,M+1): rec(ll+1,2*ii,ph_i+1,y/2); ll,ii=ll+1,2*ii+1
        nn=2**(D-ll); w[ii*nn:(ii+1)*nn]=(1+2.0**M)*y/2; f[ii*nn:(ii+1)*nn]=2.0**(ph_i/p)
    rec(0,0,0,1.0); W=levels(w); q=p/(p-1); eta=1.0/(N*M)
    a=[eta*W[l]**(-1/q) for l in range(D+1)]
    for (l,i),y in ph.items(): a[l][i]=y**(-1/q)
    return D,w,f,a
def exC(N,p):
    D=2*N; idx=np.arange(2**D); inC=np.ones(2**D,bool); f=np.zeros(2**D); comp=np.ones(2**D,bool); A=[]
    for n in range(N):
        A.append(comp.copy()); quarter=(idx>>(D-2*n-2))&3; f[comp&(quarter==1)]=2.0**(n/p); comp=comp&((quarter==0)|(quarter==2))
    v=1+2.0**N*comp; V=levels(v); a=[V[l]**(-1/p)/N for l in range(D+1)]
    for n in range(N):
        c=A[n][::2**(D-2*n)]; a[2*n][c]=V[2*n][c]**(-1/p)
    return D,v,f,a
if __name__=='__main__':
    print("=== (B) brute force, v=1: direct testing in L^p(dx) [with J in I only], dual testing in L^p'(w), quotient of the norm")
    for p in (3.0,4.0):
        q=p/(p-1)
        for N,M in ((2,2),(3,2),(4,2),(5,2),(6,2),(3,3),(4,3),(3,4)):
            D,w,f,a=exB(N,M,p); one=np.ones(2**D); d,dl=testing(w,one,a,p,D); e,_=testing(one,w,a,q,D); Q=norm_quot(None,one,w,f,a,p,D)
            print('p=%g N=%d M=%d: direct %.3f [%.3f], dual %.3f, quotient %.4f, /N^(1/2-1/p) = %.4f'%(p,N,M,d,dl,e,Q,Q/N**(.5-1/p)),flush=True)
    print('=== (B) recursion for large N'); 
    for p in (3.0,4.0):
        q=p/(p-1)
        for N in (16,256,4096,65536):
            M=int(np.floor(np.log2(N)))+1; t=2.0**-M; E=2.0**(-N/q); s=np.zeros(N); e=1.0            # e_i = E_i 2^{i/q}
            for i in range(N-1,-1,-1): en=(1-t)*e*2**(-1/q)+.5*(1+t); s[i]=en-e*2**(-1/q); e=en
            F=(1-t)**np.arange(N+1); c=np.cumsum(s**2); Sp=((F[:-1]-F[1:])*c**(p/2)).sum()+F[-1]*c[-1]**(p/2)
            fp=(F[:-1]-F[1:]/2).sum()+F[-1]; Q=(Sp/fp)**(1/p)
            j=np.arange(0,min(N,400)); r=np.cumsum(.25*2.0**(-2*j/p)); G=(1-t)**np.arange(len(j)+1); T=((G[:-1]-G[1:])*r**(p/2)).sum()+G[-1]*r[-1]**(p/2)
            print('p=%g N=%-6d M=%d quotient %.4f, /N^(1/2-1/p) = %.4f; min a|Delta(fw)| = %.3f; testing (J in I) at [0,1): %.4f'%(p,N,M,Q,Q/N**(.5-1/p),s.min(),T))
    print("=== (B') brute force, w=1, v=1+2^N chi_{C_N}: direct testing in L^p(v), dual testing in L^p'(dx), quotient; exact lower bound of the quotient")
    for p in (2.0,3.0,4.0,8.0):
        q=p/(p-1)
        for N in (1,2,3,4,5,6):
            D,v,f,a=exC(N,p); one=np.ones(2**D); d,_=testing(one,v,a,p,D); e,el=testing(v,one,a,q,D); Q=norm_quot(None,v,one,f,a,p,D)
            print("p=%g N=%d: direct %.3f, dual %.3f [%.4f], quotient %.4f, /N^(1/2-1/p) = %.4f"%(p,N,d,e,el,Q,Q/N**(.5-1/p)),flush=True)
