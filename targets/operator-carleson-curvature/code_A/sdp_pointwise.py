# Curated by Paata Ivanisvili
# Evidence only. Theorem 1, (a)=>(b): one contractive analytic Psi dominates m_mu at MANY (clustered) points at once,
# with a constant that does not deteriorate when the number of points grows.
# mu = sum_j A_j (1-|a_j|^2) delta_{a_j}, embedding constant normalized to 1; maximize t with
#   Psi'(w)^*Psi'(w) >= t m_mu(w) at the points w of a cluster grid, ||Psi||<=1, Psi polynomial of degree < N.
import numpy as np, cvxpy as cp, sys
rng=np.random.default_rng(int(sys.argv[1])); n=2; J=int(sys.argv[2]); N=int(sys.argv[3]); P=int(sys.argv[4])
a=np.sqrt(rng.uniform(0,0.45,J))*np.exp(2j*np.pi*rng.uniform(size=J))
A=[]
for j in range(J):
    v=rng.normal(size=n)+1j*rng.normal(size=n); v/=np.linalg.norm(v); A.append(np.outer(v,v.conj()))
S=np.zeros((J*n,J*n),complex)
for i in range(J):
    for j in range(J):
        g=np.sqrt((1-abs(a[i])**2)*(1-abs(a[j])**2))/(1-a[i]*np.conj(a[j]))
        S[i*n:(i+1)*n,j*n:(j+1)*n]=g*A[i]@A[j]
C=np.linalg.eigvalsh(S)[-1]
A=[x/C for x in A]
def m(w):
    r=np.abs((a-w)/(1-np.conj(a)*w))
    out=np.zeros((n,n),complex)
    for j in range(J):
        if r[j]<0.5: out+=A[j]*(1-abs(a[j])**2)
    return out/(1-abs(w)**2)**3
w=np.sqrt(rng.uniform(0,0.4,P))*np.exp(2j*np.pi*rng.uniform(size=P))
L=cp.Variable((N*n,N*n),hermitian=True); t=cp.Variable(); cons=[L>>0]
for k in range(3*N):
    z=np.exp(2j*np.pi*k/(3*N)); V=np.kron((z**np.arange(N))[None,:],np.eye(n)); cons.append(np.eye(n)-V.conj()@L@V.T>>0)
for z in w:
    k=np.arange(N); dv=np.where(k>0,k*z**np.maximum(k-1,0),0); V=np.kron(dv[None,:],np.eye(n))
    cons.append(V.conj()@L@V.T-t*m(z)>>0)
p=cp.Problem(cp.Maximize(t),cons); p.solve(solver=cp.CLARABEL)
print("seed",sys.argv[1],"J",J,"N",N,"points",P,"t* =",t.value,p.status,flush=True)
