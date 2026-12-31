# Curated by Paata Ivanisvili
# n! m_n(tau): (i) Phi from the monomials of B, (ii) formula (3.1) of the text, (iii) direct quadrature of the kernel itself.
import mpmath as mp, random
from phi import *
mp.mp.dps=60
beta=load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','code_P15','form15.json'))
B=V(L_of(beta,16)); F=assemble(B)
deg=lambda G:max(i+2*j for i,j in G)
print('Curated by Paata Ivanisvili'); print('weighted degrees (X weight 1, e weight 2) of A, C, B1, B2:',[deg(F[k]) for k in ('A','C','B1','B2')])
def nm_phi(n,tau):
    eta=mp.mpf(tau)/2; X=mp.mpf(n-5)/2; w=mp.mpc(X,eta); g=mp.gamma(w+.5)/mp.gamma(w); e=eta**2
    return tau*eta*abs(mp.gamma(w))**2*(ev(F['A'],X,e)+abs(g)**2*ev(F['C'],X,e)+(ev(F['B1'],X,e)*g.imag/eta+ev(F['B2'],X,e)*g.real)/mp.sqrt(mp.pi))
def nm_31(n,tau):
    eta=mp.mpf(tau)/2; x=mp.mpf(n-1)/2; s=mp.mpf(0)
    for k,u2,v2,b in beta:
        u=mp.mpf(u2)/2; v=mp.mpf(v2)/2; q=u+v-1
        for i in range(k+1):
            if 2*i<=n: s+=mp.mpf(b.numerator)/b.denominator*mp.binomial(k,i)*(-4)**(k-i)*mp.factorial(n)/mp.factorial(n-2*i)*(mp.gamma(mp.mpc(x-i+v,-eta))*mp.gamma(mp.mpc(x-i+u,eta))).imag*mp.rgamma(q)
    return tau*s
random.seed(5); worst=0
for _ in range(60):
    n=random.choice([0,1,2,3,4,5,6,9,17,40,101,1000]); tau=mp.mpf(10)**random.uniform(-1.5,2); a,b=nm_phi(n,tau),nm_31(n,tau); worst=max(worst,abs(a/b-1))
print('(i) against (3.1): largest relative difference in 60 random cases: %s'%mp.nstr(worst,3))
# (iii) samples of the kernel itself on (t_j, |C|=rho); precision grows with t because monomials are as large as e^{20 t}
def samples(Tm,h,M,rho):
    out=[]
    for j in range(int(Tm/h)+1):
        t0=j*h; mp.mp.dps=30+int(11*t0); t=mp.mpf(j)*mp.mpf(h.numerator)/h.denominator; E=mp.exp(t/2); byc={}
        for (a,b,c),x in B.items(): byc[c]=byc.get(c,0)+mp.mpf(x.numerator)/x.denominator*E**(a-b)
        T=2*mp.cosh(t); row=[]
        for m in range(M//2+1):
            Rr=mp.sqrt(T-rho*mp.expjpi(mp.mpf(2*m)/M)); row.append(mp.fsum(y*Rr**c for c,y in byc.items()))
        out.append(row)
    return out
from fractions import Fraction as Fr
Tm,h,M,rho=18,Fr(1,10),64,mp.mpf(6)/5
S=samples(Tm,h,M,rho); mp.mp.dps=30
def coef(row,n): return mp.fsum((1 if m in (0,M//2) else 2)*(row[m]*mp.expjpi(-mp.mpf(2*m*n)/M)).real for m in range(M//2+1))/M/rho**n
for n,tau in ((0,3),(1,1),(2,5),(3,2),(4,1),(5,4),(8,7),(12,3)):
    q=mp.fsum((1 if j==0 else 2)*coef(S[j],n)*mp.cos(tau*mp.mpf(j)/10) for j in range(len(S)))/10*mp.factorial(n); f=nm_phi(n,mp.mpf(tau))
    print('n=%d tau=%g: quadrature %s, formula %s, rel. diff. %s'%(n,tau,mp.nstr(q,12),mp.nstr(f,12),mp.nstr(abs(q/f-1),3)),flush=True)
