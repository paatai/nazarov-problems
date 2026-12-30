# Curated by Paata Ivanisvili
# Second paper audit N149 (paper III): independent check of Lemma 2.3 (two-sided sum rule), Lemma 2.6
# (Geronimus relations) and Lemma 2.1 (local terms on the circle).  Own code, no file of the project used.
import numpy as np
from scipy.linalg import eigh_tridiagonal
from numpy.polynomial import polynomial as P
rng=np.random.default_rng(7)

def semicircle_moment(k):            # (1/pi) int t^k sqrt(4-t^2) dt = 2*Catalan(k/2)
    if k%2: return 0.0
    from math import comb
    n=k//2
    return 2.0*comb(2*n,n)/(n+1)

def Phi_and_c(A):                     # A = coefficients, low degree first
    n=len(A)-1
    # (A(t)-A(z))/(t-z) = sum_k a_k sum_{i=0}^{k-1} t^i z^{k-1-i}
    dphi=np.zeros(n+2)
    dphi[1:n+2]+=A
    for k in range(1,n+1):
        for i in range(k):
            dphi[k-1-i]-=A[k]*semicircle_moment(i)
    phi=P.polyint(dphi); phi[0]=0.0
    c=sum(A[k]*semicircle_moment(k) for k in range(n+1))
    return phi,c

def H_trace(p,q,A):                   # p,q dictionaries on Z, trace side, big finite section
    phi,c=Phi_and_c(A)
    L=len(phi)
    lo=min(list(p)+list(q)); hi=max(list(p)+list(q))
    N0=lo-L-3; N1=hi+L+3
    n=N1-N0+1
    d=np.array([q.get(i,0.0) for i in range(N0,N1+1)])
    o=np.array([p.get(i,1.0) for i in range(N0+1,N1+1)])   # entry (i-1,i) is p_i
    J=np.diag(d)+np.diag(o,1)+np.diag(o,-1)
    J0=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
    def ev(M):
        R=np.zeros_like(M)
        for co in phi[::-1]: R=R@M+co*np.eye(n)
        return R
    D=np.diag(ev(J)-ev(J0))
    keep=slice(L//2+1,n-L//2-1)       # diagonal entries that do not see the boundary
    return D[keep].sum()-c*sum(np.log(v) for v in p.values())

def ab_line(p,q,z):                   # u_n=z^n at +infinity; returns a,b at the left end
    lo=min(list(p)+list(q))-2; hi=max(list(p)+list(q))+2
    E=z+1/z
    u1=z**(hi+1); u0=z**hi            # u_{hi+1}, u_{hi}
    for n in range(hi,lo,-1):         # p_n u_{n-1} = (E-q_n)u_n - p_{n+1}u_{n+1}
        um=((E-q.get(n,0.0))*u0-p.get(n+1,1.0)*u1)/p.get(n,1.0)
        u1,u0=u0,um
    n=lo                              # u0=u_n, u1=u_{n+1}
    D=1/z-z                           # determinant of [[z^n,z^-n],[z^(n+1),z^(-n-1)]]
    return (u0*z**(-n-1)-u1*z**(-n))/D,(u1*z**n-u0*z**(n+1))/D

def H_spec(p,q,A,m=6001):
    from numpy.polynomial.legendre import leggauss
    # integral over (0,pi) with log singularities at the ends: substitution phi=pi*(3s^2-2s^3)
    s,w=leggauss(1200); s=(s+1)/2; w=w/2
    ph=np.pi*(3*s**2-2*s**3); jac=np.pi*6*s*(1-s)
    val=0.0
    for f,ww in zip(ph,w*jac):
        a,b=ab_line(p,q,np.exp(1j*f))
        val+=ww*4*np.sin(f)**2*P.polyval(2*np.cos(f),A)*np.log(abs(a)**2)
    val/=2*np.pi                      # = (1/2) int_T W_A log|a|^2 dm
    # eigenvalues outside [-2,2]
    lo=min(list(p)+list(q)); hi=max(list(p)+list(q)); K=900
    d=np.array([q.get(i,0.0) for i in range(lo-K,hi+K+1)]); o=np.array([p.get(i,1.0) for i in range(lo-K+1,hi+K+1)])
    ev=np.concatenate([eigh_tridiagonal(d,o,eigvals_only=True,select='v',select_range=r) for r in ((-20,-2-1e-7),(2+1e-7,20))])
    out=list(ev)
    gx,gw=leggauss(80)
    for e in out:                     # F_A(e), substitution t=2+r^2 (|t|)
        R=np.sqrt(abs(e)-2); r=(gx+1)*R/2; wr=gw*R/2
        t=np.sign(e)*(2+r**2)
        val+=np.sum(wr*2*r*P.polyval(t,A)*np.sqrt(t**2-4))
    return val,out

weights={'1':[1.0],'(4-y^2)^2':P.polypow([4,0,-1],2),'(4-y^2)^4':P.polypow([4,0,-1],4),
         '(2-y)^6 (y+3)^2 >0 at -2':P.polymul(P.polypow([2,-1],6),P.polypow([3,1],2)),
         '(y(4-y^2))^4':P.polypow([0,4,0,-1],4)}
print('Lemma 2.3: trace side / spectral side / number of eigenvalues outside [-2,2]')
for trial in range(3):
    n=5+trial
    p={i:1+0.5*rng.uniform(-0.9,0.9) for i in range(n)}
    q={i:rng.uniform(-0.9,0.9) for i in range(n)}
    for name,A in weights.items():
        A=np.array(A,float)
        h1=H_trace(p,q,A); h2,out=H_spec(p,q,A)
        print(f'  trial {trial} A={name:26s} {h1: .10f} {h2: .10f}  {len(out)}  rel.err {abs(h1-h2)/abs(h1):.1e}')

print('Lemma 2.6: |a_x| = |a| pointwise, H_A(Gamma(alpha)) = (1/2) H_W(alpha), and the local terms of Lemma 2.1')
def gamma(al):
    g=lambda n: al.get(n,0.0)
    lo=min(al)-3; hi=max(al)+4
    p={};q={}
    for n in range(lo//2-2,hi//2+3):
        p[n]=np.sqrt((1-g(2*n-3))*(1-g(2*n-2)**2)*(1+g(2*n-1)))
        q[n]=(1-g(2*n-1))*g(2*n)-(1+g(2*n-1))*g(2*n-2)
    return p,q
def ab_circle(al,z):
    v=np.array([0,1],complex)
    for n in range(max(al),min(al)-1,-1):
        a=al.get(n,0.0); M=np.array([[z,a],[np.conj(a)*z,1]])/np.sqrt(1-abs(a)**2)
        v=M@v
    return v[1],v[0]
def H_circle_int(al,W,m=4096):
    th=2*np.pi*np.arange(m)/m
    return np.mean([W(t)*np.log(abs(ab_circle(al,np.exp(1j*t))[0])**2) for t in th])
def H_circle_local(al,Wj):            # Wj: dictionary of Fourier coefficients; local terms h of Lemma 2.1
    L=max(Wj); lo,hi=min(al),max(al)
    tot=0.0
    f=np.zeros(L+1,complex)           # Taylor coefficients of f_{n+1}
    for n in range(hi,lo-1,-1):
        a=al.get(n,0.0)
        g=np.zeros(L+1,complex); g[1:]=np.conj(a)*f[:-1]      # conj(a) z f_{n+1}
        # log(1+g)
        lg=np.zeros(L+1,complex); pw=np.zeros(L+1,complex); pw[0]=1
        for k in range(1,L+1):
            pw=np.convolve(pw,g)[:L+1]; lg+=(-1)**(k+1)*pw/k
        tot+=-Wj[0].real*np.log(1-abs(a)**2)+2*sum((Wj[-j]*lg[j]) for j in range(1,L+1)).real
        num=np.zeros(L+1,complex); num[0]=a; num[1:]+=f[:-1]
        den=g.copy(); den[0]+=1
        inv=np.zeros(L+1,complex); inv[0]=1
        for k in range(1,L+1): inv[k]=-np.dot(den[1:k+1],inv[k-1::-1][:k])
        f=np.convolve(num,inv)[:L+1]
    return tot
for trial in range(3):
    al={i:rng.uniform(-0.85,0.85) for i in range(-2,6)}
    p,q=gamma(al)
    err=max(abs(abs(ab_line(p,q,np.exp(1j*t))[0])-abs(ab_circle(al,np.exp(1j*t))[0])) for t in np.linspace(0.1,3.0,30))
    err2=max(abs(ab_line(p,q,np.exp(1j*t))[0]-ab_circle(al,np.exp(1j*t))[0]) for t in np.linspace(0.1,3.0,30))
    for name in ('(4-y^2)^2','(y(4-y^2))^4'):
        A=np.array(weights[name],float)
        W=lambda t: 4*np.sin(t)**2*P.polyval(2*np.cos(t),A)
        h1=H_trace(p,q,A); h2=0.5*H_circle_int(al,W)
        print(f'  trial {trial} max||a_x|-|a||={err:.1e} max|a_x-a|={err2:.1e}  A={name:14s} H_A(Gamma)={h1:.10f}  H_W/2={h2:.10f}')
for trial in range(2):
    al={i:0.8*np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform()) for i in range(0,7)}
    W=lambda t: (1-np.cos(2*(t-0.4)))**3
    m=64; th=2*np.pi*np.arange(m)/m; c=np.fft.fft([W(t) for t in th])/m
    Wj={j:c[j%m] for j in range(-6,7)}
    print(f'  Lemma 2.1, complex alpha, trial {trial}: integral {H_circle_int(al,W):.12f}  local terms {H_circle_local(al,Wj):.12f}')
