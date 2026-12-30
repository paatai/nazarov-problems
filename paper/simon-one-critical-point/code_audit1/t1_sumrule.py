# Curated by Paata Ivanisvili
# Audit check 1: Lemma 2.3 (two-sided sum rule, with eigenvalues outside [-2,2]) and Lemma 2.6 (two-sided Geronimus relations).
import numpy as np
from numpy.polynomial import polynomial as P
def quadv(f,a,b,n=14):                  # composite Gauss-Legendre after a substitution that flattens end point singularities
    x,w=np.polynomial.legendre.leggauss(60); tot=0.0
    ed=np.linspace(0,1,n+1)
    for l,r in zip(ed[:-1],ed[1:]):
        s=l+(r-l)*(x+1)/2; u=s**4*(35-84*s+70*s**2-20*s**3); du=140*s**3*(1-s)**3
        tot+=np.sum(w*(r-l)/2*f(a+(b-a)*u)*(b-a)*du)
    return tot
rng=np.random.default_rng(12345)

def phi_poly(A):                       # A: coefficients, low order first
    # moments mu_j=(1/pi) int t^j sqrt(4-t^2) dt = 2*Catalan(j/2)
    from math import comb
    mu=lambda j: 0.0 if j%2 else 2.0*comb(j,j//2)/(j//2+1)
    d=len(A)-1
    cA=sum(A[j]*mu(j) for j in range(d+1))
    # (A(t)-A(z))/(t-z)=sum_j A_j sum_{i<j} t^i z^(j-1-i)
    q=np.zeros(max(d,1))
    for j in range(1,d+1):
        for i in range(j): q[j-1-i]+=A[j]*mu(i)
    dPhi=np.zeros(d+2); dPhi[1:]+=A; dPhi[:len(q)]-=q
    Phi=np.concatenate([[0],dPhi/np.arange(1,d+3)])
    return Phi,cA

def J_from_x(x,n0,R):                  # x: dict index->value ; sites -R..R
    N=2*R+1; J=np.zeros((N,N))
    p=lambda n:1+0.5*x.get(2*n,0.0)
    for i in range(N):
        n=i-R; J[i,i]=x.get(2*n+1,0.0)
        if i+1<N: J[i,i+1]=J[i+1,i]=p(n+1)
    return J
def polym(Phi,J):
    M=np.zeros_like(J)
    for c in Phi[::-1]: M=M@J+c*np.eye(len(J))
    return M
def local_side(x,A,R=60):
    Phi,cA=phi_poly(A)
    J=J_from_x(x,0,R); J0=J_from_x({},0,R)
    s=np.trace(polym(Phi,J)-polym(Phi,J0))
    logPi=sum(np.log(1+0.5*v) for k,v in x.items() if k%2==0)
    return s-cA*logPi
def a_poly(x):
    ks=[k for k,v in x.items() if v!=0]; nmin=min(ks)//2-3; nmax=max(ks)//2+3
    p=lambda n:1+0.5*x.get(2*n,0.0); q=lambda n:x.get(2*n+1,0.0)
    v={nmax+1:np.array([1.0]),nmax:np.array([1.0])}
    for n in range(nmax,nmin-1,-1):    # p_n v_{n-1}=(1+z^2-q_n z)v_n-p_{n+1}z^2 v_{n+1}
        v[n-1]=P.polysub(P.polymul([1,-q(n),1],v[n]),P.polymul([0,0,p(n+1)],v[n+1]))/p(n)
    return P.polysub(v[nmin-1],P.polymul([0,0,1],v[nmin]))   # (1-z^2) a(z)
def spec_side(x,A):
    c=a_poly(x)
    WA=lambda th:4*np.sin(th)**2*P.polyval(2*np.cos(th),A)
    f=lambda th: WA(th)*np.log(abs(P.polyval(np.exp(1j*th),c)/(1-np.exp(2j*th)))**2)
    I=quadv(f,0,np.pi,60)/np.pi  # int over T of dm, by symmetry
    cc=np.trim_zeros(np.where(abs(c)<1e-15,0,c),'b'); r=P.polyroots(cc)
    zs=[z.real for z in r if abs(z)<1-1e-9]
    im=max([abs(z.imag) for z in r if abs(z)<1-1e-9],default=0)
    tot=0
    for z in zs:
        E=z+1/z
        g=lambda t:P.polyval(t,A)*np.sqrt(t*t-4)
        tot+=abs(quadv(g,2*np.sign(E),E))
    return 0.5*I+tot,len(zs),im,sorted(z+1/z for z in zs)
weights={'1':[1.],'y^2':[0,0,1.],'(4-y^2)^2':P.polypow([4,0,-1],2),'(2-y)^2':P.polypow([2,-1],2),'(4-y^2)^4':P.polypow([4,0,-1],4),'(y(4-y^2))^2':P.polypow([0,4,0,-1],2)}
print("Lemma 2.3: weight, local side, spectral side, number of eigenvalues outside, max |Im z_i|")
for trial in range(3):
    size=[0.4,1.0,1.7][trial]
    x={k:float(v) for k,v in zip(range(-6,9),size*rng.uniform(-1,1,15))}
    # eigenvalues of a large section, for comparison with zeros of a
    ev=np.linalg.eigvalsh(J_from_x(x,0,400)); out=[round(e,8) for e in ev if abs(e)>2+1e-6]
    for name,A in weights.items():
        l=local_side(x,np.array(A,float)); s,k,im,E=spec_side(x,np.array(A,float))
        print(f"  size {size}: {name:14s} {l: .12f} {s: .12f}  {k}  {im:.1e}")
    print("   eigenvalues from section:",out,"; from zeros of a:",[round(e,8) for e in E])

print("Lemma 2.6: H_A(Gamma(alpha)) against H_{W_A}(alpha)/2, and spectrum of J_x")
def gamma(al):
    a=lambda n:al.get(n,0.0); ks=list(al); x={}
    for n in range(min(ks)//2-3,max(ks)//2+4):
        p=np.sqrt((1-a(2*n-3))*(1-a(2*n-2)**2)*(1+a(2*n-1))); q=(1-a(2*n-1))*a(2*n)-(1+a(2*n-1))*a(2*n-2)
        x[2*n]=2*(p-1); x[2*n+1]=q
    return x
def a_circle(al,z):
    B,Ac=0*z,0*z+1
    for n in sorted(al,reverse=True):
        r=1/np.sqrt(1-al[n]**2); B,Ac=r*(z*B+al[n]*Ac),r*(al[n]*z*B+Ac)
    return Ac
for size in [0.3,0.7,0.95]:
    al={k:float(v) for k,v in zip(range(-4,7),size*rng.uniform(-1,1,11))}
    x=gamma(al); c=a_poly(x)
    th=np.linspace(0.1,3.0,7); z=np.exp(1j*th)
    err=max(abs(P.polyval(z,c)/(1-z*z)-a_circle(al,z)))
    ev=np.linalg.eigvalsh(J_from_x(x,0,400))
    print(f"  size {size}: max|a_x-a| = {err:.2e}; section spectrum in [{ev[0]:.8f},{ev[-1]:.8f}]")
    for name in ['1','(4-y^2)^2','(y(4-y^2))^2']:
        A=np.array(weights[name],float)
        h=quadv(lambda t:4*np.sin(t)**2*P.polyval(2*np.cos(t),A)*np.log(abs(a_circle(al,np.exp(1j*t)))**2),0,np.pi,60)/np.pi
        print(f"     {name:14s} H_A(Gamma)={local_side(x,A): .12f}   H_W/2={h/2: .12f}")
