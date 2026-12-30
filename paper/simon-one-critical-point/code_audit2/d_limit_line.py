# Curated by Paata Ivanisvili
# Second paper audit N149 (paper III): Lemma 8.1 and (8.4): t^{-(4m+3)} H_A(x^t) for A=(4-y^2)^{2m}, m=1,2, against the
# KdV energies  (1/2)4^{2m} * 4 * sum_{+-} int D_m(V_{+-}),  V=-u/2,  D_1=V''^2+10VV'^2+5V^4, D_2 from the Riccati recursion.
import numpy as np, sympy as sp
from math import comb
X=sp.symbols('X'); V=sp.Function('V')
def density(n):                                  # int s_{2n+1}, s_1=-V, s_{j+1}=s_j'+sum s_i s_{j-i}
    s=[None,-V(X)]
    for j in range(1,2*n+1):
        s.append(sp.expand(sp.diff(s[j],X)+sum(s[i]*s[j-i] for i in range(1,j))))
    return s[2*n+1]
def moments(k): return 0 if k%2 else 2*comb(k,k//2)//(k//2+1)
def Phi(A):
    n=len(A)-1; d=[0]*(n+2)
    for k in range(n+1): d[k+1]+=A[k]
    for k in range(1,n+1):
        for i in range(k): d[k-1-i]-=A[k]*moments(i)
    return [sp.Integer(0)]+[sp.Rational(d[i],i+1) for i in range(n+2)], sum(A[k]*moments(k) for k in range(n+1))
LD=np.longdouble
def H(x,j0,A):                                   # x[i]=x_{j0+i}, j0 even; exact local sum with banded powers in long double
    phi,c=Phi(A); L=len(phi)-1
    x=np.concatenate([np.zeros(4*L,LD),x,np.zeros(4*L+len(x)%2,LD)])
    p=1+x[0::2]/2; q=x[1::2]; n=len(q)           # p_n joins n-1,n
    # D^k = J^k - J0^k in diagonal storage: rows index n, offset m in [-L,L]
    def mul(B,p,q):                              # B*J
        R=np.zeros_like(B)
        R+=B*0
        off=B.shape[0]//2
        for m in range(-off,off+1):
            col=np.arange(n)+m
            ok=(col>=0)&(col<n)
            qq=np.zeros(n,LD); qq[ok]=q[col[ok]]
            R[m+off]+=B[m+off]*qq
            # entry (r,c)->(r,c-1): coefficient J_{c,c-1}=p_c ; (r,c)->(r,c+1): J_{c,c+1}=p_{c+1}
            if m-1>=-off:
                pp=np.ones(n,LD); pp[ok]=p[col[ok]]; R[m-1+off]+=B[m+off]*pp
            if m+1<=off:
                pp=np.ones(n,LD); ok2=(col+1>=0)&(col+1<n); pp[ok2]=p[col[ok2]+1]; R[m+1+off]+=B[m+off]*pp
        return R
    off=L+1
    I=np.zeros((2*off+1,n),LD); I[off]=1
    B=I.copy(); B0=I.copy(); tot=np.zeros(n,LD); one=np.ones(n,LD); zero=np.zeros(n,LD)
    for k in range(1,L+1):
        B=mul(B,p,q); B0=mul(B0,one,zero)
        if phi[k]!=0:
            co=LD(int(phi[k].p))/LD(int(phi[k].q)); tot+=co*(B[off]-B0[off])
    keep=slice(L+1,n-L-1)
    return tot[keep].sum()-LD(c)*np.log(p).sum()
g=lambda s,a,b,w: a*np.exp(-(s/w)**2)*(1+b*s)
up=lambda s: g(s,-1.6,0.5,1.0); um=lambda s: g(s,1.1,-0.4,0.8)
sX=sp.symbols('s')
expr={+1:-sp.Rational(16,10)*sp.exp(-sX**2)*(1+sX/2), -1:sp.Rational(11,10)*sp.exp(-(sX/sp.Rational(8,10))**2)*(1-sp.Rational(4,10)*sX)}
xs=np.linspace(-9,9,20001)
for m in (1,2):
    dens=density(2*m+1)
    quad=1 if True else 0
    # normalisation: coefficient of V^{(2m)}^2 after integration by parts: evaluate quadratic part with a test function
    pred=0.0
    f=sp.lambdify(sX,0*sX)
    eps=sp.symbols('eps')
    # quadratic part of int s_{2n+1}: +- int (V^{(2m)})^2 ; determine sign and factor numerically
    test=sp.exp(-sX**2)
    def integ(e):
        F=sp.lambdify(sX,e,'numpy'); v=F(xs); return np.sum(v)*(xs[1]-xs[0])
    qd=integ(sp.diff(dens.subs(V(X),eps*test.subs(sX,X)).doit().subs(X,sX),eps,2).subs(eps,0)/2) if m==1 else None
    if m==1:
        fac=integ(sp.diff(test,sX,2)**2)/qd
        chk=sp.simplify(0)
    else:
        lin=sum(t for t in sp.Add.make_args(dens) if sp.Poly(1,X) is not None and sum(p.exp if p.is_Pow else 1 for p in sp.Mul.make_args(t) if p.has(V))==2)
        fac=integ(sp.diff(test,sX,4)**2)/integ(lin.subs(V(X),test.subs(sX,X)).doit().subs(X,sX))
    E=0.0
    for sg in (1,-1):
        VV=-expr[sg]/2
        E+=integ(dens.subs(V(X),VV.subs(sX,X)).doit().subs(X,sX))*fac
    E*=0.5*4**(2*m)*4
    A=[int(c) for c in np.round(np.polynomial.polynomial.polypow([4,0,-1],2*m)).astype(int)]
    out=[]
    for t in ((0.2,0.1,0.05,0.025) if m==1 else (0.3,0.2,0.15,0.1)):
        J=int(7/t); j=np.arange(-2*(J//2),2*(J//2)+2)
        s=LD(t)*j.astype(LD)
        x=LD(t)**2*(up(s)+np.where(j%2==0,1,-1)*um(s))
        out.append(float(H(x,j[0],A)/LD(t)**(4*m+3)))
    print(f'm={m}: normalisation factor of int s_{4*m+3} = {fac:.6f}; predicted E(u) = {E:.6f};  H_A(x^t)/t^{4*m+3} =',' '.join(f'{o:.5f}' for o in out))
