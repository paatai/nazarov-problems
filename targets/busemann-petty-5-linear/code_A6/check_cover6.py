# Curated by Paata Ivanisvili
# Copy of code_A5/check_cover5.py; new: a certificate with numbers m3, m5, k0 is used only for cells with m3 v0 + m5 E rho^(n+2) <= k0 (constructor_A6.md).
# Rigorous check that the verified certificates cover all admissible parameters (c,v0,w) of a solution. Interval arithmetic (mpmath.iv).
# usage: python3 check_cover6.py verify_n13.txt > cover_n13.txt   (the list of (c1,c2,r,R) is taken from the lines "VERIFIED" of the output of verify)
import sys,re
from mpmath import iv,mp
iv.dps=20
import numpy as np
def kapq(n):   # kappa_{n-1}/kappa_n
    f=lambda m: iv.pi**(iv.mpf(m)/2)
    from math import factorial
    def G(m): # Gamma(m/2+1)
        if m%2==0: return iv.mpf(factorial(m//2))
        g=iv.sqrt(iv.pi); k=1
        while k<=m: g=g*iv.mpf(k)/2; k+=2
        return g
    return (f(n-1)/G(n-1))/(f(n)/G(n))
def V_flat(I,n):     # second moment ratio of g=1 on [0,a], linear to 0 at 1;  I in [1/n,1], increasing in I
    a=(I-iv.mpf(1)/n)/(1-iv.mpf(1)/n); u=1-a
    m=a**3/3+u*(a*a/n+2*a*u/(n*(n+1))+2*u*u/(n*(n+1)*(n+2)))
    return m/I
def lin(q,n):        # g=1-(1-q)t: zeroth and second moments of g^(n-1); polynomials in q with positive coefficients
    # int_0^1 (1-t+q t)^(n-1) dt = (1/n) sum q^k ;  int t^2(...) = sum_k C(n-1,k) q^k B(k+3,n-k)
    from math import comb
    I0=sum((q**k for k in range(n)),iv.mpf(0))/n
    I2=iv.mpf(0)
    for k in range(n): # t^(k+2)(1-t)^(n-1-k): Beta(k+3,n-k)=(k+2)!(n-1-k)!/(n+2)!
        I2=I2+q**k*iv.mpf(comb(n-1,k))*beta(k+3,n-k)
    return I0,I2
def beta(a,b):
    from math import factorial as F
    return iv.mpf(F(a-1))*F(b-1)/F(a+b-1)
def V_lin_upper(I,n):  # upper bound for V_lin(I): choose q with I0(q)>=I
    if I.b>=1: return iv.mpf(1)/3
    lo,hi=0.0,1.0; J=float(I.b)
    for _ in range(60):
        m=(lo+hi)/2
        if sum(m**k for k in range(n))/n>=J: hi=m
        else: lo=m
    q=min(1.0,hi+1e-12); I0,I2=lin(iv.mpf(q),n)
    if not (I0.a>=I.b): return iv.mpf(1)/3
    return I2/I0
def Lam_upper(n,v2,R):   # E rho^(n+2) <= A+B+C v0
    a,b,d=n-1,n,n+2; best=None; Rf=float(R.b)*(1+1e-12); v=float(v2.b)
    for t in np.linspace(.35,.995,130):
        x=t*Rf; C=(Rf**d-x**d-d/a*x**(d-a)*(Rf**a-x**a))/(Rf**b-x**b-b/a*x**(b-a)*(Rf**a-x**a)); B=(d*x**(d-a)-b*C*x**(b-a))/a; A=x**d-B*x**a-C*x**b; q=A+B+C*v
        if best is None or q<best[0]: best=(q,x)
    x=iv.mpf(best[1]); Rr=iv.mpf(Rf)
    C=(Rr**d-x**d-iv.mpf(d)/a*x**(d-a)*(Rr**a-x**a))/(Rr**b-x**b-iv.mpf(b)/a*x**(b-a)*(Rr**a-x**a)); B=(d*x**(d-a)-b*C*x**(b-a))/a; A=x**d-B*x**a-C*x**b
    if not (C.a>0): return None
    return A+B+C*v2
def check(n,certs,dv=.003,dw=.003,verbose=True):
    """certs: list of (c1,c2,r,R,m3,m5,k0)"""
    qB=kapq(n); ends=sorted(set([c[0] for c in certs]+[c[1] for c in certs])); ncell=0; nout=0
    # largest possible ratio R/r : sup of sqrt(V_lin(I2)/V_flat(I1)) over a partition of [1/n,1]
    N=2000; rat=0
    for j in range(N):
        I1=iv.mpf(1)/n+(1-iv.mpf(1)/n)*j/N; I2=iv.mpf(1)/n+(1-iv.mpf(1)/n)*(j+1)/N
        q=V_lin_upper(I2,n)/V_flat(iv.mpf(I1.a),n); rat=max(rat,float(q.b)*(1+1e-12))
    ratio=float(iv.sqrt(iv.mpf(rat)).b)+1e-9
    if verbose: print("n=%d: R/r <= %.6f for every solution, so c <= %.6f"%(n,ratio,ratio))
    while ends[-1]<ratio: ends.append(min(ends[-1]+.04,ratio+1e-9))      # intervals without certificates: all cells must be empty
    cmax=ends[-1]
    ok=True
    for c1,c2 in zip(ends[:-1],ends[1:]):
        if c1>=ratio: break
        S=[c for c in certs if c[0]<=c1 and c[1]>=c2]; C1,C2=iv.mpf(c1),iv.mpf(c2); vmax=float((C2**n).b)*(1+1e-14); v=1.0; bad=0
        while v<vmax:
            V1=iv.mpf(v); V2=iv.mpf(min(v+dv,vmax)); 
            if (V1*V1*3/(n+2)).a>1: break                       # then r>1 for all larger v0
            Imax=V2/(2*qB*C1); Imin=V1/(2*qB*C2)
            if (Imax*n).b<1 or Imin.a>1: v+=dv; continue
            Vl=V_lin_upper(Imax,n); Vf=V_flat(iv.mpf(Imin.a) if Imin.a>(iv.mpf(1)/n).b else iv.mpf(1)/n,n); w=0.0
            while True:
                r2=(1+iv.mpf(w))*V1*V1/(n+2)/Vl; R2=(1+iv.mpf(w+dw))*V2*V2/(n+2)/Vf
                if r2.a>1: break
                ncell+=1
                if R2.b<(C1*C1).a: w+=dw; continue
                r=iv.sqrt(r2); R=iv.sqrt(R2)
                E1,E2=(1+iv.mpf(w))*V1**3,(1+iv.mpf(w+dw))*V2**3      # E rho^(n+2) lies in [E1.a,E2.b]
                if any(q[2]<=r.a and q[3]>=R.b and hp(q,V1,V2,E1,E2) for q in S): w+=dw; continue
                L=Lam_upper(n,V2,R); 
                if L is not None and ((1+iv.mpf(w))*V1**3).a>L.b: nout+=1; w+=dw; continue
                bad+=1; 
                if bad<4: print("   NOT COVERED c in [%.4f,%.4f] v0=%.4f w=%.4f r=%.4f R=%.4f"%(c1,c2,v,w,float(r.a),float(R.b)))
                w+=dw
            v+=dv
        if bad: ok=False; print("  c in [%.4f,%.4f]: %d cells not covered"%(c1,c2,bad))
    ok=ok and cmax>=ratio and ends[0]==1.0
    print("n=%d: %d parameter cells, %d excluded by the moment inequality: %s"%(n,ncell,nout,"ALL COVERED" if ok else "NOT COMPLETE")); return ok
def hp(q,V1,V2,E1,E2):   # m3 v0 + m5 E rho^(n+2) <= k0 on the whole cell
    if q[4]==0 and q[5]==0: return q[6]>=0
    a=iv.mpf(q[4]); b=iv.mpf(q[5]); s=(a*(V2 if q[4]>0 else V1)+b*(E2 if q[5]>0 else E1)); return s.b<=iv.mpf(q[6]).a
def parse(fn):
    L=[]
    for l in open(fn):
        m=re.match(r"\d+ n=(\d+) near=(\d) c=\[(\S+),(\S+)\] r=(\S+) R=(\S+) m3=(\S+) m5=(\S+) k0=(\S+) : VERIFIED",l)
        if m: L.append((int(m[1]),)+tuple(float(m[i]) for i in range(3,10)))
    return L
if __name__=="__main__":
    print("# Curated by Paata Ivanisvili")
    L=parse(sys.argv[1]); ns=sorted(set(l[0] for l in L)); print("certificates verified:",len(L)); print("RESULT:",all([check(n,[l[1:] for l in L if l[0]==n]) for n in ns]))
