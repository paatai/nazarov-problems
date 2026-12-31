# Curated by Paata Ivanisvili
# Proposition 7(b), own proof by computer: Phi(X+i eta) > 0 for X=(n-5)/2, 0<eta<=sqrt(R0^2-X^2), with positive limit at 0.
#  G=Gamma(w+7/2)/Gamma(w+3) (Re(w+3)=(n+1)/2>0), g=G N/D, N=w(w+1)(w+2), D=(w+1/2)(w+3/2)(w+5/2), N conj(D)=U+i eta W, a=Re G, c=Im G.
#  F(eta) := eta Phi |D|^2 = eta A|D|^2 + eta(a^2+c^2)|N|^2 C + pi^{-1/2}[ eta(B1 W+B2 U)a + (B1 U-B2 e W)c ],  e=eta^2, is odd and analytic.
#  Taylor expansion at the centre of each interval (exact centre), Lagrange remainder: coefficient m evaluated on the whole interval.
import sys
from flint import arb,acb,arb_series,acb_series,ctx,fmpq
from phi import *
ctx.prec=240; M=14; ctx.cap=M+2
q=lambda x:arb(fmpq(x.numerator,x.denominator))
def prodpoly(roots):                              # (w+r1)(w+r2)... as dict in (wbar,w)
    p={(0,0):Fr(1)}
    for r in roots: p={k:v for k,v in add_({(i,j+1):x for (i,j),x in p.items()},{k:r*x for k,x in p.items()}).items()}
    return p
def add_(f,g):
    h=defaultdict(Fr)
    for d in (f,g):
        for m,x in d.items(): h[m]+=x
    return {m:x for m,x in h.items() if x}
def mulb(f,g):
    h=defaultdict(Fr)
    for (i,j),x in f.items():
        for (k,l),y in g.items(): h[i+k,j+l]+=x*y
    return {m:x for m,x in h.items() if x}
conj=lambda f:{(j,i):x for (i,j),x in f.items()}
Nw=prodpoly([0,1,2]); Dw=prodpoly([Fr(1,2),Fr(3,2),Fr(5,2)])
NN,_=split(mulb(Nw,conj(Nw))); DD,_=split(mulb(Dw,conj(Dw))); U,W=split(mulb(Nw,conj(Dw)))
def atX(F,X):                                    # polynomial in e with rational coefficients for fixed X
    h=defaultdict(Fr)
    for (i,j),x in F.items(): h[j]+=x*X**i
    return [h[j] for j in range(max(h)+1)] if h else [Fr(0)]
def pm(a,b):
    r=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def pa(a,b,t=1): n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+t*(b[i] if i<len(b) else 0) for i in range(n)]
def coeffs(F,n):
    X=Fr(n-5,2); A,Cc,B1,B2=[atX(F[k],X) for k in ('A','C','B1','B2')]; nn,dd,u,w=[atX(z,X) for z in (NN,DD,U,W)]
    p0=[Fr(0)]; e1=[Fr(0),Fr(1)]
    return pm(A,dd),pm(nn,Cc),pa(pm(B1,w),pm(B2,u)),pa(pm(B1,u),pm(e1,pm(B2,w)),-1)      # p1, p2, p3, p4
def series_poly(p,et):                           # p(e), e=eta^2, eta a power series
    e=et*et; s=arb_series([q(p[-1])])
    for x in reversed(p[:-1]): s=s*e+q(x)
    return s
rpi=1/arb.pi().sqrt()
def Fser(ps,n,c):                                # Taylor coefficients of F at c (exact number or interval)
    et=arb_series([c,arb(1)]); x3=arb(n+1)/2
    z=acb_series([acb(x3,c),acb(0,1)]); G=(z+acb(arb(1)/2)).gamma()*z.rgamma()
    co=[G[i] for i in range(M+2)]; a=arb_series([t.real for t in co]); cc=arb_series([t.imag for t in co])
    p1,p2,p3,p4=[series_poly(p,et) for p in ps]
    f=et*p1+et*(a*a+cc*cc)*p2+rpi*(et*p3*a+p4*cc)
    return [f[i] for i in range(M+1)]
def absup(x): return abs(x).upper()
def check(ps,n,etamax,zero1):
    lo,cnt,mind=fmpq(0),0,None; step=fmpq(1,4)
    # first interval [0,h]: F odd => even coefficients are 0; zero1: coefficient 1 vanishes exactly
    h=fmpq(1,4)
    while True:
        f0=Fser(ps,n,arb(0)); fb=Fser(ps,n,arb(0).union(arb(h)) if hasattr(arb(0),'union') else arb(h)/2+arb(0,h))
        k0=3 if zero1 else 1; v=f0[k0]
        for k in range(k0+2,M,2): v-=absup(f0[k])*arb(h)**(k-k0)
        v-=absup(fb[M])*arb(h)**(M-k0); cnt+=1
        if v>0: break
        h=h/2; assert h>fmpq(1,10**6),(n,'first interval fails',f0[k0])
    lo=h; firstlimit=f0[k0]
    while arb(lo)<etamax:
        r=step/2; c=lo+r; fc=Fser(ps,n,arb(c)); fb=Fser(ps,n,arb(c)+arb(0,r)); v=fc[0]
        for k in range(1,M): v-=absup(fc[k])*arb(r)**k
        v-=absup(fb[M])*arb(r)**M; cnt+=1
        if v>0: lo=lo+step; step=step*fmpq(3,2) if step<4 else step
        else:
            step=step/2; assert step>fmpq(1,10**7),(n,'fails near eta=',lo)
    return cnt,h,firstlimit
def exact_zero(F,n):                             # n=0,2,4: Psi(0)=pi^{-1}[al^2 N^2 C + B1 W al], G(X+3)=al/sqrt(pi)
    al={0:Fr(1),2:Fr(2),4:Fr(8,3)}[n]; p1,p2,p3,p4=coeffs(F,n); return p1[0], al*al*p2[0]+al*p3[0], p4[0]
if __name__=='__main__':
    R0=int(sys.argv[1]) if len(sys.argv)>1 else 20
    beta=load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','code_P15','form15.json')); F=assemble(V(L_of(beta,16)))
    print('Curated by Paata Ivanisvili'); print('R0 =',R0,' n = 0,...,%d'%(2*R0+5)); tot=0
    for n in (0,2,4): print('n=%d: exact values at eta=0 that must be 0:'%n,exact_zero(F,n))
    for n in range(2*R0+6):
        X=Fr(n-5,2); em=(arb(R0)**2-q(X)**2); em=em.sqrt() if em>0 else arb(0)
        c,h,l=check(coeffs(F,n),n,em,n in (0,2,4)); tot+=c
        print('n=%2d intervals %4d first [0,%s] leading coefficient at 0: %s'%(n,c,h,l.str(6,radius=False)),flush=True)
    print('ALL POSITIVE; total number of intervals:',tot)
