# Curated by Paata Ivanisvili
# Proposition 7(a), own proof by computer: 2h r^{-13} Phi(r e^{i phi}) >= delta max(1/r,1-h)^2 for r>=r0, r cos(phi)>=-5/2.
# chart 1: 1-h = kappa eps^2, 0<=kappa<=1, eps in [0,r0^{-1/2}]:   F/eps^4   = sum x_{ej} kappa^j eps^{e+2j-4}
# chart 2: 1-h = sigma^2, eps = mu sigma, 0<=mu<=1:                 F/sigma^4 = sum x_{ej} mu^e  sigma^{e+2j-4}, rectangles with mu*sigma > r0^{-1/2} are dropped
# On every rectangle: complete Taylor polynomial at the centre; |value at centre| minus the sum of all other terms.
import sys
from flint import arb,arb_poly,ctx,fmpq
from region_a_poly import *
ctx.prec=400
q=lambda x:arb(fmpq(Fr(x).numerator,Fr(x).denominator))
def build(T):
    rp=1/arb.pi().sqrt(); c1=defaultdict(dict); c2=defaultdict(dict)
    for (e,j),x in T.items():
        v=q(x)*(rp if e%2 else 1); c1[j][e+2*j-4]=v; c2[e][e+2*j-4]=v
    f=lambda c:[arb_poly([c[k].get(m,arb(0)) for m in range(max(c[k])+1)]) if k in c else arb_poly([0]) for k in range(max(c)+1)]
    return f(c1),f(c2)
def lower(rows,xc,a,yc,b):                       # sum_k X^k rows[k](Y), X in [xc-a,xc+a], Y in [yc-b,yc+b]
    sh=[p(arb_poly([arb(yc),1])) for p in rows]; D=max(p.length() for p in sh); lb=None; tot=arb(0); B=arb(1); ax=arb(a); by=arb(b)
    for m in range(D):
        pol=arb_poly([p[m] for p in sh])(arb_poly([arb(xc),1])); A=arb(1)
        for l in range(pol.length()):
            if l==0 and m==0: c0=pol[0]
            else: tot+=abs(pol[l]).upper()*A*B
            A*=ax
        B*=by
    return c0-tot,c0
def run(rows,x0,x1,y0,y1,need,skip,name):
    st=[(fmpq(x0),fmpq(x1),fmpq(y0),fmpq(y1))]; cnt=0; mn=None; small=None
    while st:
        a,b,c,d=st.pop()
        if skip(a,b,c,d): continue
        lb,c0=lower(rows,(a+b)/2,(b-a)/2,(c+d)/2,(d-c)/2); cnt+=1
        if lb>need:
            if mn is None or lb<mn: mn=lb
            if small is None or c0<small[0]: small=(c0,float(((a+b)/2).p)/float(((a+b)/2).q),float(((c+d)/2).p)/float(((c+d)/2).q))
            continue
        assert cnt<60000,(name,a,b,c,d)
        if (b-a)*3>(d-c)*8: m=(a+b)/2; st+= [(a,m,c,d),(m,b,c,d)]
        else: m=(c+d)/2; st+=[(a,b,c,m),(a,b,m,d)]
    print('%s: %d rectangles tested, all kept ones have lower bound > %s; smallest value at a centre %s at (%.4f,%.4f)'%(name,cnt,need.str(4),small[0].str(5,radius=False),small[1],small[2]),flush=True)
if __name__=='__main__':
    r0=int(sys.argv[1]) if len(sys.argv)>1 else 20; delta=q(Fr(1,10**7)); cm=-Fr(5,2*r0)
    beta=load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','code_P15','form15.json')); F=assemble(V(L_of(beta,16))); T=table(F)
    CE,CI=bounds(r0,cm); S={k:sum((abs(q(x)) for x in F[k].values()),arb(0)) for k in F}; r=arb(r0)
    G=sum((abs(q(x))/r**j for j,x in enumerate(rho)),arb(0))
    err=r**(2-J)*(2*S['C']*CE*(2*G+CE/r**J)+(S['B1']*(CE+2*CI)+2*S['B2']*CE)/(arb.pi()*r).sqrt())
    print('Curated by Paata Ivanisvili'); print('r0=%d; sums of |coefficients| of A,C,B1,B2: %s; CE=%s CI=%s; error/weight <= %s'%(r0,[S[k].str(3,radius=False) for k in ('A','C','B1','B2')],CE.str(4,radius=False),CI.str(4,radius=False),err.str(4,radius=False)))
    assert all(e+2*j>=4 for e,j in T); c1,c2=build(T); need=delta+err
    em=fmpq(1)/fmpq(int(1000*(r0-0.001)**.5),1000); assert arb(em)>=1/arb(r0).sqrt(); hmin=((1+q(cm))/2).sqrt(); sm=fmpq(5825,10000); assert arb(sm)**2>1-hmin or r0!=20
    if r0!=20: sm=fmpq(int(10000*float((1-hmin).sqrt().upper().str(12,radius=False)))+1,10000)
    run(c1,0,1,0,em,need,lambda *a:False,'chart 1'); run(c2,0,1,0,sm,need,lambda a,b,c,d:a*c>em,'chart 2'); print('PART (a) PROVED for r0=%d'%r0)
