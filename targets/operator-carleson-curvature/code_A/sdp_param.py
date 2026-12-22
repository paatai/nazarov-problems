# Curated by Paata Ivanisvili
# Test of the parametrization theorem: points z_j, matrices A_j>=0 with
#   sum_j (1-|z_j|^2)(A_j f(z_j),f(z_j)) <= ||f||^2 (normalized to be sharp)
# predicted: there is a contractive analytic Psi with (1-|z_j|^2)^2 Psi'(z_j)^*Psi'(z_j) >= A_j.
# SDP over kernels L(z,w)=sum L_{kl} z^k conj(w)^l >= 0 of degree < N, L(zeta,zeta)<=1 on a grid of T; maximize t with constraint t*A_j.
import numpy as np, cvxpy as cp, sys
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); J=int(sys.argv[3]); N=int(sys.argv[4]); mode=sys.argv[5]
z=np.sqrt(rng.uniform(0,0.5,J))*np.exp(2j*np.pi*rng.uniform(size=J))
A=[]
for j in range(J):
    if mode=='rank1':
        v=rng.normal(size=n)+1j*rng.normal(size=n); v/=np.linalg.norm(v); A.append(np.outer(v,v.conj()))
    else:
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); A.append(X@X.conj().T/n)
def msqrt(X):
    w,U=np.linalg.eigh(X); return (U*np.sqrt(np.maximum(w,0)))@U.conj().T
# norm of embedding = norm of block Gram matrix
S=np.zeros((J*n,J*n),complex)
for i in range(J):
    for j in range(J):
        g=np.sqrt((1-abs(z[i])**2)*(1-abs(z[j])**2))/(1-z[i]*np.conj(z[j]))
        S[i*n:(i+1)*n,j*n:(j+1)*n]=g*msqrt(A[i])@msqrt(A[j])
C=np.linalg.eigvalsh(S)[-1]
A=[a/C for a in A]
L=cp.Variable((N*n,N*n),hermitian=True); t=cp.Variable()
cons=[L>>0]
ng=3*N
for m in range(ng):
    zeta=np.exp(2j*np.pi*m/ng)
    V=np.kron((zeta**np.arange(N))[None,:],np.eye(n))   # Psi(zeta)=sum zeta^k Psi_k ; Psi^*Psi = sum conj(zeta^l) zeta^k Psi_l^*Psi_k
    # L block (l,k)=Psi_l^* Psi_k
    cons.append(np.eye(n)-V.conj()@L@V.T>>0)
for j in range(J):
    k=np.arange(N); dv=np.where(k>0,k*z[j]**np.maximum(k-1,0),0)
    V=np.kron(dv[None,:],np.eye(n))
    cons.append((1-abs(z[j])**2)**2*(V.conj()@L@V.T)-t*A[j]>>0)
p=cp.Problem(cp.Maximize(t),cons)
p.solve(solver=cp.CLARABEL)
print("seed",sys.argv[1],"n",n,"J",J,"N",N,mode,"C(emb)",round(C,4),"max |z|",round(max(abs(z)),3)," t* =",t.value,p.status)
