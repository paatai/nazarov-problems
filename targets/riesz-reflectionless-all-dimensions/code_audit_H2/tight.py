# Curated by Paata Ivanisvili
# OWN rigorous program (Arb balls, python-flint) for the tight quantities at the limit values, for ALL s of an interval: K_1 (end x), K_inf, F_0 (end 0), matrices of Proposition B.
# Method: Taylor in s: f(s0+d) = f0+f1 d+f2 d^2, f0,f1 at the point s0, f2 (half second derivative) enclosed for s in the ball s0 +- eta. Own unsymmetrized formula for K0.
import sys,time
from flint import arb,ctx
ctx.prec=80
A=arb
class C3:                                                  # a+b d+c d^2, higher powers dropped
    __slots__=('a','b','c')
    def __init__(o,a,b=0,c=0): o.a=A(a);o.b=A(b);o.c=A(c)
    def __add__(o,p): return C3(o.a+p.a,o.b+p.b,o.c+p.c) if isinstance(p,C3) else C3(o.a+p,o.b,o.c)
    __radd__=__add__
    def __neg__(o): return C3(-o.a,-o.b,-o.c)
    def __sub__(o,p): return o+(-p)
    def __rsub__(o,p): return (-o)+p
    def __mul__(o,p): return C3(o.a*p.a,o.a*p.b+o.b*p.a,o.a*p.c+o.b*p.b+o.c*p.a) if isinstance(p,C3) else C3(o.a*p,o.b*p,o.c*p)
    __rmul__=__mul__
    def inv(o): z=1/o.a; return C3(z,-o.b*z*z,(o.b*o.b*z-o.c)*z*z)
def cexp(x): e=x.a.exp(); return C3(e,x.b*e,(x.c+x.b*x.b/2)*e)
def pw(L,e): return cexp(e*L)                              # exp(e(s) L), L = log of the base
def rd(fn):
    T=[l for l in open(fn) if l[0]!='#']; W=' '.join(T).split(); it=iter(W); n=lambda: A(next(it)); v=[n() for _ in range(11)]; H=[(n(),n(),n()) for _ in range(int(next(it)))]; R=[(int(next(it)),n(),n(),n()) for _ in range(int(next(it)))]; return v,H,R
class Mod:
    def __init__(o,fn,s,sm=None):                          # s: ball (point or interval)
        v,H,R=rd(fn); o.v=v; o.H=H; sm=v[0]; S=C3(s,1); o.S=S; o.p=(S+1)*A('0.5'); o.q=(3-S)*A('0.5'); o.Q=2-S; o.dl=1-S; o.n0=S-1; o.iq=o.q.inv(); o.a2=2-S*A('0.5'); T=[];K=60
        for c,dx,b,w in R:
            W=(c+dx)**2+b; LW=W.log(); e=C3(0) if c==1 else ((S-sm)*A('-0.25') if W<1 else (S-sm)*A('-0.5')); T.append((c,dx,b,pw(LW,e)*w,LW))
        o.nR=len(T); g=v[10]; o.wa=g
        if not g==0:
            for k in range(K): b=(v[8]*v[9]**k)**2; L=b.log(); T.append((0,A(0),b,pw(L/2,o.a2)*g,L))
        o.N=[]
        for c,dx,b,w,LW in T:
            z1=(c-1)+dx; TT=z1*z1+b; LT=TT.log(); k=C3(0)
            for C,a,t in H: u=(c-a)+dx; k=k+pw((u*u+b+t).log(),-o.Q)*C
            wd=w*pw(LW/2,o.dl); o.N.append((c,dx,b,z1,TT,pw(LT,-o.p),pw(LT,-o.q),w,wd,wd*k,LT))
    def K1(o):
        v=o.v; r=pw(v[6].log(),o.q-1)*o.iq*v[7]-o.iq*v[4]*A('0.5')
        s=C3(0)
        for n in o.N: s=s+n[7]*n[5]
        return r-s*o.n0*o.iq*A('0.5')             # (1-q)/q = n0/(2q)
    def kT(o,t):
        r=C3(0)
        for C,a,ti in o.H: r=r+pw(((1-a)**2+t+ti).log(),-o.Q)*C
        return r
    def Kinf(o):
        v=o.v; s=C3(0)
        for n in o.N: s=s+n[9]
        t=A('0.5')*v[6]+A(0,1)*v[6]/2; return s+o.kT(t)*pw((1+t).log()/2,o.dl)*v[7]*v[6]-o.iq*v[4]*A('0.5')-v[5]
def low(f0,f2,eta): e=A(0,eta); return f0.a+f0.b*e+f2.c*e*e/1   # ball containing f(s) for |s-s0|<=eta
def parts(sm,hw,ns):
    for i in range(ns): yield A(sm)-A(hw)+A(2*i+1)*A(hw)/ns, (A(hw)/ns*A('1.000001')).upper()
if __name__=="__main__":
    pre=sys.argv[1]; ns=int(sys.argv[2]); sm,hw=(('1.3812','0.01') if pre=='B2' else ('1.3962','0.005'))
    for nd in '0abi':
        fn=pre+'_'+nd+'.txt'; w1=[];w2=[];w3=[];t0=time.time()
        for s0,eta in parts(sm,hw,ns):
            eta=float(eta)*(1+1e-12); P=Mod(fn,s0); B=Mod(fn,s0+A(0,eta)); w1.append(float(low(P.K1(),B.K1(),eta).lower())); w2.append(float(low(P.Kinf(),B.Kinf(),eta).lower()))
            if nd!='0': # F_0(v) on one period, v=exp(L), L in [log r,0], 48 pieces; mean value form in L, s as an interval of the ball
                o=B; v=o.v; k0=C3(0); SC=A(0)
                for C,a,t in o.H: k0=k0+pw((a*a+t).log(),-o.Q)*C; SC+=C
                lr=v[9].log(); m=1e9; M_=64
                for j in range(M_):
                    L=lr*(A(j)+A('0.5'))/M_+A(0,1)*lr/(2*M_); V=(2*L).exp(); s=A(0); sh=S_=None; e=(o.S.a/2+o.dl.a); tot=A(0)
                    for k in range(-60,41): tot+=(k*lr*(o.a2.a+o.dl.a)).exp()*((V+(2*k*lr).exp()).log()*(-o.Q.a)).exp()
                    f=2*k0.a*v[10]*tot*(L*e).exp()-v[3]*SC; m=min(m,float(f.lower()))
                w3.append(m)
        print('%s_%s: all s: K_1 >= %.6f, K_inf >= %.6f'%(pre,nd,min(w1),min(w2))+(', F_0 >= %.6f'%min(w3) if w3 else '')+'  (%.0f s)'%(time.time()-t0),flush=True)
