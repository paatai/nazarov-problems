"""Test of Theorems 1 and 2 with long finite sections, without Theorem 6 and without the Jacobi side.
L_N := (1/pi) int_{-pi}^{pi} W_A log(2 sin^2/w_N) dtheta, w_N the density for (alpha_0,...,alpha_{N-1},0,0,...).
(a) L_N by quadrature of log|Phi*_N|^2 on 16 N points (N = 512, 2048) and (b) by traces of powers of the N x N cut-off CMV matrix (Phi_N(z) = det(z - C_N)): must agree.
(b) is then used for N up to 2^21, for alpha and for the corrected sequence.  D_N = L_N - (sum over the blocks of the energy per period of the frozen periodic matrix, computed
from its exact discriminant): must converge.  Growth of L_N(alpha) - L_N(alpha'): predicted from the third-order gap alone in the last column."""
import numpy as np, scipy.sparse as sp, sys
from numpy.polynomial import polynomial as Pl
def Wcoef(A):                                             # Fourier coefficients of W_A(theta) = A(2cos) sin^2
    M=64; th=2*np.pi*np.arange(M)/M; W=A(2*np.cos(th))*np.sin(th)**2; return np.fft.fft(W).real/M
def cmv(al):
    N=len(al); r=np.sqrt(1-al**2); L=sp.lil_matrix((1,1)); n=np.arange(N+1); a=np.append(al,0.); rr=np.append(r,1.)
    def blk(st):                                          # direct sum of Theta_j, j = st, st+2, ... on coordinates (j,j+1)
        d=np.ones(N+1); o=np.zeros(N); j=np.arange(st,N,2); d[j]=a[j]; d[j+1]=-a[j]; o[j]=rr[j]; return sp.diags([o,d,o],[-1,0,1],format='csr')
    return (blk(0)@blk(1))[:N,:N]
# coordinates: L = Theta_0 + Theta_2 + ... on (0,1),(2,3),...; M = 1 + Theta_1 + Theta_3 + ... on 0,(1,2),(3,4),...
def LN(al,w,D):
    C=cmv(al).tocsr(); C2=(C@C).tocsr(); C3=(C2@C).tocsr(); C4=(C2@C2).tocsr(); tr=lambda X,Y:X.multiply(Y.T.tocsr()).sum()
    T=[0,C.diagonal().sum(),C2.diagonal().sum(),C3.diagonal().sum(),C4.diagonal().sum(),tr(C4,C),tr(C4,C2),tr(C4,C3),tr(C4,C4)]
    return -2*(w[0]*np.log1p(-al**2).sum()+2*sum(w[m]*T[m]/m for m in range(1,D+1)))
def LNquad(al,A):
    N=len(al); M=16*N; z=np.exp(2j*np.pi*(np.arange(M)+.5)/M); f=np.ones(M,complex); g=np.ones(M,complex); s=0.
    for a in al:
        f,g=z*f-a*g,g-a*z*f
    W=A(2*z.real)*z.imag**2; return -2*(np.log1p(-al**2).sum()*W.mean()-(W*2*np.log(np.abs(g))).mean())
G,GW=np.polynomial.legendre.leggauss(60)
def energy(a,A):                                          # F_N of the periodic matrix: int over [-2,2] minus spectrum of arccosh(|Delta|/2) A sqrt(4-x^2)/pi
    P=len(a); N=P//2; X=lambda i:a[i%P]; p2=np.array([(1-X(2*m-3))*(1-X(2*m-2)**2)*(1+X(2*m-1)) for m in range(N)]); q=np.array([(1-X(2*m-1))*X(2*m)-(1+X(2*m-1))*X(2*m-2) for m in range(N)]); Pi=np.sqrt(p2.prod()); p=np.sqrt(p2)
    def ev(s):
        M=np.diag(q)
        for m in range(1,N): M[m-1,m]+=p[m]; M[m,m-1]+=p[m]
        M[N-1,0]+=s*p[0]; M[0,N-1]+=s*p[0]; return np.sort(np.linalg.eigvalsh(M))[::-1]
    e0,e1=ev(1),ev(-1); I=[((e0 if l%2==0 else e1)[l],(e0 if l%2==0 else e1)[l-1]) for l in range(1,N)]; tot=0
    zer=np.concatenate([e0,e1])
    top=e0[0]; bot=(e0 if N%2==0 else e1)[-1]
    def integ(lo,hi):                                     # x = mid + half*sin; |Delta^2-4| = prod |x-zeros| / Pi^2
        if hi-lo<1e-15: return 0.
        ph=G*np.pi/2; x=(lo+hi)/2+(hi-lo)/2*np.sin(ph); D=np.array([abs(np.prod(t-zer)) for t in x])/Pi**2; y=np.arcsinh(np.sqrt(D)/2)
        return (y*A(x)*np.sqrt(np.maximum(0,4-x*x))/np.pi*(hi-lo)/2*np.cos(ph)*GW).sum()*np.pi/2
    return sum(integ(*i) for i in I)+(integ(top,2.) if top<2 else 0)+(integ(-2.,bot) if bot>-2 else 0)
def blocksum(pat,P,Ns,A):
    ks=np.unique(np.round(np.geomspace(1,max(Ns)//P+1,160)).astype(int))-1; e=np.array([energy(pat(P*k),A) for k in ks]); K=np.arange(max(Ns)//P)
    ex=np.exp(np.interp(np.log(K+1.),np.log(ks+1.),np.log(e))); 
    from scipy.interpolate import CubicSpline
    ex=np.exp(CubicSpline(np.log(ks+1.),np.log(e))(np.log(K+1.))); c=np.concatenate([[0],np.cumsum(ex)]); return {N:c[N//P] for N in Ns}
def run(name,A,D,P,f,g,pf,pg,third,Ns):
    w=Wcoef(A); print("==",name); n=np.arange(max(Ns)); a1,a2=f(n),g(n)
    for N in (504,2016):
        print("   N=%d: quadrature %.9f %.9f | traces %.9f %.9f"%(N,LNquad(a1[:N],A),LNquad(a2[:N],A),LN(a1[:N],w,D),LN(a2[:N],w,D)),flush=True)
    s1=blocksum(pf,P,Ns,A); s2=blocksum(pg,P,Ns,A); th=np.concatenate([[0],np.cumsum(third(P*np.arange(max(Ns)//P)))]); base=None
    print("   %9s %11s %11s | %10s %10s | %12s %12s"%("N","L_N","L_N corr.","D_N","D_N corr.","difference","predicted"))
    for N in Ns:
        x,y=LN(a1[:N],w,D),LN(a2[:N],w,D); base=base if base is not None else (x-y,th[N//P]); print("   %9d %11.5f %11.5f | %10.5f %10.5f | %12.5f %12.5f"%(N,x,y,x-s1[N],y-s2[N],x-y-base[0],th[N//P]-base[1]),flush=True)
if __name__=="__main__":
    J=np.arange(8); c0=.25; Ns=[8*2**j for j in range(7,19)]
    A=lambda x:(x-2**.5)**6
    for s in (1/6,.14):
        c=lambda n:c0*(n+1.)**-s
        run("Theorem 1, A=(x-sqrt2)^6, s=%.4f"%s,A,8,8,lambda n:2*c(n)*np.cos(np.pi*n/4),lambda n:2*c(n)*np.cos(np.pi*n/4)-c(n)**3*np.cos(3*np.pi*n/4),
            lambda n:2*c(n)*np.cos(np.pi*J/4),lambda n:2*c(n)*np.cos(np.pi*J/4)-c(n)**3*np.cos(3*np.pi*J/4),lambda n:4*A(-2**.5)*8*c(n)**6/8,Ns)
    J6=np.arange(6); Ns=[6*2**j for j in range(7,19)]; B=lambda x:(2-x)**2*(x-1)**4; b=lambda n:.2*(n+1.)**-.13; c=lambda n:.2*(n+1.)**-.17
    run("Theorem 2, A=(2-x)^2(x-1)^4, s0=0.13, s1=0.17, b0=c0=0.2",B,8,6,lambda n:b(n)+2*c(n)*np.cos(np.pi*n/3),lambda n:b(n)+2*c(n)*np.cos(np.pi*n/3)-4*b(n)*c(n)**2*np.cos(2*np.pi*n/3),
        lambda n:b(n)+2*c(n)*np.cos(np.pi*J6/3),lambda n:b(n)+2*c(n)*np.cos(np.pi*J6/3)-4*b(n)*c(n)**2*np.cos(2*np.pi*J6/3),lambda n:3*B(-1)*192*b(n)**2*c(n)**4/8,Ns)
