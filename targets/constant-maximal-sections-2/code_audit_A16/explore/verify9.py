# Curated by Paata Ivanisvili
# Independent check (FFT) of a numerical solution of the flat cell equation with an analytic m: m = trigonometric polynomial of degree 9 (9 pairs of zeros).
# The minimiser is computed with the constructor's classes flat_cell.py / flat_cell_m.py (Levenberg-Marquardt, continuation in the cut-off K); the check below is my own.
import numpy as np, sys, json
from flat_cell_m import FlatM
from flat_cell import LM
def solve(sd,J,Ns,sigma=1.0):
    F=FlatM(Ns[0],(1,0),(0,1),sigma,J); rng=np.random.default_rng(sd)
    c=rng.normal(size=F.n)*np.exp(-F.hl/(1+2*rng.random()))/F.hl; c/=np.sqrt(2*np.sum(F.hl**2*c**2)); out=[]
    c,f,m,E=LM(F,c,it=400); out.append(f)
    for N in Ns[1:]:
        G=FlatM(N,(1,0),(0,1),sigma,J); d=np.zeros(G.n); pos={tuple(h):i for i,h in enumerate(F.H)}
        for i,h in enumerate(G.H):
            j=pos.get(tuple(h)); 
            if j is not None: d[i]=c[j]
        c,f,m,E=LM(G,d,it=400); F=G; out.append(f)
    F.resid(c); return F,c,F.mu.copy(),out
def check(F,c,mu,J):
    n=8*((4*F.N+8)//8); gh=np.zeros((n,n),complex)            # g = sum c_xi * i e^{i xi y} (c odd): real function
    for h,v in zip(F.H,c): gh[h[0]%n,h[1]%n]+=1j*v; gh[-h[0]%n,-h[1]%n]+=-1j*v
    k=np.fft.fftfreq(n,1/n); K1,K2=np.meshgrid(k,k,indexing='ij'); d1=np.fft.ifft2(1j*K1*gh)*n*n; d2=np.fft.ifft2(1j*K2*gh)*n*n
    assert abs(d1.imag).max()<1e-9; d1,d2=d1.real,d2.real; ft=lambda f: np.fft.fft2(f)/n/n
    T11,T12,T22=ft(d1*d1),ft(d1*d2),ft(d2*d2); R=np.hypot(K1,K2); R[0,0]=1; psi=np.arctan2(K2,K1)
    m=sum(mu[2*j]*np.cos((2*j+1)*psi)+mu[2*j+1]*np.sin((2*j+1)*psi) for j in range(J+1))
    best=None
    for sg in (1,-1):                                            # sign convention of m
        res=(K1**2*T11+2*K1*K2*T12+K2**2*T22)/R**2-2*sg*m*1j*R*gh; res[0,0]=0; v=np.abs(res).max()
        if best is None or v<best[0]: best=(v,np.sqrt((np.abs(res)**2).sum()),sg)
    grid=np.linspace(0,np.pi,20001); mg=sum(mu[2*j]*np.cos((2*j+1)*grid)+mu[2*j+1]*np.sin((2*j+1)*grid) for j in range(J+1))
    print("   mean |grad g|^2 = %.4f, sup|grad g| = %.3f, sup|m| = %.2f, zeros of m on the half circle: %d"%((d1**2+d2**2).mean(),np.sqrt((d1**2+d2**2).max()),abs(mg).max(),(np.diff(np.sign(mg))!=0).sum()))
    print("   largest Fourier coefficient of (d_u g-m(u))^2 over all xi != 0: %.2e ; l2 norm %.2e"%(best[0],best[1]))
if __name__=="__main__":
    sd=int(sys.argv[1]); D=int(sys.argv[2]); Ns=[int(x) for x in sys.argv[3].split(',')]; J=(D-1)//2
    F,c,mu,out=solve(sd,J,Ns); print("square lattice, degree of m",D,"seed",sd,"cut-offs",Ns,"weighted residuals",["%.1e"%x for x in out],flush=True); check(F,c,mu,J)
