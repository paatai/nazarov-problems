# Curated by Paata Ivanisvili.  Numerical check (evidence only) of Lemmas 2, 4, 5, 6 of blind_reconstruction_S.md on ONE density:
# rho = P_r(n' psi(x))/Z, psi=x+sin(x)/2, P_r(w)=Re G(r e^{iw}), G=(1+z)/sqrt(1-2z cos d+z^2); pattern a,b,c at frequency n >> n'.
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
def run(d,r,n1,n,Mlog):
    M=2**Mlog; x=2*np.pi*(np.arange(M)+0.5)/M; fr=np.fft.fftfreq(M,1/M); sg=np.sign(fr); sg[M//2]=0
    def H(u): return np.fft.ifft(np.fft.fft(u)*sg)
    def pat(w,s=2):
        # Fourier coefficients of the pattern on a fine grid, then evaluation by interpolation of the periodic functions
        return np.interp(np.mod(w,2*np.pi),W,Aa)+1j*np.interp(np.mod(w,2*np.pi),W,Ab)
    # pattern on a fine periodic grid
    K=2**15; w0=2*np.pi*(np.arange(K)+0.5)/K; z=np.exp(1j*w0); f0=np.fft.fftfreq(K,1/K); s0=np.sign(f0); s0[K//2]=0
    H1=lambda u: np.fft.ifft(np.fft.fft(u)*s0)
    chi=np.sign(np.sin(w0)); p=z*(1-z**2)**2*(z**2-1/7); q0=z**2*(1-z**2)**2
    A=(1+chi)*p; B=(1-chi)*np.conj(q0); a=H1(A); b=H1(B); c=-H1(b*A)
    ev=lambda u,w:np.interp(np.mod(w,2*np.pi),w0,u.real,period=2*np.pi)+1j*np.interp(np.mod(w,2*np.pi),w0,u.imag,period=2*np.pi)
    psi=x+0.5*np.sin(x)
    G=lambda zz:(1+zz)/(np.sqrt(1-zz*np.exp(1j*d))*np.sqrt(1-zz*np.exp(-1j*d)))
    P=G(r*np.exp(1j*n1*psi)).real; rho=P/np.mean(P)
    w=np.angle(np.exp(1j*n1*psi)); d1=0.8*d
    kap=np.where(abs(w)<d1,np.exp(1-1/np.clip(1-(w/d1)**2,1e-12,None)),0.0); th=np.minimum(1,1.6*kap)
    Hr=H(rho); sup=th>0
    q=th/np.sqrt(rho); aj=q*ev(a,n*x); bj=q*ev(b,n*x); cj=q**2*ev(c,n*x)
    sr=np.sqrt(rho)
    def Y(f): g=rho*f; return H(cj*g)+bj*H(aj*g)-(cj+aj*bj)*H(g)
    def Yt(f): g=rho*f; return H(cj*g)+H(aj*bj*g)-aj*H(bj*g)-cj*H(g)
    # norm on L2(rho): conjugate with sqrt(rho)
    T=lambda u: sr*Y(u/sr)
    Ts=lambda u: np.conj(sr*Yt(np.conj(u)/sr))
    L=LinearOperator((M,M),matvec=lambda u:Ts(T(u.ravel())),dtype=complex)
    nr=np.sqrt(eigsh(L,k=1,which='LM',return_eigenvectors=False,tol=1e-3,maxiter=300)[0])
    l2=lambda u: np.sqrt(np.mean(abs(u)**2*rho))
    one=np.ones(M)
    beta=lambda R:np.mean(Y(np.exp(1j*R*x))*np.exp(-1j*R*x)*rho)
    print(f"delta={d} r={r} n'={n1} n={n} M=2^{Mlog}: min rho on supp theta={rho[sup].min():.2f} max|H rho|/rho there={np.max(abs(Hr[sup])/rho[sup]):.3f}, mass theta^2={np.mean(th**2*rho):.3f}, max|rho^(l)|,l!=0: {np.max(abs(np.fft.fft(rho)[1:]/M)):.3f}")
    print(f"   ||Y||={nr:.3f}  ||Y1||={l2(Y(one)):.4f} ||Y^t1||={l2(Yt(one)):.4f} ||Y e_3||={l2(Y(np.exp(3j*x))):.4f}")
    Rs=[0,1,5,n1,n//2,n,int(1.5*n),2*n+1,3*n,5*n]
    print("   beta(R) R>=0:",[f"{abs(beta(R)):.4f}" for R in Rs])
    print("   beta(-R)    :",[f"{abs(beta(-R)):.4f}" for R in Rs])
run(0.3,0.99,8,8*40,16)
run(0.1,0.998,8,8*160,17)
run(0.03,0.9995,16,16*400,19)
