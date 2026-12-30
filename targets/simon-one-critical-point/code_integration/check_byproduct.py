# Curated by Paata Ivanisvili
# Integrator's own check of Section 12 of blind_reconstruction_A.md (exact local condition for every weight W=|D|^2, deg D=L):
# e_W(a_0..a_L) = F(f~)-F(f*) with |D(0)|^2 s^2 <= e_W <= C s^2, s = prod(1-|a_i|^2)|a_L-Psi_W(a_0..a_{L-1})|.
import numpy as np
from scipy.optimize import fsolve
rng=np.random.default_rng(3); M=4096; th=2*np.pi*(np.arange(M)+0.37)/M; Z=np.exp(1j*th)
def outer(Bc,Dc,L):                       # A_B: |A_B|^2=|D|^2+|B|^2, zero free in |z|<1, A_B(0)>0
    p=np.convolve(Dc,np.conj(Dc[::-1])); q=np.convolve(Bc,np.conj(Bc[::-1])); n=len(p)//2; r=p.astype(complex).copy()
    k=len(q)//2; r[n-k:n+k+1]+=q
    ro=np.roots(r[::-1]); ro=ro[np.argsort(-np.abs(ro))][:L]
    A=np.array([1+0j])
    for z0 in ro: A=np.convolve(A,[1,-1/z0])
    c=np.sqrt(np.real(r[n])/np.sum(np.abs(A)**2)); return c*A
def schur(Bc,A,m):                        # first m Schur parameters of B/A (Taylor series)
    N=m+2; b=np.zeros(N,complex); b[:len(Bc)]=Bc; f=np.zeros(N,complex); a=np.zeros(N,complex); a[:min(N,len(A))]=A[:N]
    for i in range(N): f[i]=(b[i]-sum(a[j]*f[i-j] for j in range(1,i+1)))/a[0]
    out=[]
    for _ in range(m):
        g=f[0]; out.append(g); num=f.copy(); num[0]=0; den=-np.conj(g)*f; den[0]+=1
        num=np.append(num[1:],0); q=np.zeros(len(f),complex)
        for i in range(len(f)): q[i]=(num[i]-sum(den[j]*q[i-j] for j in range(1,i+1)))/den[0]
        f=q[:-1]
    return np.array(out)
def solve(z,Dc,L):
    def G(v):
        B=v[:L]+1j*v[L:]; d=schur(B,outer(B,Dc,L),L)-z; return np.concatenate([d.real,d.imag])
    f0=np.zeros(L,complex); f0[:]=z; B0=np.convolve(Dc,f0)[:L]; v,info,ok,msg=fsolve(G,np.concatenate([B0.real,B0.imag]),full_output=True,xtol=1e-13)
    assert ok==1 or np.max(np.abs(G(v)))<1e-9,msg
    B=v[:L]+1j*v[L:]; return B,outer(B,Dc,L)
P=lambda c: np.polyval(c[::-1],Z)
def F(A,W): return np.mean(W*np.log(np.abs(P(A))**2/W))      # F(f_B)=-int W log(1-|f_B|^2), 1-|f_B|^2=W/|A_B|^2
for name,zeros in (("(1-cos)^2",[0,0]),("(1-cos)^3",[0,0,0]),("(1-cos)^2(1+cos)",[0,0,np.pi]),("generic",[0,1.0,2.5])):
    D=np.array([1+0j])
    for t in zeros: D=np.convolve(D,[1,-np.exp(-1j*t)])/np.sqrt(2)
    L=len(D)-1; W=np.abs(P(D))**2; rs=[]
    for _ in range(12):
        sc=10**rng.uniform(-2,-0.7); a=sc*(rng.normal(size=L+1)+1j*rng.normal(size=L+1))/2
        B,A=solve(a[:L],D,L); Psi=schur(B,A,L+1)[L]
        B1,A1=solve(a[1:],D,L); f1=P(B1)/P(A1)
        Ft=F(A1,W)-np.log(1-abs(a[0])**2)*np.mean(W)+2*np.mean(W*np.log(np.abs(1+np.conj(a[0])*Z*f1)))
        e=Ft-F(A,W); s=np.prod(1-np.abs(a[:L])**2)*abs(a[L]-Psi); rs.append(e/s**2/abs(D[0])**2)
    print(f"{name:18s} L={L}: e_W/(|D(0)|^2 s^2) between {min(rs):.4f} and {max(rs):.4f} (12 random tuples; the lemma says >= 1)")
D=np.array([1,-1])/np.sqrt(2)+0j
for a in (0.3,0.2+0.1j,-0.5j):
    B,A=solve(np.array([a]),D,1); print("W=1-cos: Psi_W(a) =",schur(B,A,2)[1]," a/(1+|a|) =",a/(1+abs(a)))
