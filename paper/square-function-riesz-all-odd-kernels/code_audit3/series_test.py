# Curated by Paata Ivanisvili
"""Paper audit 3: numerical test of Lemma 4.3 with all constants (evidence only; the lemma was derived by hand in AUDIT_paper_3.md).
Kernel of order 5: B'=V[L]/8, L=(Q^-3-P^-3)R^-2-(P-Q)(PQ)^-3+(3/2)(P-Q)(P-R)(Q-R)R(PQR)^-3, V=P d_P-Q d_Q+(P-Q)d_R; for it N(xi,T)=(T/4)((3xi-8)^2+T) > 0 for all n.
(1) exact: the monomials, (C1), (C2) and this formula for N, from the definition (4.1).
(2) the multipliers of B(P,Q,R)=int int B'(P+a^2,Q+b^2,R+(a-b)^2) da db in R^d by quadrature of the definitions (4.2) and (2.3) in (t,gamma,a,b), against the series (4.3).
(3) equation (4.5) for the kernel of order 15: Fourier transform of beta_n, by a contour integral in gamma and quadrature in t with 170 digits, for n=0, n=3 (where N(xi_3,T)<0 for small T) and n=20."""
import json, os, math
import numpy as np, mpmath as mp
from fractions import Fraction as Fr
from scipy.special import roots_gegenbauer, loggamma, gammaln
HERE=os.path.dirname(os.path.abspath(__file__))
# (1)
L={}
def add(D,k,x): D[k]=D.get(k,Fr(0))+x
for k,x in (((0,-3,-2),1),((-3,0,-2),-1),((-2,-3,0),-1),((-3,-2,0),1)): add(L,k,Fr(x))
for i,x in (((1,0,0),1),((0,1,0),-1)):
    for j,y in (((1,0,0),1),((0,0,1),-1)):
        for k,z in (((0,1,0),1),((0,0,1),-1)): add(L,(i[0]+j[0]+k[0]-3,i[1]+j[1]+k[1]-3,i[2]+j[2]+k[2]+1-3),Fr(3,2)*x*y*z)
B={}
for (a,b,c),x in L.items(): add(B,(a,b,c),x*(a-b)/8); add(B,(a+1,b,c-1),x*c/8); add(B,(a,b+1,c-1),-x*c/8)
B={k:x for k,x in B.items() if x}; assert all(B.get((b,a,c))==x for (a,b,c),x in B.items()); h=3; S={}
for (a,b,c),x in B.items():
    for k in ((a,b,c),(a,c,b),(c,a,b)): add(S,k,x)
W={}
for k,x in (((-2,-3,0),1),((-3,-2,0),1),((-3,-3,1),-1)):
    for t in range(3): add(W,k[t:]+k[:t],Fr(x,2))
# Cyc T_s=1/2 sum over the three vertices of (P+Q-R)(PQ)^{-3}
assert {k:v for k,v in S.items() if v}=={k:v for k,v in W.items() if v}; T=[(a,b,c,x) for (a,b,c),x in B.items()]     # B = sum of x P^aQ^bR^c, i.e. x_f=x for the ordered pairs
assert all(sum(x*c**n*((a==-3)+(b==-3)) for a,b,c,x in T)==0 and sum(x*(a**n+b**n) for a,b,c,x in T if c==-3)==0 for n in (0,1)) and min(min(t[:3]) for t in T)==-3
def N(xi,Tv,terms,K):
    eta=mp.sqrt(Tv); tot=mp.mpf(0)
    for a,b,c,x in terms:
        if c<0:
            u=v=mp.mpc(1)
            for r in range(-K,a): u*=xi+r+1j*eta
            for r in range(-K,b): v*=xi+r+1j*eta
            tot+=mp.mpf(x.numerator)/x.denominator/math.factorial(-c-1)*mp.re(u*mp.conj(v))
    return tot
mp.mp.dps=30; print('(1) (C1), (C2) hold; N against (T/4)((3xi-8)^2+T): largest difference',mp.nstr(max(abs(N(mp.mpf(x),mp.mpf(y),T,3)-mp.mpf(y)/4*((3*mp.mpf(x)-8)**2+y)) for x in (2.5,3,7.5) for y in (.3,2,9)),3))
# (2)
EX=[(a,b,c,float(x)) for a,b,c,x in T]
def quad(d,ls,taus,ht=1/24,tmax=14.,ha=.14,amax=9.,ng=44):
    g,wg=roots_gegenbauer(ng,(d-2)/2); t=np.arange(0,int(tmax/ht)+1)*ht; al=np.arange(-int(amax/ha),int(amax/ha)+1)*ha; sh,ch=np.sinh(al),np.cosh(al); k=np.zeros((len(t),ng))
    for i,ti in enumerate(t):
        a=math.exp(ti/2)*sh; b=math.exp(-ti/2)*sh; P=(math.exp(ti)+a*a)[:,None]; Q=(math.exp(-ti)+b*b)[None,:]; D2=(a[:,None]-b[None,:])**2; w=ch[:,None]*ch[None,:]*ha*ha      # da db=cosh cosh d alpha d beta
        for j in range(ng):
            R=2*math.cosh(ti)-2*g[j]+D2; k[i,j]=(w*sum(x*P**p*Q**q*R**r for p,q,r,x in EX)).sum()
    S=2*math.pi**((d-1)/2)/math.exp(gammaln((d-1)/2)); wt=np.full(len(t),2*ht); wt[0]=ht; out={}
    for l in ls:
        p0,p1=np.ones(ng),g.copy()
        for j in range(1,l): p0,p1=p1,((2*j+d-2)*g*p1-j*p0)/(j+d-2)
        pl=p0 if l==0 else p1; lam=S*(k@(wg*pl))
        for tau in taus: out[(l,tau)]=float((wt*lam*np.cos(tau*t)).sum()/(2*math.pi))
    return out
def series(d,l,tau,M=4000,KK=20000):
    eta=tau/2; Tv=eta*eta; k=np.arange(KK); ck=np.exp(gammaln(k+.5)-gammaln(.5)-gammaln(k+1)); NN=lambda x:Tv/4*((3*x-8)**2+Tv); DD=lambda x:((x-1)**2+Tv)*((x-2)**2+Tv)*((x-3)**2+Tv); tot=0.
    for m in range(M):
        xi=(l+2*m+5)/2; F=(ck*NN(xi+k)/DD(xi+k)).sum() if m<400 else F*((xi-1)/xi)**3.5; tot+=math.exp(2*loggamma((l+4)/2+m+1j*eta).real-gammaln(m+1)-gammaln(l+m+d/2))*F
    return math.pi**(d/2)/2*tot
for d in (9,12):
    q=quad(d,(0,1,2,3),(1.,3.)); print(f'(2) order 5 -> 4, d={d}: quadrature/series-1:',{k:float('%.1e'%(v/series(d,*k)-1)) for k,v in q.items()},flush=True)
# (3)
mp.mp.dps=170; r=json.load(open(os.path.join(HERE,'..','anc','certificates.json')))['positive'][0]; Z=[(a,b,c,Fr(x)) for a,b,c,x in r['terms']]
CS=sorted({c for a,b,c,x in Z}); grow=max(abs(a-b)+c for a,b,c,x in Z); X=[(a,b,c,mp.mpf(x.numerator)/x.denominator) for a,b,c,x in Z]      # single terms grow like e^{grow |t|}, the sum is O(e^{-|t|}): 170 digits
def betas(ns,t,J=64):
    A={c:mp.mpf(0) for c in CS}; tot=[mp.mpf(0)]*len(ns)
    for a,b,c,x in X: A[c]+=x*mp.cosh((a-b)*t)
    for i in range(J//2):                                                                                             # z=2 gamma on |z|=9/10; the other half are complex conjugates
        z=mp.expjpi(mp.mpf(2*i+1)/J)*mp.mpf('.9'); base=2*mp.cosh(t)-z; v=sum(A[c]*base**c for c in CS)
        for j,n in enumerate(ns): tot[j]+=2*mp.re(v*z**(-n))
    return [x/J for x in tot]
CASES=((3,mp.mpf('.2')),(0,mp.mpf(1)),(3,mp.mpf(2)),(20,mp.mpf(3))); ns=[n for n,_ in CASES]; hh=mp.mpf(1)/8; q=[hh*x for x in betas(ns,mp.mpf(0))]
for i in range(1,int(40*8)):
    for j,x in enumerate(betas(ns,i*hh)): q[j]+=2*hh*x*mp.cos(CASES[j][1]*i*hh)
print(f'(3) order 15: single terms grow like exp({grow}|t|)')
for (n,tau),v in zip(CASES,q):
    eta=tau/2; xi=mp.mpf(n+15)/2; f=abs(mp.gamma(xi-11+1j*eta))**2*N(xi,eta**2,Z,11)/(2*mp.factorial(n)); print(f'(3) order 15, n={n}, tau={mp.nstr(tau,3)}: quadrature {mp.nstr(v,12)}, formula (4.5) {mp.nstr(f,12)}',flush=True)
