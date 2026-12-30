# Curated by Paata Ivanisvili
# Checks for S1: (1) symbolic fourth derivative; (2) D(c) by quadrature; (3) S1 itself on the line by FFT.
import numpy as np, sympy as sp
t,e=sp.symbols('t epsilon',positive=True)
g=(t+e)*sp.log(t+e); L=lambda h: sp.simplify(sp.diff(h,t)+t*sp.diff(h,t,2))
print("(1) d_s^2 d_sbar^2 Psi_eps =",sp.factor(L(L(g))))

rng=np.random.default_rng(0)
x,wt=np.polynomial.hermite_e.hermegauss(120); wt=wt/wt.sum()
def hc(K,c,z):
    # Wick polynomials h_k^{(c)}: generating function exp(lz-c l^2/2)
    H=[np.ones_like(z),z]
    for k in range(1,K): H.append((z*H[k]-c*np.sqrt(k)*H[k-1])/np.sqrt(k+1))
    return H
def D(coef,c):
    m=abs(c); ph=np.exp(0.5j*np.angle(c)); a=np.sqrt((1+m)/2); b=np.sqrt((1-m)/2)
    X,Y=np.meshgrid(x,x,indexing='ij'); W=ph*(a*X+1j*b*Y); H=hc(len(coef)-1,c,W)
    F=sum(coef[k]*H[k] for k in range(len(coef))); A=abs(F)**2
    return ((wt[:,None]*wt[None,:])*A*np.log(A+1e-300)).sum()
print("(2) D(1)-D(rho) <= (1-rho)nu ;  D(rho) <= mean of Ent")
for tr in range(4):
    K=5; co=(rng.normal(size=K+1)+1j*rng.normal(size=K+1))*np.exp(-0.3*np.arange(K+1)); co/=np.linalg.norm(co)
    nu=(np.arange(K+1)*abs(co)**2).sum()
    M=64; th=2*np.pi*np.arange(M)/M; bd=np.array([D(co,np.exp(1j*s)) for s in th])
    for rho in (-0.5,0.2,0.7):
        P=(1-rho**2)/abs(np.exp(1j*th)-rho)**2/M
        print("   rho=%.1f  D(1)-D=%.4f <= %.4f ;  D=%.4f <= %.4f"%(rho,D(co,1.0)-D(co,rho),(1-rho)*nu,D(co,rho),(P*bd).sum()))
print("(3) S1 on the line: average entropy <= S_0+log(1+4 sigma K)")
Nn=2**15; Lx=1600.0; dx=Lx/Nn; X=(np.arange(Nn)-Nn//2)*dx; xi=2*np.pi*np.fft.fftfreq(Nn,dx)
def test(R,sig):
    R=R/np.sqrt((abs(R)**2).sum()*dx); Rh=np.fft.fft(R)
    K=(abs(np.fft.ifft(1j*xi*Rh))**2).sum()*dx
    m=400; phi=(np.arange(m)+0.5)*np.pi/m-np.pi/2; tau=sig*np.tan(phi)
    def S(ta):
        u=np.fft.ifft(np.exp(-1j*ta*xi**2)*Rh); a=abs(u)**2; return -(a*np.log(a+1e-300)).sum()*dx
    S0=S(0.0); T=60.0; s=np.array([S(tt) if abs(tt)<T else np.nan for tt in tau])
    big=np.isnan(s); ST=S(T); STm=S(-T)
    s[big]=np.where(tau[big]>0,ST,STm)+np.log(abs(tau[big])/T)   # large time: spreading law
    return s.mean(),S0+np.log(1+4*sig*K),S0+4*sig*K
fs={"gauss v=1":np.exp(-X**2/4),"(x^2-1)gauss":(X**2-1)*np.exp(-X**2/4),"two bumps":np.exp(-(X-3)**2)+np.exp(-(X+3)**2),
    "x gauss+i":(X+0.4j)*np.exp(-X**2/2),"cos*gauss":np.cos(2*X)*np.exp(-X**2/8)}
for k,R in fs.items():
    for sig in (0.1,1.0,3.0): print("   %-13s sigma=%.1f  %.5f <= %.5f <= %.5f"%((k,sig)+test(R.astype(complex),sig)))
