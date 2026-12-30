# Curated by Paata Ivanisvili
"""Own check of the numerical step (3.3) of Theorem 3 (s and an incentre; 3 <= d <= 7), interval arithmetic mpmath.iv.
Differences to thm3_check.py: E_m, E'_m are enclosed by the sign of the derivative; m(q) comes from a series that is integrated twice (no Bessel function);
F(q)=E(sqrt(1+q^2)-1)-Delta(S m(q)-1-q) is bounded from below by CONVEXITY: on a cell m <= chord and sqrt(1+q^2) >= tangent, so F >= a linear function; for q >= Q one uses m(q) <= m(Q)+q-Q."""
from mpmath import iv, mp, mpf
import mpmath, sys
iv.dps=30; mp.dps=30; I=iv.mpf; PI=iv.pi
lo=lambda x: mpf(x.a); hi=lambda x: mpf(x.b)
def J(n,x,y):                                                                   # int_x^y sin^n, by the recursion
    if n==0: return y-x
    if n==1: return iv.cos(x)-iv.cos(y)
    return (iv.sin(x)**(n-1)*iv.cos(x)-iv.sin(y)**(n-1)*iv.cos(y)+(n-1)*J(n-2,x,y))/n
def E(m,a):  c=1/J(m-2,I(0),PI); t=(PI+a)/2; return 1+c*(iv.sin(a)**(m-1)/(m-1)+iv.cos(a)*J(m-2,a,t)-J(m-2,t,PI))      # relative to R
def dE(m,a): return iv.cos(a/2)**m-iv.sin(a)*J(m-2,a,(PI+a)/2)                                                          # derivative / c_m
def Es(m,a): c=1/J(m-2,I(0),PI); return c*(iv.sin(a)**(m-1)/(m-1)+iv.cos(a)*J(m-2,a,a+PI/2))                            # relative to the diameter
def dEs(m,a): return iv.cos(a)**(m-1)-iv.sin(a)*J(m-2,a,a+PI/2)
def sign(f,m,a,b,dep=0):                                                        # sign of f on [a,b], proved by subdivision (0 = not proved)
    v=f(m,I([a,b]))
    if lo(v)>0: return 1
    if hi(v)<0: return -1
    if dep>40: return 0
    c=(a+b)/2; s=sign(f,m,a,c,dep+1); return s if s and s==sign(f,m,c,b,dep+1) else 0
def maximum(f,df,m,end):                                                        # max of f(m,.) over [0,end] with proof: df>0 on [0,x1], df<0 on [x2,end]
    top=hi(end); e=I(top)
    if lo(df(m,end))>=0: assert sign(df,m,mpf(0),lo(end),0)==1; return f(m,end),float(top)
    a,b=mpf(0),top
    for k in range(46):
        c=(a+b)/2; v=df(m,I(c))
        if lo(v)>0: a=c
        elif hi(v)<0: b=c
        else: break
    w=mpf(10)**-9; x1,x2=a-w,b+w; assert sign(df,m,mpf(0),x1)==1 and sign(df,m,x2,top)==-1,(m,x1,x2)
    return f(m,I([x1,x2])),float(a)
EUL=iv.euler
def m(q):                                                                       # q>0 exact: 1/(2pi)+3q/4+(1/2pi) sum q^(2k+2)/((2k+1)(2k+2)4^k k!^2) (-ln(q/2)-gamma+H_k+1/(2k+1)+1/(2k+2))
    if q==0: return 1/(2*PI)
    q=I(q); L=iv.log(q/2); s=I(0); H=I(0); f=I(1)
    for k in range(40):
        if k: H+=I(1)/k; f*=4*k*k
        s+=q**(2*k+2)/((2*k+1)*(2*k+2)*f)*(-L-EUL+H+I(1)/(2*k+1)+I(1)/(2*k+2))
    return 1/(2*PI)+3*q/4+(s+I(['-1e-20','1e-20']))/(2*PI)                       # the rest of the series is < 1e-20 for q <= 2
def check(d,E0,E1,N,Q):                                                         # lower bound of F over [0,oo)
    S=2*iv.sqrt(I(d)) if d%2 else 2*I(d+1)/iv.sqrt(I(d+2)); De=E1-E0; assert lo(De)>0; best=mpf(10); arg=None; M=[m(mpf(Q)*k/N) for k in range(N+1)]
    for k in range(N):
        a,b=mpf(Q)*k/N,mpf(Q)*(k+1)/N; c=(a+b)/2; r=iv.sqrt(1+I(c)**2)
        for x,mx in ((a,M[k]),(b,M[k+1])):                                       # the linear lower bound at both ends of the cell
            v=lo(E0*(r+I(c)/r*(I(x)-I(c))-1)-De*(S*mx-1-I(x)))
            if v<best: best,arg=v,x
    # q>=Q: F >= E0(sqrt(1+q^2)-1)-De(S(m(Q)+q-Q)-1-q), convex in q; tangent at Q
    r=iv.sqrt(1+I(Q)**2); v=E0*(r-1)-De*(S*M[N]-1-I(Q)); sl=E0*I(Q)/r-De*(S-1); return best,arg,lo(v),lo(sl),S
if __name__=="__main__":
    ER,ED={},{}
    for k in range(2,9):
        (a,x),(b,y)=maximum(E,dE,k,PI/2),maximum(Es,dEs,k,PI/6); ER[k],ED[k]=a,b
        print("m=%d  E_m = %s (alpha %.5f)   E'_m = %s (alpha %.5f)   widths %.0e %.0e"%(k,mpmath.nstr(lo(a),9),x,mpmath.nstr(lo(b),9),y,hi(a)-lo(a),hi(b)-lo(b)))
    assert abs((405+51*mp.sqrt(17))/512-lo(ER[3]))<1e-8 and abs(mp.sqrt(3)/4+1/(2*mp.pi)-lo(ED[2]))<1e-9 and abs((7+2*mp.sqrt(3))/16-lo(ED[3]))<1e-9 and abs(mp.sqrt(3)/4+5/(6*mp.pi)-lo(ED[4]))<1e-9 and abs((111+44*mp.sqrt(3))/256-lo(ED[5]))<1e-9
    for d in range(3,9):
        for n,T in (("R",ER),("diam",ED)):
            b,a,v,s,S=check(d,T[d-1],T[d],200,2); case0=hi((S-1)*(T[d]-T[d-1])); ok=b>0 and v>0 and s>0 and case0<lo(T[d-1]) and hi(S)<2*mp.pi
            print("d=%d %-4s: F >= %.6f on [0,2] (smallest near q=%.2f), at q>=2: value %.3f slope %.3f; case D'=0: %.4f < %.4f ; %s"%(d,n,b,a,v,s,case0,lo(T[d-1]),"PROVED" if ok else "not proved"))
