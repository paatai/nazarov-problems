# Corollary 8.4: real Verblunsky coefficients a_n, p_{n+1}^2 = (1-a_{n-1})(1+a_n), a_{-1}=-1, q=0.
import numpy as np
from common import *
A=[0,0,0,0,1.0]; rng=np.random.default_rng(4)
def pfrom(a):
    b=np.concatenate([[-1.0],a]); return np.sqrt((1-b[:-1])*(1+b[1:]))      # p_1,p_2,...
print('(1) transfer: Lambda_{x^4}(J) from the weight on the circle versus the coefficient side (finitely many a_n)')
for t in range(3):
    m=6; a=rng.uniform(-.6,.6,m)
    # Bernstein-Szego weight w = prod(1-a_j^2)/|phi_m^*|^2 (monic Szego recursion)
    N=4096; th=(np.arange(N)+.5)*2*pi/N; z=np.exp(1j*th); P=np.ones(N,complex); Ps=np.ones(N,complex)
    for x in a: P,Ps=z*P-x*Ps,Ps-x*z*P
    w=np.prod(1-a*a)/np.abs(Ps)**2
    # (1/2pi) int_0^pi log(2 sin^2 phi / w(2 phi)) 8 (1+cos 2phi)^2 (1-cos 2phi) dphi
    M=200000; ph=(np.arange(M)+.5)*pi/M; zz=np.exp(2j*ph); P=np.ones(M,complex); Ps=np.ones(M,complex)
    for x in a: P,Ps=zz*P-x*Ps,Ps-x*zz*P
    w=np.prod(1-a*a)/np.abs(Ps)**2; c=np.cos(2*ph)
    Lam=np.sum(np.log(2*np.sin(ph)**2/w)*8*(1+c)**2*(1-c))*(pi/M)/(2*pi)
    aa=np.concatenate([a,np.zeros(60)]); p=pfrom(aa); pp=np.concatenate([[1.0],p]); H=H_partial(A,pp,np.zeros(len(pp)))[-1]
    print(f'    circle {Lam:.9f}   coefficients {H:.9f}   sum of weight {np.mean(w):.6f}')
print('(2) slopes of the local density for a_n = .3 n^-g1 and a_n = .3 (-1)^n n^-g2 (predicted -4 g1 and -6 g2)')
n=np.arange(1,300001,dtype=float); sg=np.where(np.arange(1,300001)%2==0,1.,-1.)
def slope(e,n1,n2,w=300): return np.log(np.mean(e[n2-w:n2+w])/np.mean(e[n1-w:n1+w]))/np.log(n2/n1)
for lab,a,pred in ((' a=-.3 n^-.24',-.3*n**-.24,-.96),(' a= .3 n^-.24 (not summable: a_n must stay <1)',.3*n**-.24,-.96),(' a=.3(-1)^n n^-.15',.3*sg*n**-.15,-.9),(' a=.2(-1)^n n^-.17-.2 n^-.3',.2*sg*n**-.17-.2*n**-.3,-1.02)):
    p=np.concatenate([[1.0],pfrom(a)]); e=np.diff(np.concatenate([[0.],H_partial(A,p,0*p)])); print(f'   {lab}: slope {slope(e,5000,200000):.4f}  predicted {pred}')
print('(3) summation by parts identity: sum kappa s^2 = -(1/3) sum s kappa (e_n-e_{n-1}) for finitely supported s')
s=np.zeros(60); s[10:50]=rng.normal(size=40); e=np.roll(s,-1)-s; k=np.roll(s,-1)-np.roll(s,1)
print('   ',np.sum(k*s*s),-np.sum(s*k*(e-np.roll(e,1)))/3)
print('(4) identity for lambda and gamma_n: residual of kappa_n(1+h+s/2) - s_n^2 - (s_{n+1}+s_{n-1})e_n/2 - [lambda_n+2lambda_{n+1}+lambda_{n+2}+lambda_{n+1}^2], divided by |h|s^2+|h|^3+h^4+s^4')
for eps in (.1,.03,.01):
    a=eps*rng.uniform(-1,1,2000); f=np.arctanh(a); g=np.log(np.cosh(f)); lam=np.zeros(len(a)+1)
    lam[2:]=f[1:]-f[:-1]-g[1:]-g[:-1]                                    # lam[n+1]
    N=np.arange(3,len(a)-2); sig=lambda j: f[j]+f[j-1]; h=(f[N]-f[N-1])/2; kap=sig(N+1)-sig(N-1); en=sig(N+1)-sig(N)
    res=kap*(1+h+sig(N-1)/2)-sig(N)**2-(sig(N+1)+sig(N-1))*en/2-(lam[N]+2*lam[N+1]+lam[N+2]+lam[N+1]**2)
    den=np.abs(h)*sig(N)**2+np.abs(h)**3+h**4+sig(N)**4+sig(N+1)**4+sig(N-1)**4
    print(f'    eps={eps}: max ratio {np.max(np.abs(res)/den):.3f}')
