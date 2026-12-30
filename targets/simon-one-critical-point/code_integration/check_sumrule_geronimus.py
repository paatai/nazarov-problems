# Curated by Paata Ivanisvili
# Integrator's check of Lemma 2.3 (two-sided sum rule) and Lemma 2.5 (Geronimus relations) of paper/simon-one-critical-point; double precision.
import numpy as np, math
rng=np.random.default_rng(5)
def mom(n):
    if n%2: return 0.0
    k=n//2; return 2*math.comb(2*k,k)/(k+1)
def Phi_c(A):
    d=len(A)-1; P=np.zeros(d+2)
    for n,a in enumerate(A):
        P[n+1]+=a
        for i in range(n): P[i]-=a*mom(n-1-i)
    return np.concatenate([[0],P/np.arange(1,d+3)]), sum(a*mom(n) for n,a in enumerate(A))
def HA(p,q,A):
    Phi,cA=Phi_c(A); deg=len(Phi)-1; pad=2*deg+3
    lo=min(list(p)+list(q))-pad; hi=max(list(p)+list(q))+pad; n=hi-lo+1
    J=np.zeros((n,n)); J0=np.zeros((n,n))
    for i in range(n):
        J[i,i]=q.get(lo+i,0)
        if i+1<n: J[i,i+1]=J[i+1,i]=p.get(lo+i+1,1.0); J0[i,i+1]=J0[i+1,i]=1
    T=0; A1=np.eye(n); A2=np.eye(n)
    for k in range(1,deg+1):
        A1=A1@J; A2=A2@J0; T+=Phi[k]*np.sum((np.diag(A1)-np.diag(A2))[deg:n-deg])
    big=np.zeros((400,400))
    off=200-lo
    for i in range(400):
        s=i-200
        big[i,i]=q.get(s,0)
        if i+1<400: big[i,i+1]=big[i+1,i]=p.get(s+1,1.0)
    ev=np.linalg.eigvalsh(big)
    return T-cA*sum(math.log(v) for v in p.values()), ev[np.abs(ev)>2+1e-6]
def aof(p,q,z):
    lo=min(list(p)+list(q))-2; hi=max(list(p)+list(q))+2; E=z+1/z
    un1=z**(hi+1); un=z**hi; n=hi
    while n>lo-2:
        um=((E-q.get(n,0))*un-p.get(n+1,1.0)*un1)/p.get(n,1.0); un1,un=un,um; n-=1
    # un=a z^n+b z^-n ; un1 at n+1
    det=z**n*z**(-n-1)-z**(-n)*z**(n+1)
    return (un*z**(-n-1)-un1*z**(-n))/det
xg,wg=np.polynomial.legendre.leggauss(400)
def spectral(p,q,A,ev):
    ph=(xg+1)*math.pi/2; w=wg*math.pi/2
    a=np.abs(aof(p,q,np.exp(1j*ph)))**2
    WA=4*np.sin(ph)**2*np.polynomial.polynomial.polyval(2*np.cos(ph),A)
    I=np.sum(w*WA*np.log(a))/(2*math.pi); S=0
    for E in ev:
        s=1 if E>0 else -1; L=abs(E)-2
        r=(xg+1)/2   # y=2s+s*L*r^2
        y=s*(2+L*r*r); S+=np.sum(wg/2*2*r*L*np.polynomial.polynomial.polyval(y,A)*np.sqrt(y*y-4))
    return I+S
P2=np.array([4,0,-1.0]); A2=np.convolve(P2,P2); A3=np.convolve([0,0,1.0],A2); A4=np.convolve(np.array([2,-1.0]),np.array([2,-1.0]))
for name,A in (("(4-y^2)^2",A2),("y^2(4-y^2)^2",A3),("(2-y)^2",A4),("1",np.array([1.0]))):
    for rep in range(2):
        p={n:1+rng.integers(-30,60)/100 for n in range(0,5)}; q={n:rng.integers(-90,90)/100 for n in range(0,5)}
        H,ev=HA(p,q,A); print(f"{name:14s} coefficient side {H:.10f}  spectral side {spectral(p,q,A,ev):.10f}  eigenvalues outside {np.round(ev,4)}")
al={n:rng.integers(-70,70)/100 for n in range(0,7)}; g=lambda n: al.get(n,0.0)
p={n:math.sqrt((1-g(2*n-3))*(1-g(2*n-2)**2)*(1+g(2*n-1))) for n in range(-1,7)}
q={n:(1-g(2*n-1))*g(2*n)-(1+g(2*n-1))*g(2*n-2) for n in range(-1,7)}
for ph in (0.3,1.1,2.5):
    z=np.exp(1j*ph); b,a=0j,1+0j
    for n in range(6,-1,-1):
        r=1/math.sqrt(1-g(n)**2); b,a=r*(z*b+g(n)*a), r*(g(n)*z*b+a)
    print("Geronimus: phi",ph,"a_alpha",np.round(a,12),"a_x",np.round(aof(p,q,z),12))
H,ev=HA(p,q,A2); print("H_A(Gamma(alpha)) =",H,"eigenvalues outside:",ev)
ph=np.linspace(0,2*np.pi,4001)[:-1]; z=np.exp(1j*ph); b,a=0*z,1+0*z
for n in range(6,-1,-1):
    r=1/math.sqrt(1-g(n)**2); b,a=r*(z*b+g(n)*a), r*(g(n)*z*b+a)
WA=4*np.sin(ph)**2*np.polynomial.polynomial.polyval(2*np.cos(ph),A2)
print("half of H_{W_A}(alpha) =",0.5*np.mean(WA*np.log(np.abs(a)**2)))
