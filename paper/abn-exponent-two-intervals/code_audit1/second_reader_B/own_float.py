# Curated by Paata Ivanisvili
# FLINT-free rigorous check: own interval class on doubles with outward rounding (nextafter after + - * / sqrt; atan, asinh, acosh widened by 1e-14 relative).
# Natural interval extension on the whole box, H'=underline H, printed D.  Also (HN2).
import math,sys,time
na=math.nextafter; INF=math.inf
class I:
    __slots__=('a','b')
    def __init__(s,a,b=None): s.a=float(a); s.b=float(a if b is None else b)
    def __add__(s,o): o=o if isinstance(o,I) else I(o); return I(na(s.a+o.a,-INF),na(s.b+o.b,INF))
    __radd__=__add__
    def __neg__(s): return I(-s.b,-s.a)
    def __sub__(s,o): o=o if isinstance(o,I) else I(o); return I(na(s.a-o.b,-INF),na(s.b-o.a,INF))
    def __rsub__(s,o): return I(o)-s
    def __mul__(s,o):
        o=o if isinstance(o,I) else I(o); p=(s.a*o.a,s.a*o.b,s.b*o.a,s.b*o.b); return I(na(min(p),-INF),na(max(p),INF))
    __rmul__=__mul__
    def __truediv__(s,o):
        o=o if isinstance(o,I) else I(o)
        if o.a<=0<=o.b: raise ZeroDivisionError
        p=(s.a/o.a,s.a/o.b,s.b/o.a,s.b/o.b); return I(na(min(p),-INF),na(max(p),INF))
    def __rtruediv__(s,o): return I(o)/s
def sq(x): return I(max(0.,na(math.sqrt(max(x.a,0.)),-INF)),na(math.sqrt(max(x.b,0.)),INF))        # argument known >=0
def mono(f,x,up=True):
    u,v=f(x.a),f(x.b); return I(u-1e-14*abs(u)-1e-300,v+1e-14*abs(v)+1e-300)
def atan(x): return mono(math.atan,x)
def mx(x,y): return I(max(x.a,y.a),max(x.b,y.b))
def mn(x,y): return I(min(x.a,y.a),min(x.b,y.b))
PI=I(na(math.pi,-INF),na(math.pi,INF))
def A1(r): return I(1.) if r<=0 else I(r)/atan(I(r))
def A(r): return I(min(1e9,A1(r.a).a),A1(r.b).b)            # r/atan r is increasing
def aa(D): return 2*sq(D*(1+D))/(1+2*D)
def dec(p,q): v=I(p)/I(q); return v                         # decimal constant as an enclosure
def beta(q):                                                # hull of beta over the interval q (split at 1/10 with slack)
    lo=(1-q).a if q.a<=.1000001 and q.b<=.1000001 else ((1-q/2).a if q.a>.1000001 else min(0.8999998,(1-q/2).a))
    hi=(1-q).b if q.b<.0999999 else (1-q/2).b
    return I(lo,hi)
FAC=I(1.)
def boxA(k,t,D):
    q=k*t; q=I(max(q.a,0.),q.b); a=aa(D); l=1+2*D; x=k*(1+t)/(1+k); rho=sq(x); h=PI/4*beta(q)*A(rho); N=FAC*(1+2*k)*sq(1+t)/(4*(1+k)); g=h-l*N
    if not g.a>0: return False
    m=(1+k)*mx(h-rho,I(0.))/(1-q)
    if t.a>0: m=mn(m,rho/t) if rho.b>0 else m
    if not((2*a*h-m).a>=0 and (4*a*g-m).a>=0): return False
    z=(1+t)/(1+k)
    if not (2*a*z-1).a>=0: return False
    if (4*a*z*g/h-1).a>=0: return True
    if k.a<=0 or rho.a<=0: return False
    r=t/rho; return (4*a*mx(z-l*N*r,r*g)-1).a>=0
S=[0.]+[1000.**(-1.+j/90.)*.4 for j in range(91)]+[.4+.6*j/60 for j in range(1,60)]+[1.]
def nhat(q,t,k):
    n1=(1+2*k)*sq(t)/(4*sq(1+k)); w=sq(2*t+1); L=mono(math.asinh,w)*2; c=sq(1-q+k)/L; best=0.; sm=(1/(2*t+1)).a; p=1+1/(2*t)
    for s0,s1 in zip(S[:-1],S[1:]):
        if s1<sm: continue
        s=I(s0,s1); u=sq((1-q*(1-s)+k/2*(1+s))*p*(1-s)); ac=mono(math.acosh,1/I(s1)).a if s1<1 else 0.
        best=max(best,(u-c*I(max(ac,0.))).b)
    return FAC*I(min(n1.b,best))
def boxB(q,t,D):
    k=q/t; k=I(max(k.a,0.),k.b); a=aa(D); l=1+2*D; rho=sq((q+k)/(1+k)); h=PI/4*beta(q)*sq((t+q)/(t+1))*A(rho); n=nhat(q,t,k); g=h-l*n
    if not g.a>=0: return False
    s=sq(q); m1=s/t
    if (2*a*h-m1).a>=0 and (4*a*g-m1).a>=0: return True
    if q.a<=0: return False
    H=h*s; m=mn(k,(1+k)*mx(H-q,I(0.))/(1-q)); Z=mx(H,(q+k)/(1+k))
    return (2*a*Z-k).a>=0 and (4*a*(Z-l*n*s)-k).a>=0 and (2*a*H-m).a>=0 and (4*a*(H-l*n*s)-m).a>=0
def boxH(q,s,D):                                            # (HN2), rho=sqrt q, beta=1-q/2
    r=sq(q); w=(1-s)/(1+s); w=I(max(w.a,0.),w.b); return (1+(1-q)/q*(2*s*s/(1+s*s))-(1-q/2)*((PI/2-atan(w/r))/atan(r))).a>0
def rec(box,x0,x1,t0,t1,D,c,geo,d=0):
    c[0]+=1
    if box(I(x0,x1),I(t0,t1),D): return True
    if d>34 or c[0]>300000: print('fail',box.__name__,x0,x1,t0,t1); return False
    if x1-x0>=.5*((t1-t0)/t1 if geo else t1-t0): m=(x0+x1)/2; return rec(box,x0,m,t0,t1,D,c,geo,d+1) and rec(box,m,x1,t0,t1,D,c,geo,d+1)
    m=(t0+t1)/2; return rec(box,x0,x1,t0,m,D,c,geo,d+1) and rec(box,x0,x1,m,t1,D,c,geo,d+1)
def run(tag):
    ok=True
    for box,x0,t0,t1,D,geo in ((boxA,0.,0.,.5,dec(36,100),0),(boxA,0.,.5,1.,dec(20,100),0),(boxB,0.,1.,3.,dec(12,100),1),(boxB,0.,3.,30.,dec(10,100),1),(boxB,0.,30.,1000.,dec(3,100),1),(boxH,.09375,0.,1.,None,0)):
        c=[0]; z=time.time(); r=rec(box,x0,.5,t0,t1,D,c,geo); ok&=r; print(tag,box.__name__,(t0,t1),r,'boxes',c[0],'sec',round(time.time()-z,1),flush=True)
    print(tag,'ALL TRUE' if ok else 'NOT ALL TRUE')
run('paper:')
FAC=I(1.1); run('control n\' x 1.1:')
