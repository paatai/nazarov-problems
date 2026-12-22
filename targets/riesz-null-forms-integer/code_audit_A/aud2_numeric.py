# Hostile audit A: numerical tests of Lemmas 2.1, 2.3, 2.4, 3.3-3.5 (own code; multiprecision; evidence only)
import json, numpy as np, gmpy2, sys, time
from gmpy2 import mpfr
from mpmath import mp, mpf, gamma, pi, mpc
from fractions import Fraction as Fr
from numpy.polynomial.legendre import leggauss
gmpy2.get_context().precision=220; mp.dps=40
HERE=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../code_A/'
def load():
    F={}
    A=json.load(open(HERE+'forms_alldim.json'))
    for k in A: F[(int(k),None)]=({tuple(map(int,a.split(','))):Fr(v) for a,v in A[k]['beta'].items()},A[k]['K'])
    for r in json.load(open(HERE+'certificates_fd.json')):
        it=r['beta'].items() if isinstance(r['beta'],dict) else [((b[0],b[1]),b[2]) for b in r['beta']]
        F[(int(r['s']),int(r['d']))]=({(tuple(map(int,k.split(','))) if isinstance(k,str) else tuple(k)):Fr(v) for k,v in it},0)
    return F
FORMS=load()
def laurent(beta,H):
    L={}
    def add(D,k,v): D[k]=D.get(k,0)+v
    for (u,v),b in beta.items(): add(L,(u-H,v-H,1-u-v),b); add(L,(v-H,u-H,1-u-v),-b)
    B={}
    for (a,b,c),k in L.items(): add(B,(a,b,c),k*(a-b)); add(B,(a+1,b,c-1),k*c); add(B,(a,b+1,c-1),-k*c)
    return {k:v for k,v in B.items() if v!=0}
def dR(B): return {(a,b,c-1):k*c for (a,b,c),k in B.items() if c!=0}
def box(B):
    D={}
    for (a,b,c),k in B.items():
        for key,v in (((a-1,b-1,c),k*a*b),((a,b-1,c-1),k*b*c),((a-1,b,c-1),k*a*c)):
            if v!=0: D[key]=D.get(key,0)+v
    return D
class Kern:
    def __init__(s,B): 
        s.t=[(k,mpfr(v.numerator)/mpfr(v.denominator)) for k,v in B.items()]; e=[i for k,_ in s.t for i in k]; s.lo=min(e);s.hi=max(e)
    def __call__(s,P,Q,R):          # numpy object arrays of mpfr
        def pw(X):
            d={0:X*0+1}; inv=1/X
            for i in range(1,s.hi+1): d[i]=d[i-1]*X
            for i in range(-1,s.lo-1,-1): d[i]=d[i+1]*inv
            return d
        p,q,r=pw(P),pw(Q),pw(R); S=P*0
        for (a,b,c),k in s.t: S=S+k*p[a]*q[b]*r[c]
        return S
mv=np.vectorize(lambda x: mpfr(float(x)) if not isinstance(x,type(mpfr(1))) else x,otypes=[object])
exp=np.vectorize(gmpy2.exp,otypes=[object]); cos=np.vectorize(gmpy2.cos,otypes=[object]); sin=np.vectorize(gmpy2.sin,otypes=[object])
def tof(a): return np.vectorize(float,otypes=[float])(a)

def test_bounds():
    print('--- Lemma 2.1: sup of |B|/(M^(-s-1) mu^(1-s)), |d_R B|/(M^(-s-1) mu^(-s-1)), |Box B|/(M^(-s-3) mu^(-s-1)) over triangles with mu/M = 10^-k (40 shapes each)')
    for key in ((13,None),(15,56),(21,53),(49,57)):
        beta,K=FORMS[key]; s=key[0];H=(s+1)//2; B=laurent(beta,H); ks=[Kern(B),Kern(dR(B)),Kern(box(B))]
        for side in ('y-z shortest','x-y shortest'):
            row=[]
            for k in (0.3,1,2,3,4,6):
                mu=mpfr(10)**mpfr(-k); th=mv(np.linspace(0,np.pi,40)); one=mpfr(1)
                # two points at distance mu, third at distance 1 from the first, angle th
                a2=th*0+mu**2; b2=th*0+one; c2=1+mu**2-2*mu*cos(th)
                P,Q,R=(b2,c2,a2) if side[0]=='y' else (a2,b2,c2)
                M2=np.maximum(np.maximum(P,Q),R); m2=np.minimum(np.minimum(P,Q),R)
                v=[]
                for f,e1,e2 in zip(ks,(s+1,s+1,s+3),(s-1,s+1,s+1)):
                    val=abs(f(P,Q,R))*M2**(e1//2)*m2**(e2//2); v.append(float(max(val)))
                row.append('/'.join(f'{x:.2g}' for x in v))
            print(f'  s={s} d={key[1]} {side}: '+'  '.join(row),flush=True)

def bhat_formula(beta,H,d,l,tau):
    """(2.9)"""
    D=mpf(d)/2+1; x=mpf(l-1)/2; eta=mpf(tau)/2; i=mpc(0,1)
    G=lambda u: gamma(x+u+i*eta)/gamma(x+D-u-i*eta)
    S=mpf(0); c={}
    for (u,v),b in beta.items():
        if u+v>=2:
            for w in (u,v):
                if w not in c: c[w]=G(w)
            S+=mpf(b.numerator)/b.denominator*gamma(D-u-v)/gamma(u+v-1)*(c[v].conjugate()*c[u]).imag
    return 2*pi**(mpf(d)/2)*tau*S
def bhat_direct(beta,H,d,ls,taus):
    """direct quadrature of the kernel on the cylinder"""
    f=Kern(laurent(beta,H)); xg,wg=leggauss(24)
    tp=[0,.02,.06,.15,.3,.5,.8,1.2,1.8,2.6,3.6,5,7,9.5,13,17,22,28]; hp=[0,.02,.06,.15,.3,.5,.75,1.0,1.25,1.5,1.75,2.0,2.3,2.6,np.pi]
    t=np.concatenate([(a+b)/2+(b-a)/2*xg for a,b in zip(tp,tp[1:])]); wt=np.concatenate([(b-a)/2*wg for a,b in zip(tp,tp[1:])])
    h=np.concatenate([(a+b)/2+(b-a)/2*xg for a,b in zip(hp,hp[1:])]); wh=np.concatenate([(b-a)/2*wg for a,b in zip(hp,hp[1:])])
    T=mv(t)[:,None]+mv(h)[None,:]*0; Th=mv(h)[None,:]+mv(t)[:,None]*0
    P=exp(T);Q=1/P;c=cos(Th);R=4*(( (P*0+1)*exp(T/2)-exp(-T/2))/2)**2+4*sin(Th/2)**2
    B=tof(f(P,Q,R)); cc=np.cos(h)
    from scipy.special import gegenbauer
    S=float(2*pi**(mpf(d-1)/2)/gamma(mpf(d-1)/2)); out={}
    for l in ls:
        g=gegenbauer(l,(d-2)/2); Pl=g(cc)/g(1.0)
        bt=(B*(Pl*np.sin(h)**(d-2)*wh)[None,:]).sum(1)*S
        for ta in taus: out[(l,ta)]=2*float((bt*np.cos(ta*t)*wt).sum())
    return out
def test_multipliers(cases=None):
    print('--- Lemmas 2.3, 2.4: direct quadrature of the kernel against (2.9); largest relative difference over l=0,1,2,3,5, tau=0.4,1.5,5')
    for key,d in cases or (((13,None),15),((13,None),17),((13,None),30),((15,56),56),((21,53),53),((27,53),53),((37,53),53),((43,57),57),((49,57),57)):
        beta,K=FORMS[key];H=(key[0]+1)//2; ls=(0,1,2,3,5);ts=(0.4,1.5,5.0); D=bhat_direct(beta,H,d,ls,ts); w=0;mn=1e99;sc=0
        for k,v in D.items():
            F=float(bhat_formula(beta,H,d,*k)); w=max(w,abs(v-F)/abs(F)); mn=min(mn,F); 
        print(f'  s={key[0]} d={d}: {w:.1e}; all positive: {mn>0}; examples (l,tau): (0,0.4) {D[(0,0.4)]:.6e} / {float(bhat_formula(beta,H,d,0,0.4)):.6e}; (3,5) {D[(3,5.0)]:.6e} / {float(bhat_formula(beta,H,d,3,5.0)):.6e}',flush=True)
if __name__=='__main__':
    t=time.time()
    if len(sys.argv)>1: test_multipliers([((int(a.split(',')[0]),int(a.split(',')[1])),int(a.split(',')[1])) for a in sys.argv[1:]])
    else: test_bounds(); test_multipliers()
    print(f'[{time.time()-t:.0f}s]')
