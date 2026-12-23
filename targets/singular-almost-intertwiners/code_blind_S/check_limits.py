# Curated by Paata Ivanisvili.  Numerical check (evidence only): convergence in Lemma 6(c) as n grows, the source of ||Y||, and Lemma 3(c).
import numpy as np
K=2**15; w0=2*np.pi*(np.arange(K)+0.5)/K; z=np.exp(1j*w0); f0=np.fft.fftfreq(K,1/K); s0=np.sign(f0); s0[K//2]=0
H1=lambda u: np.fft.ifft(np.fft.fft(u)*s0)
chi=np.sign(np.sin(w0)); p=z*(1-z**2)**2*(z**2-1/7); q0=z**2*(1-z**2)**2
A=(1+chi)*p; B=(1-chi)*np.conj(q0); a=H1(A); b=H1(B); c=-H1(b*A)
ev=lambda u,w:np.interp(np.mod(w,2*np.pi),w0,u.real,period=2*np.pi)+1j*np.interp(np.mod(w,2*np.pi),w0,u.imag,period=2*np.pi)
print("rms(c+ab)=",np.sqrt(np.mean(abs(c+a*b)**2)),"rms(c)=",np.sqrt(np.mean(abs(c)**2)),"sup|a|,|b|,|c+ab|:",abs(a).max(),abs(b).max(),abs(c+a*b).max())
m1=16j/(105*np.pi)
def setup(d,r,n1,n,Mlog):
    M=2**Mlog; x=2*np.pi*(np.arange(M)+0.5)/M; fr=np.fft.fftfreq(M,1/M); sg=np.sign(fr); sg[M//2]=0
    H=lambda u: np.fft.ifft(np.fft.fft(u)*sg)
    psi=x+0.5*np.sin(x); w=np.angle(np.exp(1j*n1*psi)); zz=r*np.exp(1j*w)
    P=((1+zz)/(np.sqrt(1-zz*np.exp(1j*d))*np.sqrt(1-zz*np.exp(-1j*d)))).real; rho=P/np.mean(P)
    d1=0.8*d; kap=np.where(abs(w)<d1,np.exp(1-1/np.clip(1-(w/d1)**2,1e-12,None)),0.0); th=np.minimum(1,1.6*kap)
    q=th/np.sqrt(rho); aj=q*ev(a,n*x); bj=q*ev(b,n*x); cj=q**2*ev(c,n*x)
    def Y(f): g=rho*f; return H(cj*g)+bj*H(aj*g)-(cj+aj*bj)*H(g)
    beta=lambda R:np.mean(Y(np.exp(1j*R*x))*np.exp(-1j*R*x)*rho)
    return beta,np.mean(th**2*rho),rho,M
for n in (320,1280,5120):
    beta,mass,rho,M=setup(0.3,0.99,8,n,19)
    lim=-2*m1*mass
    print(f"n={n}: beta(-1.5n)={beta(-int(1.5*n)):.5f}, limit -2m1*mass={lim:.5f}; beta(-n/2)={beta(-n//2):.5f}; mean of beta(-R), 0<=R<2n (40 samples)={np.mean([beta(-int((t+0.5)*2*n/40)) for t in range(40)]):.5f}, limit -m1*mass={-m1*mass:.5f}; max|beta(R)|, R=0..3n (30 samples)={max(abs(beta(int(t*n/10))) for t in range(30)):.1e}")
# Lemma 3(c): sup_l |(P(n' psi))^(l)|, l != 0 region, decays as n' grows
for n1 in (8,64,512,4096):
    M=2**20; x=2*np.pi*(np.arange(M)+0.5)/M; w=np.angle(np.exp(1j*n1*(x+0.5*np.sin(x)))); zz=0.99*np.exp(1j*w); d=0.3
    P=((1+zz)/(np.sqrt(1-zz*np.exp(1j*d))*np.sqrt(1-zz*np.exp(-1j*d)))).real
    F=abs(np.fft.fft(P)/M); F[0]=abs(np.mean(P)-1); print("n'=",n1," sup_l |(P(n'psi))^(l)-delta_l0| =",round(F.max(),4))
