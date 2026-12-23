# Curated by Paata Ivanisvili
# Lemma 2, Lemma 5 and Lemma 6 of constructor_A.md, own programs.  Exact rational arithmetic except where "numerical" is written.
from fractions import Fraction as Fr
from math import factorial, isqrt, pi, gamma
import numpy as np, sympy as sp
from mpmath import mp, mpf, quad, cos, sin, gegenbauer, sqrt as msqrt
def poch(a,k):
    r=Fr(1)
    for i in range(k): r*=a+i
    return r
# --- multipliers from the recursion of the Legendre polynomials in dimension d (not from the closed form): (k+d-2) P_{k+1} = (2k+d-2) t P_k - k P_{k-1}
def legendre0(d,K):                       # P_k(0), P_k'(0), k <= K
    P=[Fr(1),Fr(0)]; Q=[Fr(0),Fr(1)]
    for k in range(1,K): P.append(-Fr(k)*P[k-1]/(k+d-2)); Q.append((Fr(2*k+d-2)*P[k]-k*Q[k-1])/(k+d-2))
    return P,Q
def coeffs(m,j):                          # coefficients of C_j^{(m/2)} in s by the recursion j C_j = 2(j+L-1) s C_{j-1} - (j+2L-2) C_{j-2}
    L=Fr(m,2); a=[Fr(1)]; b=[Fr(0),2*L]
    if j==0: return a
    for k in range(2,j+1):
        c=[Fr(0)]*(k+1)
        for i,x in enumerate(b): c[i+1]+=2*(k+L-1)*x/k
        for i,x in enumerate(a): c[i]-=(k+2*L-2)*x/k
        a,b=b,c
    return b
def mom(m,k): return poch(Fr(1,2),k)/poch(Fr(m,2)+1,k)      # mean value of s^{2k} for the weight (1-s^2)^{(m-1)/2}
def ell(m,k): return poch(Fr(-m,2),k)/poch(Fr(1,2),k)
def norm2(m,c): return sum(c[i]*c[k]*mom(m,(i+k)//2) for i in range(len(c)) for k in range(len(c)) if (i+k)%2==0 and c[i] and c[k])
def up(x): D=10**15; return Fr(isqrt(int(x*D*D))+1,D)
mp.dps=30
for m in (1,2,4,8):
    d=3*m+2; n=d-1; J=41; P,Q=legendre0(d,3*J+3); L=Fr(m,2)
    # closed forms of (2.1)/(2.2), (E1), (E3) against the recursions
    ok=all(abs(P[k])==poch(Fr(1,2),k//2)/poch(Fr(n,2),k//2) for k in range(0,3*J,2)) and all(abs(Q[k])==Fr(k*(k+n-1),n)*poch(Fr(1,2),(k-1)//2)/poch(Fr(n+2,2),(k-1)//2) for k in range(1,3*J,2))
    e1=all(sum(x*ell(m,i//2) for i,x in enumerate(coeffs(m,2*i0)) if i%2==0)==(-1)**i0*poch(L,i0)/factorial(i0)*(poch(L+Fr(1,2),i0)/poch(Fr(1,2),i0))**2 for i0 in range(0,13))
    # Lemma 2, numerical: <f1,H_2i>/c_6i against l_m(H_2i), with c_k = int |t| P_k(t) dmu computed by quadrature
    def Pk(k,t):
        a,b=mpf(1),t
        if k==0: return a
        for q in range(1,k): a,b=b,((2*q+d-2)*t*b-q*a)/(q+d-2)
        return b
    ck=lambda k: 2*quad(lambda t:t*Pk(k,t)*(1-t*t)**(mpf(n-2)/2),[0,mpf(1)/2,1])
    f1=lambda i: quad(lambda x:cos(x/3-mp.pi/6)*sin(x)**m*gegenbauer(2*i,mpf(m)/2,cos(x)),[0,mp.pi/2,mp.pi])
    r0=f1(0)/ck(0); err=max(abs(f1(i)/ck(6*i)/r0/(mpf(sum(x*ell(m,q//2) for q,x in enumerate(coeffs(m,2*i)) if q%2==0).numerator)/mpf(sum(x*ell(m,q//2) for q,x in enumerate(coeffs(m,2*i)) if q%2==0).denominator))-1) for i in range(1,6))
    print('m=%d: closed forms of P_k(0), P_k\'(0): %s; (E1), i<=12: %s; Lemma 2 for i<=5, relative error %s'%(m,ok,e1,mp.nstr(err,2)),flush=True)
    lam=lambda j:Q[3*j]; c=lambda j:Fr(9*j*(j+m),n)-lam(j)**2
    G={}
    for j in range(1,J+1,2):
        co=coeffs(m,j); nr=norm2(m,co); G[j]={i:lam(j)**2/c(j)*co[i]**2/nr for i in range(1,min(j,m)+1,2)}; G[j]['tr']=(co,nr)
    if m==1:
        L5=[sum(co[i]*co[k]*Fr(1,i+k-1) for i in range(1,len(co),2) for k in range(1,len(co),2)) for co,_ in (G[j]['tr'] for j in range(1,30,2))]
        S=sum((2*j+1)*lam(j)**2/c(j) for j in range(1,J+1,2)); print('     Lemma 5 for j<=29:',all(x==1 for x in L5),'; trace up to j=%d: %.5f, tail <= %.5f, Theta_1 <= %.4f'%(J,float(S),32/27/(2*J),float(S)+32/27/(2*J)))
    elif m==2:
        S=sum(2*lam(j)**2*(j+1)**2/c(j) for j in range(1,J+1,2)); print('     trace up to j=%d: %.6f, tail <= %.1e'%(J,float(S),4.7/6/(J+1)**3))
    else:
        x=sp.symbols('x'); N={}; J0={4:21,8:41}[m]
        for i in range(1,m,2):
            # ratio g_{j+2,i}^2/g_{j,i}^2 without c_j (c_j increases), times ((j+2)/j)^3, as a rational function of j; must be < 1 for all real j >= J0
            jj=x+J0; lr=1
            for l in range(1,(n-3)//2+1): lr=lr*(3*jj+2*l)/(3*jj+6+2*l)
            cr=sp.Rational(m,2)+(jj+i)/2; cr=cr/((jj-i)/2+1); nr=(jj+2+sp.Rational(m,2))/(jj+sp.Rational(m,2))*(jj+1)*(jj+2)/((jj+m)*(jj+m+1))
            R=sp.together(1-(lr*cr)**2*nr*((jj+2)/jj)**3); num,den=sp.fraction(R); pn=sp.Poly(sp.expand(num),x); pd=sp.Poly(sp.expand(den),x)
            # the same ratio from the exact numbers
            j=J0-2; chk=G[J0].get(i)*c(J0)/(G[j].get(i)*c(j)); val=sp.nsimplify((((lr*cr)**2*nr).subs(x,-2))); same=(sp.Rational(chk.numerator,chk.denominator)==val)
            good=(pn.count_roots(0,sp.oo)==0 and pn.eval(0)*pd.eval(0)>0 and pd.count_roots(0,sp.oo)==0)
            s=sum(G[j][i] for j in range(1,J0+1,2) if j>=i); tail=Fr(J0,4)*G[J0][i]; N[i]=up(s+tail); print('     i=%d: N_i <= %.7f (tail %.1e), decrease of j^3 g^2 for j >= %d: %s, ratio formula: %s'%(i,float(N[i]),float(tail),J0,good,same))
        T=sum(abs(ell(m,(i+k)//2))*N[i]*N[k] for i in N for k in N if i+k<=m); T2=sum(abs(ell(m,(i+k)//2))*N[i]*N[k] for i in N for k in N); print('     Theta_%d <= %.5f (i+k<=m), %.5f (all pairs)'%(m,float(T),float(T2)))
    # best constant, numerical: largest eigenvalue of the matrix -l_m(g_j g_k)
    js=list(range(1,J+1,2)); 
    if m==1: M=np.array([[float(sum(a*b*Fr(1,p+q-1) for p,a in enumerate(G[j]['tr'][0]) if a for q,b in enumerate(G[k]['tr'][0]) if b))*float(lam(j)*lam(k))/np.sqrt(float(c(j)*c(k)*G[j]['tr'][1]*G[k]['tr'][1])) for k in js] for j in js])
    else: M=np.array([[-float(sum(G[j]['tr'][0][p]*G[k]['tr'][0][q]*ell(m,(p+q)//2) for p in range(1,min(j,m)+1,2) for q in range(1,min(k,m)+1,2) if p+q<=m))*float(lam(j)*lam(k))/np.sqrt(float(c(j)*c(k)*G[j]['tr'][1]*G[k]['tr'][1])) for k in js] for j in js])
    ev=np.linalg.eigvalsh((M+M.T)/2); print('     best constant (numerical, j<=%d): %.5f; first term %s = %.5f; smallest eigenvalue %.4f'%(J,ev[-1],Fr(m+2,3*m+4),(m+2)/(3*m+4),ev[0]),flush=True)
