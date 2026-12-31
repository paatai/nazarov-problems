# Curated by Paata Ivanisvili
# p_x(e)^2 = sup |F(x)|^2 over F in PW_{t Sigma}, int_{R\S}|F|^2 e^{-2 pi t l} <= 1, by Nystroem in high precision. Sigma symmetric about 0 (real kernel)
import numpy as np, sys, time
from flint import arb, arb_mat, ctx
_c={}
def gl(n,prec):
    if (n,prec) not in _c:
        ctx.prec=prec; X=[];W=[]
        for k in range(n):
            x,w=arb.legendre_p_root(n,k,weight=True); X.append(x.mid()); W.append(w.mid())
        _c[(n,prec)]=(X,W)
    return _c[(n,prec)]
def nodes(hull,t,L,E):
    '''Gauss nodes: error of the rule for frequency kappa=pi*hull*t*L on [-1,1] is about (e*kappa/(4n))^(2n) <= exp(-E)'''
    ka=np.pi*hull*t*L; n=int(ka/2)+8
    while 2*n*np.log(4*n/(np.e*ka))<E: n+=1
    return n
def pointwise(S,ell,Sig,t,xs,extra=26,bits=9.6,Amax=None):
    """S: list of (a,b); ell: list of (a,b,value) outside S; Sig: list of (al,be) symmetric set; returns log p_x(e)^2 for x in xs"""
    hull=max(b for a,b in Sig)-min(a for a,b in Sig); mass=sum(b-a for a,b in Sig); A=max(b-a for a,b in S)
    tot0=sum(b-a for a,b in S)+sum(b-a for a,b,v in ell if v>0); E=2*np.pi*t*min(mass*tot0,hull*A*1.2)*.62+45
    if Amax is not None: E=2*np.pi*t*Amax+38
    prec=int(3.2*E/np.log(2)+120); ctx.prec=prec; pi=arb.pi()
    pts=[];w=[]
    for a,b,v in [(a,b,None) for a,b in S]+[e for e in ell if e[2]>0]:
        n=nodes(hull,t,b-a,E); X,W=gl(n,prec); a=arb(a);b=arb(b)
        g=arb(1) if v is None else 1-(-2*pi*t*arb(v)).exp()
        for x,ww in zip(X,W): pts.append(((a+b)/2+(b-a)/2*x).mid()); w.append((ww*(b-a)/2*g).sqrt().mid())
    m=len(pts); T=[(arb(al)*t,arb(be)*t) for al,be in Sig]
    def trig(x): return [((2*pi*al*x).cos(),(2*pi*al*x).sin(),(2*pi*be*x).cos(),(2*pi*be*x).sin()) for al,be in T]
    tr=[trig(x) for x in pts]; tot=sum((be-al for al,be in T),arb(0))
    def K(i,x,tx):      # kernel sum_j int_{al}^{be} cos(2 pi xi (x-y)) d xi (Sigma symmetric)
        d=x-pts[i]; s=arb(0)
        for (c1,s1,c2,s2),(C1,S1,C2,S2) in zip(tr[i],tx): s+=(S2*c2-C2*s2)-(S1*c1-C1*s1)
        return s/(2*pi*d)
    M=arb_mat(m,m)
    for i in range(m):
        M[i,i]=1-w[i]*w[i]*tot
        for j in range(i):
            v=-(w[i]*w[j]*K(i,pts[j],tr[j])).mid(); M[i,j]=v; M[j,i]=v
    B=arb_mat(m,len(xs))
    for q,x in enumerate(xs):
        x=arb(x); tx=trig(x)
        for i in range(m): B[i,q]=(w[i]*K(i,x,tx)).mid()
    Y=M.solve(B,algorithm='approx'); out=[]
    for q in range(len(xs)):
        s=tot
        for i in range(m): s+=B[i,q].mid()*Y[i,q].mid()
        out.append(float(s.mid().log().mid()))
    return np.array(out),m,prec
if __name__=="__main__":
    import sys
    from mart import solve
    # exact values: S=interval, |S|=1: A(S,Sigma)=max u_Sigma ; Sigma=interval: |Sigma| u_S(x)
    for Sig in ([(-.51,-.01),(.01,.51)],[(-.8,-.3),(.3,.8)],[(-.65,-.45),(-.3,.3),(.45,.65)]):
        r=np.array([pointwise([(-.5,.5)],[],Sig,t,[.0137,.21])[0] for t in (8,12,16,24,32)]); T=np.array((8,12,16,24,32.)); print('local slopes x=.0137',np.round((r[1:,0]-r[:-1,0])/(2*np.pi*(T[1:]-T[:-1])),4),'exact max u_Sigma',round(solve([s[0] for s in Sig],[s[1] for s in Sig])[0].max(),4))
    r=np.array([pointwise([(-.8,-.2),(.1,.7)],[],[(-.5,.5)],t,[-.47,.3,.65])[0] for t in (8,16)]); print('S two intervals, Sigma interval:',np.round((r[1]-r[0])/(2*np.pi*8),4))
    from mart import solve as sv
