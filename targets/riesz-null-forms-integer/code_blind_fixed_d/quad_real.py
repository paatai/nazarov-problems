# Curated by Paata Ivanisvili
# End-to-end test (numerical, not part of the proof): b^_l(tau) of an actual form by two-dimensional Gauss quadrature of the kernel B = VL itself (300 bits) against formula (2.2).
import sys,time
from fractions import Fraction as Fr
from flint import arb,acb,ctx
from forms import load,FILES
from region3 import Form,A
def run(name,tests):
    ctx.prec=300; f=[x for x in FILES if name in x][0]; m,d,K,B=load(f); t0=time.time(); n=30
    gl=[arb.legendre_p_root(n,k,weight=True) for k in range(n)]; gl=[(arb(x.mid()),arb(w.mid())) for x,w in gl]
    comp=lambda ed:[((a+b)/2+(b-a)/2*x,(b-a)/2*w) for a,b in zip(ed[:-1],ed[1:]) for x,w in gl]
    pi=arb.pi(); T=comp([arb(x) for x in (0,0.0625,0.125,0.25,0.5,0.75,1,1.5,2,3,4,6,9,14,20,30,45)]); TH=comp([pi*arb(x) for x in (0,0.0625,0.125,0.1875,0.25,0.375,0.5,0.625,0.75,0.875,1)])
    lam=A(Fr(d-2,2)); th=[]
    for x,w in TH:
        c=x.cos(); P=[arb(1),c]; lm=max(l for l,_ in tests)
        for j in range(1,lm): P.append((2*(j+lam)*c*P[-1]-j*P[-2])/(j+2*lam))
        th.append((c,w*x.sin()**(d-2),P))
    res=[arb(0) for _ in tests]; BB={}
    for k,u,v,b in B: BB.setdefault(int(2*(u+v)),{}).setdefault(k,[]).append((A(u-v),A(b),A(1-u-v)))
    for t,wt in T:
        ch=2*t.cosh(); sh=2*t.sinh(); co=[]
        for w2,D in BB.items():
            for k,L in D.items():
                a=arb(0);bb=arb(0)
                for e,b,g in L: ex=(e*t).exp(); ei=1/ex; a+=b*e*(ex+ei); bb+=b*(ex-ei)*g*sh
                co.append((w2,k,a,bb))
        inner=[arb(0)]*len(tests)
        for c,w,P in th:
            C=2*c; R=ch-C; q=1/R.sqrt(); y=C*C-4; yp=[arb(1)]
            for _ in range(K): yp.append(yp[-1]*y)
            qp=[arb(1)]; mx=max(BB); 
            for _ in range(mx+1): qp.append(qp[-1]*q)
            s=arb(0)
            for w2,k,a,bb in co: s+=yp[k]*qp[w2]*(a*R+bb)
            s*=w
            for i,(l,tau) in enumerate(tests): inner[i]+=s*P[l]
        for i,(l,tau) in enumerate(tests): res[i]+=wt*(arb(tau)*t).cos()*inner[i]
    area=2*pi**A(Fr(d-1,2))/A(Fr(d-1,2)).gamma(); F=Form(f); ctx.prec=300
    for (l,tau),r in zip(tests,res):
        q=2*area*r; x=A(Fr(l-1,2)); eta=arb(tau)/2; G={u:acb(x+A(Fr(u,2)),eta).gamma()*acb(x+A(F.De)-A(Fr(u,2)),-eta).rgamma() for u in F.us}; s=arb(0)
        for (u,v),c in F.c.items(): s+=c*(G[v].conjugate()*G[u]).imag
        fo=2*pi**A(Fr(d,2))*arb(tau)*s; print('%s l=%d tau=%g: quadrature %.12g  formula %.12g  rel.diff %.1e  (%.0fs)'%(name,l,tau,float(q),float(fo),abs(float(q/fo)-1),time.time()-t0),flush=True)
run(sys.argv[1],[(0,1.6),(1,0.4),(2,5.0),(3,12.0),(6,20.0)])
