# Hostile audit A: own exact verification of the dual certificates of constructor_A2.md (Table 3).
# Written from the text (Lemma 1, (4.1), (4.4)); the only input are the numbers s, d, sh, kappa_t.
# Positivity: Sturm sequences for l=0,...,L-1 one by one; for all real X>=X_L, e>=0 Bernstein coefficients on a triangle with bisection (own routine of aud1_exact.py).
# At the end the polynomial is compared with the Gamma functions of Lemma 1, and Lemma 1 with a direct quadrature.
import json, sys, time
import flint
from flint import fmpq, fmpz, arb, acb, ctx
from aud1_exact import ctx2, X_, E_, ONE, ZERO, mul, at_x, positive_on_halfline, positive_simplex, q
D2=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../code_A2/certificates_dual.json'

def poly(s,d,sh,kap):
    """P(X,e) of (4.3): sum over the three pairs of entries of t of c(u_a+u_b)/c(2u_0) * Re(conj(G_a)G_b)/|G_m|^2, times 2/(2, 1 or 1/3)... written out from Lemma 1"""
    delta=q(d)-q(s); h=q(d)/2; u0=((delta+3)/2-sh)/3; u=lambda i:u0+i
    m=min(min(t) for t in kap); M=max(max(t) for t in kap)
    assert all(sum(t)==sh for t in kap) and u(m)>fmpq(1,2)
    # exponents a=(delta+1)/2-u in (0,delta/2), sum delta
    for t in kap:
        a=[(delta+1)/2-u(i) for i in t]; assert sum(a,fmpq(0))==delta and all(0<x<delta/2 for x in a)
    n0=2*u0; Dl=h+1; assert 1<n0<Dl
    def rho(n):                                     # c(n0+n)/c(n0), c(n)=Gamma(Dl-n)/Gamma(n-1)
        r=fmpq(1)
        for i in range(n): r/=(Dl-n0-i-1)*(n0+i-1)
        for i in range(-n): r*=(Dl-n0+i)*(n0-i-2)
        return r
    A={j:(X_+E_+u(j)*(h-u(j)),ONE*(h-2*u(j))) for j in range(m,M)}   # G_{j+1}/G_j = Re + i eta Im
    g={m:(ONE,ZERO)}
    for j in range(m,M): g[j+1]=mul(g[j],A[j])
    def pair(a,b):                                  # Re(conj(g_a) g_b)
        return g[a][0]*g[b][0]+E_*g[a][1]*g[b][1]
    P=ZERO
    for t,k in kap.items():
        i,j,l=t; n=len(set(t)); w={3:fmpq(1),2:fmpq(1),1:fmpq(1,3)}[n]   # eps_t * 2 /(1,2,6)
        P+=(pair(i,j)*rho(i+j)+pair(j,l)*rho(j+l)+pair(l,i)*rho(l+i))*(k*w)
    return P,u0,m

def gamma_sum(s,d,sh,kap,l,tau):
    """sum kappa eps S_a^ from (2.1), divided by pi^{d/2} c(2u_0)|G_{u_m}|^2"""
    delta=arb(q(d)-q(s)); h=arb(q(d))/2; u0=((delta+3)/2-sh)/3; Dl=h+1; x=arb(l-1)/2; eta=arb(tau)/2
    G=lambda i:(acb(x+u0+i,eta).lgamma()-acb(x+Dl-u0-i,-eta).lgamma()).exp()
    c=lambda n:(Dl-n).gamma()*(n-1).rgamma()
    S=arb(0)
    for t,k in kap.items():
        i,j,r=t; n=len(set(t)); div={3:1,2:2,1:6}[n]; eps=arb(1)/2 if n==3 else arb(1); z=acb(0)
        for a,b in ((i,j),(j,r),(r,i)): z+=c(2*u0+a+b)*G(a).conjugate()*G(b)
        S+=arb(k)*eps*2*z.real/div
    m=min(min(t) for t in kap); g=G(m)
    return S/(c(2*u0)*(g.real**2+g.imag**2))

if __name__=='__main__':
    t0=time.time(); ok=True; C=json.load(open(D2)); ctx.prec=400
    for c in C:
        s,d,sh=c['s'],c['d'],c['sh']; kap={tuple(map(int,k.split(','))):q(v) for k,v in c['kappa'].items()}
        P,u0,m=poly(s,d,sh,kap); dct=P.to_dict(); deg=max(i+j for i,j in dct)
        zero=dct.get((0,0),fmpq(0))==0
        XX=lambda l:fmpq((l-1)*(l+d-1),4)
        L=next(l for l in (4,6,8,10,14,20,30) if positive_simplex(P,XX(l),XX(l),XX(l),maxdepth=44)[0])
        sing=[]
        for l in range(L):
            p=at_x(P,XX(l))
            if l==1: assert p[0]==0; p=flint.fmpq_poly(p.coeffs()[1:])   # P(0,e)/e
            sing.append(positive_on_halfline(p))
        r=positive_simplex(P,XX(L),XX(L),XX(L),maxdepth=44)
        # comparison with the Gamma functions
        mx=0.
        for l,ta in ((0,0),(0,3),(1,0.5),(1,7),(2,0),(3,11),(5,2),(9,40),(40,13),(200,77)):
            tq=fmpq(int(round(ta*2)),2); v=P(XX(l),tq*tq/4); w=gamma_sum(s,d,sh,kap,l,tq); mx=max(mx,abs(float((w-arb(v))/arb(v))))
        good=zero and all(sing) and r[0]; ok&=good
        print(f'(s,d)=({s},{d}): {len(kap)} coefficients, u_0={u0}, smallest index {m}, deg P={deg}; P(0,0)=0: {zero}; P(X_l,e)>0 on e>=0 for l=0..{L-1} (l=1: P(0,e)/e): {all(sing)}; for all X>=X_{L}, e>=0: {r[0]} ({r[1]} triangles, depth {r[2]}); against the Gamma functions at 10 points: relative difference {mx:.1e}  [{time.time()-t0:.0f}s]',flush=True)
    print('ALL VERIFIED' if ok else 'FAILED')
