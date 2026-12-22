# Curated by Paata Ivanisvili
# Sanity check: H=C^2, M(w)=sum_j |v_j><v_j| * bump, form E(f)=||f||^2-lam*int (Mf,f)(1-|w|^2)dA,
# K = reproducing kernel, Q(z)=((1-|z|^2)K(z,z))^{-1};
# check R_Q := dd-bar Q - (d-bar Q) Q^{-1} (d Q) against the closed formula h E0 (1-(T*T)^{-1}) E0^* h at z=0 and
# positivity (finite differences) at other points.
import numpy as np
rng=np.random.default_rng(1)
n=2; N=60   # degree < N
# quadrature on the disc
nr,nt=80,160
xr,wr=np.polynomial.legendre.leggauss(nr)
r=(xr+1)/2; wr=wr/2
t=2*np.pi*np.arange(nt)/nt
R,Th=np.meshgrid(r,t,indexing='ij')
W=(wr[:,None]*2*R)/nt      # normalized area measure dA = 2 r dr dt/(2pi)
w=(R*np.exp(1j*Th)).ravel(); W=W.ravel()
def Mfun(w):
    # smooth non-commuting complex density
    out=np.zeros((len(w),n,n),complex)
    pts=[(0.3+0.2j,np.array([1,0.0])),( -0.2+0.4j,np.array([1,1j])/np.sqrt(2)),(0.1-0.5j,np.array([1,1])/np.sqrt(2)),(-0.5-0.1j,np.array([0.3,1-0.5j]))]
    for a,v in pts:
        rho2=np.abs((w-a)/(1-np.conj(a)*w))**2
        out+= (np.exp(-6*rho2)/(1-np.abs(w)**2)**0)[:,None,None]*np.outer(v,np.conj(v))[None]
    return out
M=Mfun(w)
V=np.vander(w,N,increasing=True)  # w^k
def gram(weight):
    # G[(k,a),(l,b)] : form sum conj? E(f)=sum_{k,l} f_l^* G_{l,k} f_k
    G=np.einsum('q,qk,ql,qab->lakb',weight*W,V,np.conj(V),M,optimize=True)
    return G.reshape(N*n,N*n)
G1=gram(1-np.abs(w)**2)
C=np.linalg.eigvalsh(G1)[-1]
lam=1/(2*C)
E=np.eye(N*n)-lam*G1
print("embedding constant",C,"min eig of E",np.linalg.eigvalsh(E)[0])
Einv=np.linalg.inv(E)
def K(z,u):
    a=np.kron((z**np.arange(N))[None,:],np.eye(n)); b=np.kron((u**np.arange(N))[None,:],np.eye(n))
    return a@Einv@b.conj().T
def Q(z): return np.linalg.inv((1-abs(z)**2)*K(z,z))
def RQ(z,h=1e-3):
    q=Q(z)
    fx=(Q(z+h)-Q(z-h))/(2*h); fy=(Q(z+1j*h)-Q(z-1j*h))/(2*h)
    lap=(Q(z+h)+Q(z-h)+Q(z+1j*h)+Q(z-1j*h)-4*q)/h**2
    d=(fx-1j*fy)/2; db=(fx+1j*fy)/2
    return lap/4-db@np.linalg.inv(q)@d
# closed formula at 0
E0=np.zeros((n,N*n),complex); E0[:, :n]=np.eye(n)
# adjoint wrt form E: E0^* = Einv E0^H
E0s=Einv@E0.conj().T
h0=np.linalg.inv(E0@E0s)
# D: <Df,f>=lam int (1-|w|^2)^2 (Mf,f)
D=lam*Einv@gram((1-np.abs(w)**2)**2)
A=np.eye(N*n)-np.linalg.inv(np.eye(N*n)+D)
closed=h0@E0@A@E0s@h0
print("closed\n",closed,"\nfd\n",RQ(0.0))
for z in [0.0,0.3+0.2j,-0.4+0.1j,0.5j,-0.6-0.2j]:
    r_=RQ(z); m=Mfun(np.array([z]))[0]
    print(z,"eigs Q",np.linalg.eigvalsh(Q(z)),"eigs R_Q",np.linalg.eigvalsh((r_+r_.conj().T)/2)," min gen eig R_Q vs lam*M", np.linalg.eigvals(np.linalg.solve(lam*m,(r_+r_.conj().T)/2)).real)
