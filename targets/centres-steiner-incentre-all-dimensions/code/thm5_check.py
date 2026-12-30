# Curated by Paata Ivanisvili
"""Theorem 3 for d>=8, ball arithmetic (python-flint).
Part 1: condition (5.4) for 8<=d<=105;  Part 2: condition (5.8) for 100<=d<=1001.  Both for the circumradius (R) and the diameter (D)."""
import sys, math
from flint import arb, ctx
ctx.prec=400
PI=arb.pi(); H=PI/2; ONE=arb(1)
def A(x): return arb(float(x)) if not isinstance(x,arb) else x
class Dim:
    """integrals of sin^{m-2}: J(x)=int_0^x, normalized by c"""
    def __init__(s,m):
        s.m=m; s.c=1/s.J(PI); s.J2pi=None
    def J(s,x,m=None):
        n=(m or s.m)-2; S=x.sin(); C=x.cos(); j=n%2; v=x if j==0 else 1-C; S2=S*S; p=S if j==0 else S2  # p=sin^{k-1} for k=j+2
        k=j+2
        while k<=n: v=(-p*C+(k-1)*v)/k; p*=S2; k+=2
        return v
    # circumradius
    def E(s,a): 
        m=s.m; b=(PI+a)/2; Jb=s.J(PI-b)   # int_b^pi
        return 1+s.c*(a.sin()**(m-1)/(m-1)+a.cos()*(1/s.c-Jb-s.J(a))-Jb)
    def G(s,a): return s.c*(1/s.c-s.J(PI-(PI+a)/2)-s.J(a))
    def F(s,a): return s.c*(a/2).cos()**s.m/a.sin()
    def zeta(s,a):
        m=s.m; b=(PI-a)/2; return m*s.c*((a/2).cos()**(m-1)/(m-1)-(s.J(b)-s.J(b,m+2)))
    # diameter
    def Ed(s,a): return s.c*(a.sin()**(s.m-1)/(s.m-1)+a.cos()*(s.J(H+a)-s.J(a)))
    def Gd(s,a): return s.c*(s.J(H+a)-s.J(a))
    def Fd(s,a): return s.c*a.cos()**(s.m-1)/a.sin()
    def Z(s,a): return s.m*s.c*a.cos()**(s.m-1)/(s.m-1)
def root(f,lo,hi):
    for _ in range(60):
        c=(lo+hi)/2
        if float(f(arb(c)))>0: lo=c
        else: hi=c
    return (lo+hi)/2
def maximum(D,kind):
    """returns alpha_a, alpha_b, lower and upper bound of the maximum; the function increases on [0,alpha_a] and decreases on [alpha_b,pi/2] (checked)"""
    m=D.m; F,G,E=(D.F,D.G,D.E) if kind=='R' else (D.Fd,D.Gd,D.Ed)
    x=root(lambda a:F(a)-G(a),1e-3,.9 if kind=='R' else .7); h=1e-12; a,b=arb(x-h),arb(x+h)
    assert F(a)>G(a) and F(b)<G(b)
    if kind=='R':
        assert 2*(a/2).sin()<arb(2)**(-ONE/(m-2)); c=ONE
        assert G(c)>F(b) and G(c)>F(c) and G(H)>F(c)
        assert D.c*(a/2).cos()**m<1
    else:
        assert b<PI/6 and D.c*arb(2)**(-arb(m-1)/2)*arb(2).sqrt()<0.5 and D.c*a.cos()**(m-1)<1
    lo=E(a); return a,b,lo,lo+(b-a)
def phi(x): return (-x*x/2).exp()/(2*PI).sqrt()
def Q(x): return (x/arb(2).sqrt()).erfc()/2
def qinv(p):
    lo,hi=0.,40.
    for _ in range(60):
        c=(lo+hi)/2
        if float(Q(arb(c)))>p: lo=c
        else: hi=c
    return arb((lo+hi)/2)
def moments(N):
    a=qinv(1/N); kap=a+N*(phi(a)-a*Q(a)); a=qinv(1/(2*N)); f,q=phi(a),Q(a)
    K2=a+2*N*(f-a*q); M2=a**2+2*N*((1-a**2)*q+a*f); M3=a**3+2*N*((a**2+2)*f-a**3*q); M4=a**4+2*N*((a**3+3*a)*f+3*q-a**4*q)
    return kap,K2,M2,M3,M4
def part1(d,D1,D2,kind):
    m=d-1; a,b,lo,up=maximum(D1,kind); _,_,lo2,up2=maximum(D2,kind); Del=up2-lo; dl=Del/lo; kap,K2,M2,_,_=moments(d+1); best=None
    for h in (.01,.02,.03,.04,.05,.06,.07,.08,.09,.1,.11,.12,.13,.14,.15,.16,.18,.2):
        ap=b+arb(h)
        if ap>1.5: continue
        if kind=='R':
            z=D1.zeta(ap)
            if not (lo-D1.E(ap)>=z*Del): continue
            g=1+z
        else:
            z=D1.Z(ap)
            if not ((1-Del)*(lo-D1.Ed(ap))>=Del*z): continue
            g=lo+z
        th=(2*g*dl).sqrt(); sl=g-(kap/(2*PI).sqrt()+th+dl*(1.5+M2+g*(dl+th)))
        if best is None or sl.lower()>best[0].lower(): best=(sl,g)
    return best,lo,Del
def part2(d,D1,D2,kind,c0=.02):
    m=d-1; N=d+1; a,b,lo,up=maximum(D1,kind); _,_,lo2,up2=maximum(D2,kind); Del=up2-lo; dl=Del/lo; c0=arb(c0); assert dl<c0
    kap,K2,M2,M3,M4=moments(N); p2=1-c0*c0; p=p2.sqrt(); s2=(2*PI).sqrt()
    U=arb(m+1)/(m-1)/s2*((kap+1.6/lo)/p2+2.3/lo); V=(kap/s2+c0/2+dl*(1.5+M2))/p; eO=(d+2)*arb(N).sqrt()*(-0.107*arb(m)).exp(); best=None
    x=float(a)
    for f in (.7,.75,.8,.85,.9):
        for fp in (1.15,1.25,1.4,1.6):
            am,ap=arb(x*f),arb(x*fp); Efun=D1.E if kind=='R' else D1.Ed; g1=lo-Efun(am); g2=lo-Efun(ap); gap=min(g1,g2,key=lambda t:float(t.lower()))
            C=(am/2).cos()**(m-1) if kind=='R' else am.cos()**(m-1)
            W=ap.tan()*(1/(2*arb(m).sqrt()*s2)+(arb(3)/m).sqrt()/p2*(K2/2+.8*c0+2*c0*(.8*c0**2+c0*K2+.4*M2)+4*c0**2*(1.6*c0**3+M3))+eO)+1/ap.cos()**2*(.8/(m*s2)+arb(3)/m/p**3*(1.5*c0+.8*K2+3*c0*(3*c0**2+M2)+3*c0**2*(6*c0**3+1.6*M3)+8*c0**3*(3*c0**4+M4))+eO)
            left=1-dl/c0-(U+V+.51*(dl+c0))*Del/gap
            if kind=='D': left=left*lo
            sl=left-(U*C+W+.51*(dl+c0))
            if g1>0 and g2>0 and (best is None or sl.lower()>best.lower()): best=sl
    return best,lo,Del
if __name__=="__main__":
    which=sys.argv[1]; lo_,hi_=int(sys.argv[2]),int(sys.argv[3]); worst={'R':(9,0),'D':(9,0)}; prev=Dim(lo_-1)
    for d in range(lo_,hi_+1):
        cur=Dim(d); out=[]
        for kind in 'RD':
            if which=='1': (sl,g),E,Del=part1(d,prev,cur,kind); ex=' g=%.3f'%float(g)
            else: sl,E,Del=part2(d,prev,cur,kind); ex=''
            assert sl is not None and sl>0,(d,kind,sl)
            v=float(sl.lower()); worst[kind]=min(worst[kind],(v,d)); out.append('%s: max(d-1)=%.6f diff=%.3e%s slack>=%.4f'%(kind,float(E.lower()),float(Del),ex,v))
        if d in (8,9,10,12,15,20,30,50,80,120,150,160,200,300,500,1001) or d==hi_: print('d=%d  %s'%(d,'   '.join(out)),flush=True)
        prev=cur
    print('part %s, %d<=d<=%d: condition verified for all d; smallest slack R %.4f (d=%d), D %.4f (d=%d)'%(which,lo_,hi_,*worst['R'],*worst['D']))
