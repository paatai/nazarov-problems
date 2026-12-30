# Curated by Paata Ivanisvili
# Constants of a parameter box, written from PROOF_n14_n40.md (Sections 2, 5, 7), LEMMA_29_30.md and CLOSING_PLAN.md 2.2 only.  n odd (then a_0 is rational).
# Exact rationals; logarithm, exponential, cosine and roots by own integer interval arithmetic with outward rounding.  No library for balls.
from fractions import Fraction as Q
from math import comb, isqrt, acos
from functools import lru_cache
P=200; ONE=1<<P
class I:
    __slots__=('a','b')
    def __init__(s,a,b): assert a<=b; s.a=a; s.b=b
    def __add__(s,o): o=iv(o); return I(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return I(-s.b,-s.a)
    def __sub__(s,o): return s+(-iv(o))
    def __rsub__(s,o): return iv(o)-s
    def __mul__(s,o): o=iv(o); p=(s.a*o.a,s.a*o.b,s.b*o.a,s.b*o.b); return I(min(p)>>P,-((-max(p))>>P))
    __rmul__=__mul__
    def inv(s): assert s.a>0 or s.b<0; p=(ONE*ONE//s.b,-(-ONE*ONE//s.a)); return I(*p)
    def __truediv__(s,o): return s*iv(o).inv()
    def __rtruediv__(s,o): return iv(o)*s.inv()
    lo=property(lambda s:Q(s.a,ONE)); hi=property(lambda s:Q(s.b,ONE))
def iv(x):
    if isinstance(x,I): return x
    x=Q(x); return I((x.numerator<<P)//x.denominator,-((-(x.numerator<<P))//x.denominator))
def _ath2(z):                                                  # 2 atanh z, 0<=z<=1/3
    z=iv(z); z2=z*z; t=z; a=b=0; k=1
    while t.b>1: a+=t.a//k; b+=-(-t.b//k); t=t*z2; k+=2
    return I(2*a,2*(b+2*t.b+2))
LN2=_ath2(Q(1,3))
@lru_cache(200000)
def _lnq(x):
    k=0
    while x>=Q(4,3): x/=2; k+=1
    while x<Q(2,3): x*=2; k-=1
    v=_ath2((x-1)/(x+1)) if x>=1 else -_ath2((1-x)/(1+x)); return v+LN2*k
def ln(x):
    if isinstance(x,I): assert x.a>0; return I(_lnq(_dn(x.lo)).a,_lnq(_up(x.hi)).b)
    return _lnq(Q(x))
_dn=lambda q,B=2**80: Q((q*B).__floor__(),B) if q>Q(1,2**60) else q
_up=lambda q,B=2**80: Q((q*B).__ceil__(),B)
def exp(x):
    x=iv(x); k=((x.a+x.b)//2*ONE//((LN2.a+LN2.b)//2))>>P; y=x-LN2*k; y=I(y.a>>8,-((-y.b)>>8)); t=I(ONE,ONE); s=I(ONE,ONE)      # |y|<=.01
    for j in range(1,40): t=t*y*Q(1,j); s=s+t
    e=2; s=I(s.a-e,s.b+e)
    for _ in range(8): s=s*s
    return I(s.a<<k,s.b<<k) if k>=0 else I(s.a>>-k,-((-s.b)>>-k))
def pw(x,y): return exp(ln(x)*y)                                # x^y, x>0
def sqrt(x): x=iv(x); return I(isqrt(x.a<<P),isqrt(x.b<<P)+1)
def cos(x):                                                     # rational 0<=x<=4
    x=iv(x); x2=x*x; t=I(ONE,ONE); s=I(ONE,ONE)
    for j in range(1,45): t=t*x2*Q(-1,(2*j-1)*2*j); s=s+t
    return I(s.a-4,s.b+4)
def _atan1(k): return sum((Q((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(100)),Q(0))
_pi=16*_atan1(5)-4*_atan1(239); PI=iv(_pi)+I(-(ONE>>100),ONE>>100)           # Machin; the remainder is below 5^(-201)
def dn(x,B=10**7): x=iv(x); return Q((x.lo*B).__floor__(),B)
def up(x,B=10**7): x=iv(x); return Q((x.hi*B).__ceil__(),B)
# ---- Section 2.4
@lru_cache(None)
def a0(n):                                                      # kappa_n/(2 kappa_(n-1)), n odd: product formula
    assert n%2==1; r=Q(1,2)*Q(1)                                # n=1: kappa_1/(2 kappa_0)=2/2=1
    r=Q(1)
    for k in range(3,n+1,2): r*=Q(k-1,k)                        # kappa_n/kappa_(n-1)=B(1/2,(n+1)/2), ratio of successive odd n is (n-1)/n
    return r
@lru_cache(None)
def L0(n,C):
    """rational lower bound of L_0(C)"""
    m=n-1; y=a0(n)/C; assert y>Q(1,n)
    if y>=1: return dn(sqrt(Q(3,n+2)))
    mass=lambda k: (1-(1-k)**n)/(n*k)
    a,b=Q(1,2**60),Q(1)                                         # mass decreases in k; keep mass(a)>=y
    for _ in range(50):
        c=(a+b)/2; c=Q((c*2**60).__floor__(),2**60)
        if mass(c)>=y: a=c
        else: b=c
    k=a; I2=sum(Q(comb(m,j)*(-1)**j)*k**j/(j+3) for j in range(m+1)); return dn(sqrt(mass(k)/((n+2)*I2)))      # normalized second moment increases with the mass
@lru_cache(None)
def H0(n,C):
    m=n-1; y=a0(n)/C; assert Q(1,n)<y<1; b=(n*y-1)/m; J2=b**3/3+(1-b)*(b*b/n+2*b*(1-b)/(n*(n+1))+2*(1-b)**2/(n*(n+1)*(n+2))); return up(sqrt(y/((n+2)*J2)))
def box(n,L,H,u,v,iota=None,ce=Q(5568,1000)):
    m=n-1; il=1/(H*v); ih=min(Q(1),up(pw(L,Q(-m,n))),up(pw(H,Q(1,n))))
    if iota: il,ih=max(il,iota[0]),min(ih,iota[1])
    r,R=dn(iv(u*L0(n,L))),up(iv(v*H0(n,H))); lam=Q(n+1,n+3)
    return dict(n=n,L=L,H=H,u=u,v=v,il=il,ih=ih,r=r,R=R,lg=u*u/H,hg=v*v/L,Dlo=u**4/(H*v*v),Dhi=lam*(n+ce)/(n+2)*v*v/L,lam=lam)
# ---- 5.3.1: majorant F_k
CELLS=1500
@lru_cache(8)
def fam(n,H,kmax):
    """e_i=(i/CELLS)*e_max; W^2(e_i) and the even moments J_2,J_4,..,J_2kmax, exact -> rounded outward to 2^-160"""
    y=a0(n)/H; assert Q(1,n)<y<1; I0=lambda e:(1-e**n)/(n*(1-e)); a,b=Q(0),Q(1)-Q(1,2**40)
    for _ in range(40):
        c=Q(((a+b)/2*2**40).__floor__(),2**40)
        if I0(c)>=y: b=c
        else: a=c
    em=b; out=[]; B=2**160; J=2*kmax
    for i in range(CELLS+1):
        e=Q((em*i/CELLS*2**40).__floor__(),2**40) if i<CELLS else em; en=e**n; T=[(1-en)/(n*(1-e))]
        for l in range(1,J+1): T.append((l*T[-1]-en)/((n+l)*(1-e)))
        lo=[iv(z) for z in T]; pl=(y-T[0])/(1-T[0]) if i<CELLS else Q(0); pl=iv(pl); q=1-pl; mo=[]
        pa=[iv(1)]; pb=[iv(1)]
        for _ in range(J+1): pa.append(pa[-1]*pl); pb.append(pb[-1]*q)
        for j in range(2,J+1,2):
            z=pa[j+1]*Q(1,j+1)
            for l in range(j+1): z=z+pa[j-l]*pb[l+1]*lo[l]*comb(j,l)
            mo.append(z)
        out.append(mo)
    return y,out
@lru_cache(64)
def psi_cells(n,k,H,kmax):
    y,M=fam(n,H,kmax); pr=Q(1)
    for p in range(k): pr*=(Q(n,2)+1+p)/(Q(1,2)+p)
    W=[y/((n+2)*m[0]) for m in M]; run=[]; best=0
    for i in range(CELLS):
        z=iv(W[i].hi); q=iv(1)
        for _ in range(k): q=q*z
        t=(q*M[i+1][k-1]*(pr/y)).hi; best=max(best,t); run.append(best)
    return [w.hi for w in W],run
def Fk(n,k,H,v,x,kmax):
    """>= F_k(x): cells that may contain a member with W^2 >= 1/(vx)^2"""
    W,run=psi_cells(n,k,H,kmax); w=1/(v*x)**2; lo,hi=0,CELLS
    while hi-lo>1:
        c=(lo+hi)//2
        if W[c]<w: hi=c
        else: lo=c
    return Q((run[lo]*10**9).__ceil__(),10**9)
def Flin(n,k,H,v,x0,x1,kmax,q=24):
    """c0+c1 x >= F_k(x) on [x0,x1], c1>=0: c0+c1 t_j >= F_k(t_(j+1)) for all j<q, F_k nondecreasing"""
    t=[x0+(x1-x0)*j/q for j in range(q+1)]; F=[Fk(n,k,H,v,z,kmax) for z in t]; c1=Q(((F[q]-F[0])/(x1-x0)*10**6).__ceil__(),10**6); return max(F[j+1]-c1*t[j] for j in range(q)),c1
# ---- LEMMA_29_30: sB >= beta for s>=u, C<=H
LINES=((Q('2.248888'),Q('.01164')),(Q('1.4593433'),Q('.049138')),(Q('1.1307598'),Q('.074723')),(Q('.6137284'),Q('.12409')),(Q(0),Q(1,5)))
@lru_cache(None)
def beta(n,u,H):
    E=ln(u)+ln(H)*Q(1,n); old=dn(u*(1-Q(35,100)*E),10**9); best=old
    for al,be in LINES:                                         # (3): psi_i(d)<=E, d>=0 -> sB>=H^(-1/n)exp(d)
        ok=lambda d: (d+ln(1+(al*d+be)/3)*Q(1,2)).hi<=E.lo
        if not ok(Q(0)): continue
        a,b=0,2**34
        while b-a>1:
            c=(a+b)//2
            if ok(Q(c,2**34)): a=c
            else: b=c
        best=max(best,dn(exp(Q(a,2**34)-ln(H)*Q(1,n)),10**9))
    return best
def k2(b,a,ys,M=3000,G=10**12):                                 # sup of ((b/y)^2-1)/(y-ys)^2 on [a,b], ys>b; cell ends rounded outward to multiples of 1/G
    assert ys>b; best=Q(0); B=(b*G).__ceil__(); Y=(ys*G).__floor__(); A=(a*G).__floor__(); 
    if a>=b: return best
    p,q=0,1                                                     # running maximum p/q
    for i in range(M):
        y0,y1=A+(B-A)*i//M,-(-(B-A)*(i+1)//M)+A; u,v=(B*B-y0*y0)*G*G,y0*y0*(Y-y1)**2
        if u*q>p*v: p,q=u,v
    return Q((Q(p,q)*10**9).__ceil__(),10**9)
# ---- 5.7: caps.  n odd: cap measure is a polynomial in cos b
@lru_cache(None)
def _cap_poly(n): p=(n-3)//2; c=[Q((-1)**j*comb(p,j),2*j+1) for j in range(p+1)]; return c,2*sum(c)        # int (1-c^2)^p
@lru_cache(100000)
def capC(n,b):
    if b>=Q(314159265,10**8): return iv(1)
    c,tot=_cap_poly(n); x=cos(b); x2=x*x; s=iv(0); t=x
    for z in c: s=s+t*z; t=t*x2
    return (Q(tot)/2-s)*(1/tot)
def kcap(n,r1,il,ih,V1,b1,M=60):
    if r1*il<=1: return Q(0)
    d0=acos(float(1/(r1*il)))+1e-6; st=Q(int(d0/M*10**7)+1,10**7); s=iv(0); pr=None
    for i in range(M+1):
        z=il-1/(iv(r1)*cos(st*i)); psi=z*z if z.a>0 else I(0,max(0,(z*z).b) if z.b>0 else 0)
        if pr is not None:
            df=pr[0]-psi
            if df.a>0: s=s+I(df.a,df.a)*I(pr[1].a,pr[1].a)
        pr=(psi,capC(n,b1+st*i))
    S=capC(n,b1)
    if not (S.lo>=(ih*(1/r1)**(n-1)) or (V1 is not None and s.lo>=V1)): return Q(0)
    q=(s/S).lo; return Q((q*10**14).__floor__(),10**14)
# ---- 5.8: a-priori bounds
def _pospoly(c,a,b,dep=0):
    """polynomial (coefficients c) > 0 on [a,b]: Bernstein coefficients, bisection, exact"""
    N=len(c)-1; h=b-a; t=[Q(0)]*(N+1)
    for z in reversed(c):                                       # Taylor shift x=a+h s
        t=[(t[i]*a if i<=N else 0)+(t[i-1]*h if i else 0) for i in range(N+1)]; t[0]+=z
    if all(sum(t[i]*Q(comb(k,i),comb(N,i)) for i in range(k+1))>0 for k in range(N+1)): return True
    return dep<14 and _pospoly(c,a,(a+b)/2,dep+1) and _pospoly(c,(a+b)/2,b,dep+1)
@lru_cache(None)
def pairs(n):
    m=n-1; out=[]
    for z in (6,7,8,9,10):
        xi=Q(z,10); X=float(xi); K0=5*(1-X)**2+6*X*(1-X); la=0
        for i in range(1,4001):
            y=.3*(4/.3)**(i/4000)
            if abs(y-1)<4e-3: continue
            uu=(y**-m-1)/m; la=max(la,(y**-5*(1-X*y**3)**2-(1-X)**2-K0*uu)/((y-1)+uu))
        lam=Q(int(la*1000)+3,1000); K=lam+5*(1-xi)**2+6*xi*(1-xi); c=[Q(0)]*(m+3)             # m*(right side - left side) in powers of rho
        c[m+1]+=m*lam; c[m]+=m*((1-xi)**2-lam)-K; c[0]+=K; c[n-6]-=m; c[n-3]+=2*m*xi; c[n]-=m*xi*xi
        while c[-1]==0: c.pop()
        for _ in range(2):                                       # divide by (rho-1) twice
            q=[Q(0)]*(len(c)-1); rem=Q(0)
            for i in range(len(c)-1,-1,-1):
                rem=rem+c[i]
                if i: q[i-1]=rem
            assert rem==0; c=q
        rev=c[::-1]                                              # large rho: s=1/rho in (0,2/5]
        if c[-1]>=0 and _pospoly(c,Q(0),Q(1)) and _pospoly(c,Q(1),Q(5,2)) and all(True for _ in [0]) and _pospoly([z for z in rev],Q(1,10**9),Q(2,5)) and rev[0]>0: out.append((xi,lam))
    return tuple(out)
@lru_cache(None)
def _hp(n):
    p=(n-1)//2; b1=Q(2)
    for i in range(1,p): b1*=Q(2*i,2*i+1)                       # B(1/2,p)
    b2=PI
    for i in range(1,p): b2=b2*Q(2*i-1,2*i)                     # B(1/2,p-1/2)=pi*prod (2i-1)/(2i), i<p
    PP=Q(n+4,5); ex=(n-3-3*PP)/2; assert ex>0; N=1500; s=iv(0)
    for i in range(N):
        w=1-Q(i,N)**2; q=sqrt(w); el=((n-Q(9,2))*(q*q*q+2*q*q)+(n-4)*(2*q+1))/((1+q)*(1+q)); s=s+pw(w,ex)*pw(el,PP)*Q(i+1,N)**4
    HP=pw(s*Q(2,N)*(1/b1),1/PP); return iv(b1)/b2,HP,PP
def apriori(n,L,v,il,ih):
    m=n-1; gam,HP,PP=_hp(n); so=pw(il,Q(-1,m))*v; Ao=pw(il,Q(-n,m))*(1/L); Ao=so if Ao.b>so.b else Ao; To=Ao*so*so*so*so
    M4=To*Q(6*(n+1),n*(n+2)*(n+3)); av=min(((Ao-1)*lam+(1-xi)**2).hi for xi,lam in pairs(n)); av=max(av,Q(0)); de=To*Q(8*(n+4),n*(n+2)**2)*av
    G=gam*(-1+(n-Q(9,2))*(Q(1,n)+de)+pw(iv(M4.hi),1-1/PP)*HP); G=I(0,max(G.b,0)) if G.a<0 else G; i2=ih*ih
    return up((de*Q(n*(n+2),2*m*m)+G*Q(1,4*(n+2)))*i2,10**10),up(G*i2,10**10),up(de*Q(n*(n+2),2)*i2,10**10)
def QD(n,L,v): return Q(28223,1000)*n*Q(n*(n+2)*(n+4)*(n+6),24)*(Q(n+1,n*(n+2)*(n+3))*v*v/L)**2
