# Curated by Paata Ivanisvili
# n=1: masses of omega, w, sigma on all node types of the tree of Section 8.1, characteristic over nodes,
# and the lower bounds of the sparse operators, compared with (8.14) and (8.21).  Units: logs of ell_k handled exactly.
from math import log2, ceil, log, inf
import sys
def run(J,p,m,ex,C5=4.0):
    n=1; r=m*p; rp=r/(r-1); pp=p/(p-1); L=max(4,ceil(C5*log2(J))); JL=J*L
    if ex=='c':
        s=max(2,pp); chi=J**(1/s); target=chi**(-rp)
    else: target=J**(-p/2)
    i0=5
    while 2.0**(4-i0)>target: i0+=1
    d=2.0**(4-i0)
    # densities in units: on a node of level k with distance t*ell_k: omega = 2^{-k} ell_k^{-1} * om(t)
    lam=2.0**(-L)
    def om(k,t):
        if k<=J-2: return 1/(JL*t)
        return max(1/(JL*t),(lam/2)/(t*t))
    # integrate over E_nu by midpoint in log scale; g = power of omega: omega^a
    def ring(k,a,t0,t1,N=40):   # one-sided integral of om^a dt over (t0,t1)
        h=(t1/t0)**(1/N); S=0; t=t0
        for _ in range(N):
            S+=om(k,t*h**.5)**a*(t*h-t); t*=h
        return S
    aw = 1 if ex=='c' else -(r-1)        # w0=omega^aw
    as_= -1/(r-1) if ex=='c' else 1      # sigma0=omega^as
    gw = -(r-1) if ex=='c' else 1        # w = w0*Gamma^gw on peaks
    gs = 1 if ex=='c' else -1/(r-1)
    # core: omega = 2^{-J+1} (ell_J/2)^{-1}: normalized with 2^{-J} ell_J^{-1}: value 4 ; length 1
    # normalized mass of level k: w(D_I)=W_k * (2^{-k} ell_k^{-1})^{aw} ell_k ; same for sigma
    W=[0]*(J+1); S=[0]*(J+1); W[J]=4.0**aw; S[J]=4.0**as_
    sup=0; info=None
    peakmax=0; res={}
    for k in range(J-1,-1,-1):
        # factor from level k+1 to level k: (2^{-k-1} ell_{k+1}^{-1})^a ell_{k+1} / ((2^{-k} ell_k^{-1})^a ell_k) = (1/(2 lam))^a lam
        fw=(1/(2*lam))**aw*lam; fs=(1/(2*lam))**as_*lam
        w=W[k+1]*fw; sg=S[k+1]*fs
        def alpha(R): return w/(2*R)*(sg/(2*R))**(r-1)   # powers of 2^{-k} ell_k cancel: aw + (r-1)as = 0
        for i in range(L,2,-1):
            t0=lam/2 if i==L else 2.0**(-i-1); t1=2.0**(-i)
            w+=2*ring(k,aw,t0,t1); sg+=2*ring(k,as_,t0,t1)
            sup=max(sup,alpha(t1))
        w*=2; sg*=2
        # rest of D_I: gaps [-1/2,-3/8],[−1/8,1/8],[3/8,1/2]
        w+=2*ring(k,aw,1/8,1/4); sg+=2*ring(k,as_,1/8,1/4)    # t = distance to nearest c_{I+-}: outer gaps t in (1/8,1/4)
        # middle: |x|<1/8 : t in (1/8,1/4) both sides ; subtract peak |x|<1/16: t in (3/16,1/4)
        w+=2*ring(k,aw,1/8,3/16); sg+=2*ring(k,as_,1/8,3/16)
        if k<=J-2:
            pw=ps=0; om0=om(k,0.22)
            for i in range(i0,3,-1):
                a,b=(0,2.0**(-i)) if i==i0 else (2.0**(-i-1),2.0**(-i))
                N=1 if i==i0 else 20
                for q in range(N):
                    x=(a+b)/2 if N==1 else a+(b-a)*(q+.5)/N; h=(b-a)/N
                    G=max(16*x,d)**(-n-1); o=om(k,.25-x)
                    pw+=2*h*o**aw*G**gw; ps+=2*h*o**as_*G**gs
                al=pw/(2*b)*(ps/(2*b))**(r-1); peakmax=max(peakmax,al)
            res[k]=(pw,ps); w+=pw; sg+=ps
        else:
            w+=2*ring(k,aw,3/16,1/4); sg+=2*ring(k,as_,3/16,1/4)
        W[k]=w; S[k]=sg; sup=max(sup,alpha(.5))
    winf=JL**-aw if ex=='c' else JL**(r-1)
    ext=(W[0]+ (1/JL if ex=='c' else JL**(r-1)))*(S[0]+(JL**(1/(r-1)) if ex=='c' else 1/JL))**(r-1)
    # sparse operators
    if ex=='c':
        pred_w=JL*chi**r; pred_A=J*L**(1/p)*chi**m
        # f=sum phi_I sigma 1_{B_I}; av over ell_k (cube comparable): 2^{k/r} factors cancel
        av=[ (1/J)**(1/r)*res[k][1]**(1/rp) for k in range(J-1)]
        A=sum(a**m for a in av)*(4.0)**(1/p)      # core mass omega = 4*1 (sum over 2^J balls) -> W-mass 4
        return L,sup/pred_w,ext/pred_w,peakmax/chi**r,A/pred_A,W[0],S[0]
    else:
        pred_w=JL**(r-1)*J**(p/2); pred_A=J**(m+.5)*L**(m-1/p)
        num=sum((S[k])**r*res[k][0] for k in range(J-1))   # sum over 2^k words: 2^k*(2^{-k})^r*(2^k)^{r-1}=1
        A=num**(1/p)/S[0]**(1/p)
        return L,sup/pred_w,ext/pred_w,peakmax/J**(p/2),A/pred_A,W[0]/pred_w,S[0]
print("ex  m  p    J   L  [w]/pred  ext/pred  peak/pred  sparse/pred   w(D0)  sigma(D0)")
for ex in 'cd':
  for m,p in ((2,2.0),(2,1.5),(3,2.0),(2,1.2)) + (((2,3.0),(3,5.0)) if ex=='c' else ()):
    for J in (4,16,64,256):
        o=run(J,p,m,ex); print(f"({ex}) {m} {p:4} {J:4} {o[0]:3} "+"  ".join(f"{v:9.3g}" for v in o[1:]))
