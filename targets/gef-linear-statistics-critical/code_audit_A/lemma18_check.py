# Curated by Paata Ivanisvili
# Hostile audit A, evidence only: Lemma 18 of constructor_A3.md for finite complex Gaussian vectors, by quadrature (no sampling).
# (|V|^2+e)^(-w/2) = int_0^oo exp(-u(|V|^2+e)) u^(w/2-1) du/Gamma(w/2), and E exp(-sum u_i|V_i|^2) = 1/det(1+sqrt(u) G sqrt(u)).
# (a) N=3: D = Phi(w)+Phi(w'+a)-Phi(w')-Phi(w+a) >= 0 for w<=w', a>=0, and all mixed derivatives of Phi are >= 0.
# (b) E prod_J|V_j|^(2m_j) prod_I(|V_i|^2+e)^(-w_i/2) <= product of the two expectations (positive exponents 2m_j; J and I may overlap).
import numpy as np, math
from math import comb, factorial, lgamma
rng=np.random.default_rng(78)
def gef(N,size):                                   # covariance of the normalised entire function at N random points
    z=size*(rng.random(N)+1j*rng.random(N)); return np.exp(np.outer(z,z.conj())-np.abs(z)[:,None]**2/2-np.abs(z)[None,:]**2/2)
def wish(N):
    A=(rng.standard_normal((N,N+1))+1j*rng.standard_normal((N,N+1)))/math.sqrt(2); return A@A.conj().T/N
e=.05; dx=.25; x=np.arange(-46,7.5,dx); u=np.exp(x)
U1,U2,U3=np.meshgrid(u,u,u,indexing='ij'); X=np.meshgrid(x,x,x,indexing='ij')
def Phi(f,w): return math.log(np.sum(f*np.exp(sum(w[i]/2*X[i] for i in range(3))))*dx**3)-sum(lgamma(t/2) for t in w)
mina=1e9; mind=1e9; big=0
for it in range(40):
    G=gef(3,[.8,1.6,2.4][it%3]) if it<24 else wish(3)
    d=lambda i,j: (G[i,i]*G[j,j]).real-abs(G[i,j])**2
    D=1+U1*G[0,0].real+U2*G[1,1].real+U3*G[2,2].real+U1*U2*d(0,1)+U1*U3*d(0,2)+U2*U3*d(1,2)+U1*U2*U3*np.linalg.det(G).real
    f=np.exp(-e*(U1+U2+U3))/D
    w=.7+1.8*rng.random(3); w1=w+3*rng.random(3)*(rng.random(3)<.7); a=3*rng.random(3)*(rng.random(3)<.7)
    v=Phi(f,w)+Phi(f,w1+a)-Phi(f,w1)-Phi(f,w+a); mina=min(mina,v); big=max(big,v)
    q=f*np.exp(sum(w[i]/2*X[i] for i in range(3))); q/=q.sum(); m=[(q*X[i]).sum() for i in range(3)]
    mind=min(mind,min(((q*X[i]*X[j]).sum()-m[i]*m[j])/4 for i in range(3) for j in range(i)))
print(f'(a) 40 matrices: min of the second difference {mina:.3e} (max {big:.3f}); min of the mixed derivatives {mind:.3e}')
V1,V2=np.meshgrid(u,u,indexing='ij'); Y=np.meshgrid(x,x,indexing='ij'); worst=-1e9; low=1e9
for it in range(200):
    overlap=it%4==3; N=3 if overlap else 4
    G=gef(N,[.8,1.6,2.4][it%3]) if it<120 else wish(N); I=[0,1]; J=[1,2] if overlap else [2,3]
    w=.7+4*rng.random(2); m=rng.integers(1,5,2)
    M11=1/V1+G[0,0].real; M22=1/V2+G[1,1].real; det=M11*M22-abs(G[0,1])**2; dens=np.exp(-e*(V1+V2)+w[0]/2*Y[0]+w[1]/2*Y[1])/(V1*V2*det)
    def C(j,k):                                    # (Gamma_u)_{jk} = G_jk - G_jI (1/u+G_II)^(-1) G_Ik
        a0,a1,b0,b1=G[j,0],G[j,1],G[0,k],G[1,k]; return G[j,k]-(a0*(M22*b0-G[0,1]*b1)+a1*(-G[1,0]*b0+M11*b1))/det
    mom=lambda A,B,R: factorial(m[0])*factorial(m[1])*A**int(m[0])*B**int(m[1])*sum(comb(int(m[0]),k)*comb(int(m[1]),k)*R**k for k in range(min(m)+1))
    A=C(J[0],J[0]).real; B=C(J[1],J[1]).real; R=np.minimum(1,np.abs(C(J[0],J[1]))**2/np.maximum(A*B,1e-300))
    left=np.sum(dens*mom(A,B,R))/np.sum(dens)      # = E[pos * neg]/E[neg]
    g=G; right=mom(g[J[0],J[0]].real,g[J[1],J[1]].real,abs(g[J[0],J[1]])**2/(g[J[0],J[0]]*g[J[1],J[1]]).real)
    worst=max(worst,math.log(left/right)); low=min(low,math.log(left/right))
print(f'(b) 200 cases (50 with a common point): log of the ratio left/right between {low:.3f} and {worst:.3e} (must be <= 0)')
