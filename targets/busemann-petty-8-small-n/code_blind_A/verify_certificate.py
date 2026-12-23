# Curated by Paata Ivanisvili
"""RIGOROUS check (ball arithmetic, python-flint, 128 bits) of certificate.json: Lemma C of the report.
All numbers of the certificate are read as exact decimal rationals. For every cell R in [R1,R2] (R=r^2, r1=sqrt R1) and all x in I=[r1,sqrt(5R2)]:
 (M) x^4 <= M4+al*y+b1*G1+b2*G2                      (Q) Q(x) <= Qb+al*y+b1*G1+b2*G2
 (V) y^2/25+16/225*(y-c*X-c0)^2 <= v+al*y+b1*G1+b2*G2
 (z) B*min(1,M4/sqrt(2R1)) <= zm ;  (J),(J') log E5(p)-5/4 log E4(p) <= A+C*v2(p) for all p in [0,1/zm]   (two pairs (A,C))
 (k) log(1+Dm) >= 3/4 log M4 + A' + C' v,  0<ka<=log(1+Dm)/Dm
 (F) ka*(24W^2-24*Qb*Q-16*(W-c*X-c0)^2)-3/4*(x^4/M0-1+log M0)-A-C*(y^2/25+16/225*(y-d*X-d0)^2)-mu*y+b1*G1+b2*G2 > 0
First cell (R1=1/2, contains the ball): A=0, C>=j(zm-1), j(t)=5/2+5t+15/4t^2+t^3, M0=1, mu=-1, c0=d0=b1=b2=0 and
 (F1) ka*(24S^2-24*Qb*q-16*(S-c*P)^2)-(3/4x^2+x/2+1/4)-C*(Y^2/25+16/225*(Y-d*P)^2) >= eps   with S=W/(x-1), q=Q/(x-1)^2, P=X/(x-1), Y=y/(x-1).
Interval evaluation: polynomials are bounded by second order (mean value) forms; W, S, q are increasing in x, so they are enclosed by their values at the end points."""
import json, sys
from flint import arb, fmpq, ctx
ctx.prec=128
def rat(s): 
    from fractions import Fraction
    f=Fraction(repr(s) if not isinstance(s,str) else s); return arb(fmpq(f.numerator,f.denominator))
def hull(a,b): return a.union(b)
def lo(a): return a.lower()
def pos(a): return bool(a>0)
def om(x,r): return r.sqrt()*((x*(r+x)).sqrt()-r*(x/r).sqrt().asinh())
B=3*arb.pi()/8*(arb(8)/5).sqrt()
class Cell:
    def __init__(s,d):
        s.d=d; g=lambda k:[rat(t) for t in d[k]] if isinstance(d[k],list) else rat(d[k])
        s.R1,s.R2=rat(d['R1']),rat(d['R2']); s.r1=s.R1.sqrt(); s.hi=(5*s.R2).sqrt(); s.g=g; s.om1=om(arb(1),s.r1); s.a=(s.r1/(1+s.r1)).sqrt()
    def W(s,x): return om(x,s.r1)-s.om1
    # value and derivative enclosures of the polynomial p(x) with coefficients (list of arb, index=power) on [u,v]
def pe(co,x):
    r=arb(0)
    for c in reversed(co): r=r*x+c
    return r
def dp(co): return [k*co[k] for k in range(1,len(co))]
def pbound(co,u,v):
    m=(u+v)/2; h=hull(u,v); return pe(co,m)+pe(dp(co),h)*(h-m)      # mean value form
def add(*ps):
    n=max(len(p) for p in ps); return [sum((p[i] for p in ps if i<len(p)),arb(0)) for i in range(n)]
def mul(p,q):
    r=[arb(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]=r[i+j]+a*b
    return r
def sc(c,p): return [c*a for a in p]
Z,O=arb(0),arb(1)
y=[-O,Z,Z,O]; X=[-O,Z,Z,Z,Z,Z,O]; x4=[Z,Z,Z,Z,O]
def bisect(f,u,v,depth=0,stat=None):
    """f(u,v) returns True if the inequality is proved on [u,v]"""
    st=[(u,v,0)]; n=0
    while st:
        u,v,k=st.pop(); n+=1
        if f(u,v): continue
        if k>40: return False,n,(u,v)
        m=((u+v)/2).mid(); st.append((u,m,k+1)); st.append((m,v,k+1))
    return True,n,None
def j(t): return arb(5)/2+5*t+arb(15)/4*t*t+t**3
def check(d):
    c=Cell(d); g=c.g; G1=add([Z]*6+[O],sc(-2*c.R2,x4)); G2=add(sc(2*c.R1,x4),[Z]*6+[-O]); lin=lambda m,al,b1,b2: add([m],sc(al,y),sc(b1,G1),sc(b2,G2))
    lo_,hi_=lo(c.r1),c.hi.upper(); N=0; res={}
    def run(name,f,u=None,v=None):
        nonlocal N
        ok,n,w=bisect(f,lo_ if u is None else u,hi_ if v is None else v); N+=n; res[name]=ok
        if not ok: print('   FAIL',name,d['R1'],d['R2'],w)
    M4,al,b1,b2=g('M'); assert all(not(t<0) for t in (b1,b2)); pm=add(lin(M4,al,b1,b2),sc(-O,x4)); run('M',lambda u,v:pos(pbound(pm,u,v)))
    Qb,al,b1,b2=g('Q'); assert not(b1<0) and not(b2<0) and not(Qb<0); pq=add(lin(Qb,al,b1,b2),sc(-c.a/3,y)); run('Q',lambda u,v:pos(pbound(pq,u,v)+c.W(u)))      # Q=a/3 y-W, W increasing
    v0,cc,c0,al,b1,b2=g('V'); assert not(b1<0) and not(b2<0); e=add(y,sc(-cc,X),[-c0]); pv=add(lin(v0,al,b1,b2),sc(-O/25,mul(y,y)),sc(-arb(16)/225,mul(e,e))); run('V',lambda u,v:pos(pbound(pv,u,v)))
    zm=g('zm'); th=M4/(2*c.R1).sqrt(); res['z']=bool(B*th<=zm) or bool(B<=zm)
    def Jcert(A,C):
        def f(u,v):
            p=hull(u,v); q=1-p; w=1-p*zm; w=hull(lo(w) if lo(w)>0 else arb(0),w.upper())
            F=(p*zm**5+w**5/q**4).log()-arb(5)/4*(p*zm**4+w**4/q**3).log()-A-C*p*(zm-1)**2/q
            if F<0: return True
            m=(u+v)/2; w0=1-m*zm; q0=1-m                                    # mean value form in p
            if not(w0>0): return False
            E5=p*zm**5+w**5/q**4; E4=p*zm**4+w**4/q**3
            d5=zm**5-5*zm*w**4/q**4+4*w**5/q**5; d4=zm**4-4*zm*w**3/q**3+3*w**4/q**4
            D=d5/E5-arb(5)/4*d4/E4-C*(zm-1)**2/q**2
            F0=(m*zm**5+w0**5/q0**4).log()-arb(5)/4*(m*zm**4+w0**4/q0**3).log()-A-C*m*(zm-1)**2/q0
            return bool(F0+D*(p-m)<0)
        return f
    A,C=g('J'); A1,C1=g('Jcap'); top=(1/zm).upper()
    if d['first']: res['J']=bool(C>=j(zm-1)) and d['J'][0]==0; res["J'"]=bool(C1>=j(zm-1)) and d['Jcap'][0]==0
    else:
        assert C>=0 and C1>=0
        run('J',Jcert(A,C),arb(0),top); run("J'",Jcert(A1,C1),arb(0),top)
    Dm,ka=g('Dm'),g('ka'); res['k']=bool((1+Dm).log()>=arb(3)/4*M4.log()+A1+C1*v0) and bool(ka>0) and bool(ka*Dm<=(1+Dm).log())
    k1,k0=g('c'); e1,e0=g('d'); M0=g('M0'); mu=g('mu'); b1,b2=g('b'); assert not(b1<0) and not(b2<0); a=c.a
    if d['first']:
        assert d['R1']==.5 and d['c'][1]==0 and d['d'][1]==0 and d['M0']==1 and d['mu']==-1 and d['b']==[0,0]
        P=[O]*6; Y=[O,O,O]; eY=add(Y,sc(-e1,P)); pol=add([-O/4,-O/2,-3*O/4],sc(-C/25,mul(Y,Y)),sc(-C*arb(16)/225,mul(eY,eY)))
        dw=lambda t:(c.r1*t/(c.r1+t)).sqrt()                     # W'
        def W2(t): return (c.r1/(c.r1+t))**2/(2*dw(t))           # W''=(1/2)(r t/(r+t))^(-1/2) r^2/(r+t)^2
        def Sv(t):   # S at the point t; near 1 use the mean value theorem (W' is increasing)
            if abs(t-1)>arb(1)/1000: return c.W(t)/(t-1)
            return hull(dw(t),dw(arb(1)))
        def qv(t):   # q=int_0^1 (1-s)Q''(1+s(t-1))ds, Q''=2a t-W'' increasing
            if abs(t-1)>arb(1)/100: return (a/3*(t**3-1)-c.W(t))/(t-1)**2
            return hull(2*a*t-W2(t),2*a-W2(arb(1)))/2
        Smin=arb(d['eps']) if 'eps' in d else arb(1)/2
        def f(u,v):
            if u<1<v: return False
            S=hull(Sv(u),Sv(v)); qm=qv(v).upper(); h=pbound(P,u,v)
            # 24S^2-16(S-kP)^2 = 8S^2+32kSP-16k^2P^2
            val=ka*(8*S*S+32*k1*S*h-16*k1*k1*h*h-24*Qb*qm)+pbound(pol,u,v)
            return bool(val>=Smin)
        o=arb(1); ok1,n1,w1=bisect(f,lo_,o); ok2,n2,w2=bisect(f,o,hi_); N+=n1+n2; res['F']=ok1 and ok2
        if not res['F']: print('   FAIL F1',w1,w2)
    else:
        lm=arb(3)/4*(M0.log()-1); ey=add(y,sc(-e1,X),[-e0])
        pol=add(sc(-24*ka*Qb*a/3,y),sc(-arb(3)/4/M0,x4),[-lm-A],sc(-C/25,mul(y,y)),sc(-C*arb(16)/225,mul(ey,ey)),sc(-mu,y),sc(b1,G1),sc(b2,G2),sc(-16*ka,mul(add(sc(k1,X),[k0]),add(sc(k1,X),[k0]))))
        # 24W^2-16(W-T)^2=8W^2+32WT-16T^2, T=k1 X+k0 ; +24 Qb W from -24Qb Q
        T=add(sc(k1,X),[k0])
        def f(u,v):
            m=((u+v)/2).mid(); h=hull(u,v); Wm=c.W(m); Wh=hull(c.W(u),c.W(v)); dW=hull((c.r1*u/(c.r1+u)).sqrt(),(c.r1*v/(c.r1+v)).sqrt())
            F0=ka*(8*Wm*Wm+32*Wm*pe(T,m)+24*Qb*Wm)+pe(pol,m)
            D=ka*(16*Wh*dW+32*dW*pe(T,h)+32*Wh*pe(dp(T),h)+24*Qb*dW)+pbound(dp(pol),u,v)
            return bool(F0+D*(h-m)>0)
        run('F',f)
    return res,N
if __name__=='__main__':
    fn=sys.argv[1] if len(sys.argv)>1 else 'certificate.json'; cells=json.load(open(fn)); bad=0; tot=0
    lam32=76*arb(8).sqrt()/(75+arb(125).sqrt()); lmax=(lam32.log()*2/3).exp(); Rmax=lmax/2; print('lambda_max =',lmax.str(12),' R_max =',Rmax.str(12))
    assert cells[0]['first'] and cells[0]['R1']==.5; assert all(cells[i]['R2']==cells[i+1]['R1'] for i in range(len(cells)-1)); assert Rmax<rat(cells[-1]['R2']); print('the',len(cells),'cells cover [1/2, R_max]')
    for d in cells:
        r,n=check(d); tot+=n; good=all(r.values()); bad+=not good
        print('[%s, %s] %s boxes %d'%(d['R1'],d['R2'],'ok' if good else 'FAILED '+str([k for k in r if not r[k]]),n),flush=True)
    print('ALL CELLS VERIFIED' if not bad else '%d CELLS FAILED'%bad,'; boxes',tot)
