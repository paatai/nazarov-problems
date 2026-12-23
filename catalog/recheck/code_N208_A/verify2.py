"""Second rigorous verification: Arb balls (python-flint), centred (mean value) forms.
f(x,y) >= f(mid) - |f_x|(cell) rx - |f_y|(cell) ry ; the derivatives are enclosed by plain ball evaluation."""
import sys, time
from fractions import Fraction as Fr
from flint import arb, ctx
ctx.prec=80
def A(q): 
    q=Fr(q); return arb(q.numerator)/arb(q.denominator)
def ball(a,b): # hull of rationals a<=b
    m=(Fr(a)+Fr(b))/2; r=(Fr(b)-Fr(a))/2
    R=A(r); return A(m)+arb(0,float(R.abs_upper()) * (1+1e-12) if r else 0)
half=A(Fr(1,2)); W=Fr(29,32)
r2=arb(2).sqrt(); a0=4*r2-5; a1=3-2*r2; ln2=arb(2).log()
PI=arb.pi()
def Phi(s): return (1+(s/r2).erf())/2
def phi(s): return (-(s*s)/2).exp()/(2*PI).sqrt()
def qtl(t):  # verified bracket for the quantile of a thin ball t
    from statistics import NormalDist
    s0=NormalDist().inv_cdf(float(t.mid()))
    s=arb(s0)
    for _ in range(3): s=(s-(Phi(s)-t)/phi(s)).mid()   # Newton, not trusted
    d=arb(2)**-70
    while True:
        if (Phi(s-d)<t) and (Phi(s+d)>t): break
        d=d*2
    return s+arb(0,1)*d
K=1/(2*phi(qtl(A(1/(2*W))))); G=K*K/(A(W)**2); X1=1-W/2
_c={}
def JdJ(x):
    x=Fr(x)
    if x not in _c:
        s=qtl(A((1-x)/W)); _c[x]=(K*phi(s),K/A(W)*s)
    return _c[x]
def J(x): return arb(0) if x==1 else JdJ(x)[0]
def dJ(x): return JdJ(x)[1]
def lo(z): return z.lower()
def hi(z): return z.upper()
def hull2(p,q): # ball containing both balls
    return p.union(q)
def Jc(a,b): # enclosure on [a,b]
    u=hull2(J(a),J(b)); 
    return u.union(J(X1)) if a<=X1<=b else u
def dJc(a,b): return hull2(dJ(a),dJ(b))
def L(x): return arb(0) if x==0 else A(x)*(-(A(x).log())/ln2).sqrt()
def dL(x): l=-A(x).log(); return (l-half)/(l*ln2).sqrt()
def dLc(a,b): return hull2(dL(a),dL(b))
def Q(z): return arb(2)/3*z*(1-z)*(4*r2-3+4*a1*z)
def dQ(z): return arb(2)/3*(4*r2-3)-4*a0*z-8*a1*z*z
def d2Q(z): return -4*a0-16*a1*z
gam=G/1
def test(name,ok2,box,maxd=16):
    t=time.time(); st=[(box,0)]; n=0; md=0; mn=None
    while st:
        (a,b,c,d),dep=st.pop()
        v=ok2(a,b,c,d)
        if v is not None:
            n+=1; md=max(md,dep); f=float(lo(v)); mn=f if mn is None or f<mn else mn; continue
        if dep>=maxd: print(name,'FAILED at',float(a),float(b),float(c),float(d)); return False
        if (b-a)>=(d-c): m=(a+b)/2; st+=[((a,m,c,d),dep+1),((m,b,c,d),dep+1)]
        else: m=(c+d)/2; st+=[((a,b,c,m),dep+1),((a,b,m,d),dep+1)]
    print(f'{name}: VERIFIED cells={n} depth={md} smallest certified value={mn:.4g} time={time.time()-t:.1f}s'); sys.stdout.flush(); return True
def centred(fm,fx,fy,a,b,c,d):
    return fm-abs(fx)*A((b-a)/2)-abs(fy)*A((d-c)/2)
F=Fr
print('gamma',gam,' K',K)
def c33(thr):
    def f(a,b,c,d):
        x=(a+b)/2; y=(c+d)/2; m=(x+y)/2; Y=ball(c,d); X=ball(a,b); C=(X+Y)/2
        # G2
        fm=A(y-x)+(r2-1)*J(y)+L(x)-2*Q(A(m)); fx=-1+dLc(a,b)-dQ(C); fy=1+(r2-1)*dJc(c,d)-dQ(C)
        v=centred(fm,fx,fy,a,b,c,d)
        if v>thr: return v
        j=Jc(c,d); r=((Y-X)**2+j*j).sqrt()
        fm=(A(y-x)**2+J(y)**2).sqrt()+L(x)-2*Q(A(m)); fx=-(Y-X)/r+dLc(a,b)-dQ(C); fy=((Y-X)+j*dJc(c,d))/r-dQ(C)
        v=centred(fm,fx,fy,a,b,c,d)
        return v if v>thr else None
    return f
ok=True
ok&=test('(3.3) >0.0018',c33(0.0018),(F(1,16),F(1,4),F(1,2),F(3,4)))
def c37(a,b,c,d):
    y=(c+d)/2; fm=A(y)-A(F(1,16))+(r2-1)*J(y)+L(F(1,16))-2*Q(A(F(1,32)+y/2)); fy=1+(r2-1)*dJc(c,d)-dQ(A(F(1,32))+ball(c,d)/2)
    v=centred(fm,arb(0),fy,a,b,c,d); return v if v>0.00147 else None
ok&=test('(3.7) >0.00147',c37,(F(0),F(0),F(1,2),F(3,4)))
def c38(a,b,c,d):
    if 2*d-F(1,4)==1: # J' unbounded at 1: drop the J-term (>=0) and bound J(c) from above
        v=2*A(c)-half+L(F(1,4))-2*hi(Jc(c,d)); return v if v>0.0285 else None
    y=(c+d)/2; fm=2*A(y)-half+(r2-1)*J(2*y-F(1,4))+L(F(1,4))-2*J(y); fy=2+2*(r2-1)*dJc(2*c-F(1,4),2*d-F(1,4))-2*dJc(c,d)
    v=centred(fm,arb(0),fy,a,b,c,d); return v if v>0.0285 else None
ok&=test('(3.8) >0.0285',c38,(F(0),F(0),F(1,2),F(5,8)),30)
def c311(a,b,c,d):
    x=(a+b)/2; y=(c+d)/2; m=A((x+y)/2); X=ball(a,b); Y=ball(c,d); C=(X+Y)/2
    D=2*Q(m)-Q(A(x)); fm=A(y-x)+J(y)*dJ(y)-D*dQ(m); Dc=2*Q(C)-Q(X)
    fx=-1-(dQ(C)-dQ(X))*dQ(C)-Dc*d2Q(C)/2; jp=dJc(c,d); fy=1+jp*jp-gam-dQ(C)**2-Dc*d2Q(C)/2
    v=centred(fm,fx,fy,a,b,c,d); return v if v>0.0067 else None
ok&=test('(3.11) >0.0067',c311,(F(1,4),F(1,2),F(1,2),F(33,64)))
def c312(a,b,c,d):
    x=(a+b)/2; y=(c+d)/2; m=A((x+y)/2); X=ball(a,b); Y=ball(c,d); C=(X+Y)/2
    D=2*Q(m)-Q(A(x)); fm=A(y-x)**2+J(y)**2-D*D; Dc=2*Q(C)-Q(X)
    fx=-2*(Y-X)-2*Dc*(dQ(C)-dQ(X)); fy=2*(Y-X)+2*Jc(c,d)*dJc(c,d)-2*Dc*dQ(C)
    v=centred(fm,fx,fy,a,b,c,d); return v if v>0.00105 else None
ok&=test('(3.12) >0.00105 (whole rectangle, no monotonicity used)',c312,(F(1,4),F(1,2),F(33,64),F(3,4)))
def c313(a,b,c,d):
    x=(a+b)/2; y=(c+d)/2; m=(x+y)/2; X=ball(a,b); ca=(a+c)/2; cb=(b+d)/2; Y=ball(c,d)
    M=2*J(m)-Q(A(x)); fm=A(y-x)+M*(dJ(m)-dQ(A(x)))
    jj=Jc(ca,cb); jp=dJc(ca,cb); Mc=2*jj-Q(X); jpp=-gam/jj
    fx=-1+(jp-dQ(X))**2+Mc*(jpp/2-d2Q(X)); fy=1+jp*(jp-dQ(X))+Mc*jpp/2
    v=centred(fm,fx,fy,a,b,c,d); return v if v>0.0099 else None
ok&=test('(3.13) >0.0099',c313,(F(1,4),F(1,2),F(1,2),F(5,8)))
def c314(a,b,c,d):
    x=(a+b)/2; y=(c+d)/2; m=(x+y)/2; X=ball(a,b); Y=ball(c,d); ca=(a+c)/2; cb=(b+d)/2
    if d==1: # J' is unbounded at 1: first order bound
        v=(A(c-b)**2).sqrt()+Q(A(a))-2*hi(Jc(ca,cb)); return v if v>0.00049 else None
    j=Jc(c,d); r=((Y-X)**2+j*j).sqrt(); jp=dJc(ca,cb)
    fm=(A(y-x)**2+J(y)**2).sqrt()+Q(A(x))-2*J(m); fx=-(Y-X)/r+dQ(X)-jp; fy=((Y-X)+j*dJc(c,d))/r-jp
    v=centred(fm,fx,fy,a,b,c,d); return v if v>0.00049 else None
ok&=test('(3.14) >0.00049',c314,(F(1,4),F(1,2),F(5,8),F(1)),26)
def c42(a,b,c,d):
    x=(a+b)/2; fm=(L(x)+J(1-x))/2-2*A(x*(1-x)); fx=(dLc(a,b)-dJc(1-b,1-a))/2-2+4*ball(a,b)
    v=centred(fm,fx,arb(0),a,b,c,d); return v if v>0.0129 else None
ok&=test('(4.2) >0.0129',c42,(F(1,64),F(1,4),F(0),F(0)),24)
def c43(a,b,c,d):
    x=(a+b)/2; fm=-dQ(A(x))/2+dJ(1-x)/2-4*A(x)+2; X=ball(a,b); fx=-d2Q(X)/2+gam/Jc(1-b,1-a)/2-4
    v=centred(fm,fx,arb(0),a,b,c,d); return v if v>0.0334 else None
ok&=test('(4.3) >0.0334',c43,(F(1,4),F(1,2),F(0),F(0)),24)
print('ALL OK' if ok else 'SOMETHING FAILED')
