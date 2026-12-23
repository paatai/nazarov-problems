"""Test of Theorems 1 and 2 with long finite sections, without Theorem 6 and without the Jacobi side.
L_N := -(1/pi) int_{-pi}^{pi} W log w_N dtheta, where w_N is the density for the Verblunsky coefficients (alpha_0,...,alpha_{N-1},0,0,...).
log w_N = sum log(1-|alpha_n|^2) + 2 Re sum_m e^{im theta} conj(Tr C_N^m)/m, C_N the N x N cut-off CMV matrix (Phi_N(z) = det(z-C_N)); for a trigonometric polynomial W the sum
is finite, and the traces are sums of local terms.  (a) L_N by quadrature of log|Phi*_N|^2 (8N points) must agree with (b) the trace formula.
S_N: partial sums of the local terms (no cut-off at N).  D_N = S_N - (energies per period of the frozen periodic problem, computed exactly from its discriminant): must converge
if the reduction to local periodic matrices is right; the error of a slowly varying amplitude c_n = c0 n^{-s} is a function of c_N^2, so 'extr.' removes the powers N^{-2s}, N^{-4s}.
'incr.diff.': increment of L_N(alpha) - L_N(corrected) from N/2 to N; 'predicted': the same from the leading term of the third-order gap alone.
Third and fourth run: critical points 0, pi/2 with multiplicities 3, 3 and 3, 2 (complex coefficients), weights (1-cos)^3 (1-sin)^3 and (1-cos)^3 (1-sin)^2."""
import numpy as np, scipy.sparse as sp
from scipy.interpolate import CubicSpline
def four(W,D):
    M=256; th=2*np.pi*np.arange(M)/M; return [np.mean(W(th)*np.exp(1j*m*th)) for m in range(D+1)]
def cmv(al):
    N=len(al); a=np.append(al,0.); r=np.sqrt(1-np.abs(a)**2)
    def blk(st):
        d=np.ones(N+1,dtype=a.dtype); o=np.zeros(N); j=np.arange(st,N,2); d[j]=np.conj(a[j]); d[j+1]=-a[j]; o[j]=r[j]; return sp.diags([o,d,o],[-1,0,1],format='csr')
    return (blk(0)@blk(1))[:N,:N].tocsr()
def local(al,w):                                          # local terms t_n with sum t_n = L_N if al has length N
    D=len(w)-1; C=cmv(al); C2=C@C; C3=C2@C; C4=C2@C2; dp=lambda X,Y: np.asarray(X.multiply(Y.T.tocsr()).sum(axis=1)).ravel()
    d=[None,C.diagonal(),C2.diagonal(),C3.diagonal(),C4.diagonal()]+[dp(C4,X) for X in (C,C2,C3,C4)][:max(0,D-4)]
    return -2*(w[0].real*np.log1p(-np.abs(al)**2)+2*sum((np.conj(d[m])*w[m]).real/m for m in range(1,D+1)))
def quad(al,W):
    N=len(al); M=8*N; th=2*np.pi*(np.arange(M)+.5)/M; z=np.exp(1j*th); f=np.ones(M,complex); g=np.ones(M,complex)
    for a in al: f,g=z*f-np.conj(a)*g,g-a*z*f
    return -2*np.mean(W(th)*(np.log1p(-np.abs(al)**2).sum()-2*np.log(np.abs(g))))
G,GW=np.polynomial.legendre.leggauss(60)
def energy(a,W):                                          # per period P (even) on the circle: -(1/pi) int W (-2 log|mu|) over the gaps, |mu| the larger multiplier; gap edges from the CMV Floquet matrices
    P=len(a); r=np.sqrt(1-np.abs(a)**2); ed=[]
    for s in (1,-1):
        L=np.zeros((P,P),complex); M=np.zeros((P,P),complex)
        for n in range(P):
            T=L if n%2==0 else M; j=(n+1)%P; x=s if j==0 else 1; T[n,n]+=np.conj(a[n]); T[j,j]-=a[n]; T[n,j]+=r[n]*x; T[j,n]+=r[n]*x
        ed.append(np.sort(np.mod(np.angle(np.linalg.eigvals(L@M)),2*np.pi)))
    al=np.sort(np.concatenate(ed)); h=np.exp(1j*al); tot=0.
    lab=sorted([(t,0) for t in ed[0]]+[(t,1) for t in ed[1]]); n=2*P; pr=np.prod(r)
    for i in range(n):                                    # neighbouring edges of the same family bound a gap
        (x,p),(y,q)=lab[i],lab[(i+1)%n]
        if p!=q: continue
        y=y+2*np.pi*(i==n-1); 
        if y-x<1e-13: continue
        ph=G*np.pi/2; t=(x+y)/2+(y-x)/2*np.sin(ph); Dm=np.array([abs(np.prod(np.exp(1j*u)-h)) for u in t])/pr**2   # |Delta^2-4|
        tot+=(W(t)*np.arcsinh(np.sqrt(Dm)/2)*(y-x)/2*np.cos(ph)*GW).sum()*np.pi/2*2/np.pi
    return tot
def extr(D,ex):                                           # D_N = D + sum c_i N^{-e_i} + ...: remove the terms with exponents ex (N doubles)
    D=np.array(D)
    for e in ex: q=2.**-e; D=(D[1:]-q*D[:-1])/(1-q)
    return D
def run(name,W,D,P,f,g,pf,pg,third,Ns,ex):
    w=four(W,D); Nm=max(Ns)+64; n=np.arange(Nm); print("==",name)
    for N in (504,2016):
        x=[f(n[:N]),g(n[:N])]; print("   N=%d: quadrature %.8f %.8f | traces %.8f %.8f"%(N,quad(x[0],W),quad(x[1],W),local(x[0],w).sum(),local(x[1],w).sum()),flush=True)
    K=np.arange(max(Ns)//P); ks=np.unique(np.round(np.geomspace(1,len(K)+1,120)).astype(int))-1; res=[]
    for fn,pat in ((f,pf),(g,pg)):
        a=fn(n); S=np.concatenate([[0],np.cumsum(local(a,w))]); L=[S[N-64]+local(a[N-96:N],w)[32:].sum() for N in Ns]
        e=np.array([energy(pat(P*k),W) for k in ks]); c=np.concatenate([[0],np.cumsum(np.exp(CubicSpline(np.log(ks+1.),np.log(e))(np.log(K+1.))))])
        res.append((np.array(L),np.array([S[N]-c[N//P] for N in Ns])))
    th=np.concatenate([[0],np.cumsum(third(P*K))]); th=np.array([th[N//P] for N in Ns]); d=res[0][0]-res[1][0]
    X=[extr(res[j][1],ex) for j in (0,1)]; k=len(ex)
    print("   %9s %10s %10s | %9s %9s | %9s %9s | %9s %9s"%("N","L_N","corr.","D_N","corr.","D_N extr.","corr.","incr.diff.","predicted"))
    for i,N in enumerate(Ns):
        if i==0: continue
        print("   %9d %10.5f %10.5f | %9.5f %9.5f | %s | %9.5f %9.5f"%(N,res[0][0][i],res[1][0][i],res[0][1][i],res[1][1][i],"%9.5f %9.5f"%(X[0][i-k],X[1][i-k]) if i>=k else " "*19,d[i]-d[i-1],th[i]-th[i-1]),flush=True)
if __name__=="__main__":
    J=np.arange(8); Ns=[8*2**j for j in range(5,19)]; cos,pi=np.cos,np.pi
    W=lambda t:(2*cos(t)-2**.5)**6*np.sin(t)**2
    for s in (1/6,.14):
        c=lambda n:.25*(n+1.)**-s
        run("Theorem 1, A=(x-sqrt2)^6, c0=1/4, s=%.4f"%s,W,8,8,lambda n:2*c(n)*cos(pi*n/4),lambda n:2*c(n)*cos(pi*n/4)-c(n)**3*cos(3*pi*n/4),
            lambda n:2*c(n)*cos(pi*J/4),lambda n:2*c(n)*cos(pi*J/4)-c(n)**3*cos(3*pi*J/4),lambda n:2048*c(n)**6,Ns,[2*s,4*s])
    H=lambda t:(1-cos(t))**3*(1-np.sin(t))**3; c=lambda n:.25*(n+1.)**-.14; I=np.array([1,-1j,-1,1j]); m1=np.array([1,-1,1,-1]); al=lambda c,n:c*(1+I[n%4]); co=lambda c,n:c*(1+I[n%4])-c**3/2*(m1[n%4]+np.conj(I[n%4]))
    run("critical points 0, pi/2, multiplicities 3, 3: alpha = c r_n (1+(-i)^n), corrected: minus c^3 r_n^3 ((-1)^n + i^n)/2, c=1/4, s=0.14",H,6,8,lambda n:al(c(n),n),lambda n:co(c(n),n),lambda n:al(c(n),J),lambda n:co(c(n),J),lambda n:64*c(n)**6,Ns,[.28,.56])
    H2=lambda t:(1-cos(t))**3*(1-np.sin(t))**2; b=lambda n:.25*(n+1.)**-.13; d=lambda n:.25*(n+1.)**-.17; a2=lambda x,y,n:x+y*I[n%4]; c3=lambda x,y,n:a2(x,y,n)-x*x*y/2*np.conj(I[n%4])-y*y*x/2*m1[n%4]
    run("critical points 0, pi/2, multiplicities 3, 2: alpha = b_n + c_n (-i)^n, corrected: minus b^2 c i^n/2 + c^2 b (-1)^n/2, b_n = (n+1)^-0.13/4, c_n = (n+1)^-0.17/4",H2,5,8,
        lambda n:a2(b(n),d(n),n),lambda n:c3(b(n),d(n),n),lambda n:a2(b(n),d(n),J),lambda n:c3(b(n),d(n),J),lambda n:16*b(n)**4*d(n)**2+32*b(n)**2*d(n)**4,Ns,[.26,.34,.52])
    J6=np.arange(6); Ns=[6*2**j for j in range(5,19)]; b=lambda n:.2*(n+1.)**-.13; c2=lambda n:.2*(n+1.)**-.17; V=lambda t:(2-2*cos(t))**2*(2*cos(t)-1)**4*np.sin(t)**2
    run("Theorem 2, A=(2-x)^2(x-1)^4, s0=0.13, s1=0.17, b0=c0=0.2",V,8,6,lambda n:b(n)+2*c2(n)*cos(pi*n/3),lambda n:b(n)+2*c2(n)*cos(pi*n/3)-4*b(n)*c2(n)**2*cos(2*pi*n/3),
        lambda n:b(n)+2*c2(n)*cos(pi*J6/3),lambda n:b(n)+2*c2(n)*cos(pi*J6/3)-4*b(n)*c2(n)**2*cos(2*pi*J6/3),lambda n:54*192*b(n)**2*c2(n)**4,Ns,[.26,.34,.52])
