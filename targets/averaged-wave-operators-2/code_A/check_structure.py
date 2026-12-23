# Curated by Paata Ivanisvili
"""Check for supplement_D.md (evidence only): Theorem D on random discrete measures.
X = m(U) + sum_j b_j(U) alpha_j(V),  m = X1,  alpha_j = conj(Phi^* A_j),  A_j = e_1 a_j/2 - (e_1 a_j,1),
for random a_j, b_j with sum_j conj(a_j) b_j = 0 at every atom and an arbitrary diagonal part of X."""
import numpy as np
rng=np.random.default_rng(5)
def test(n,r):
    x=np.sort(rng.uniform(-3,3,n)); m=np.exp(rng.normal(0,1.5,n)); m/=m.sum(); sm=np.sqrt(m)
    z=np.exp(1j*x)
    # random vectors a_j,b_j (functions on the atoms) with sum conj(a_j) b_j = 0 at every atom
    a=rng.normal(size=(r,n))+1j*rng.normal(size=(r,n)); b=rng.normal(size=(r,n))+1j*rng.normal(size=(r,n))
    b-= a*((a.conj()*b).sum(0)/(np.abs(a)**2).sum(0))
    k=np.einsum('jx,jy->xy',b,a.conj())                # kernel k(x,y)=sum b_j(x) conj a_j(y)
    with np.errstate(all='ignore'): Xk=k/(z[None,:]-z[:,None])
    diag=rng.normal(size=n)+1j*rng.normal(size=n)
    np.fill_diagonal(Xk,diag/m)                        # arbitrary multiplication part
    X=sm[:,None]*Xk*sm[None,:]                         # matrix in the orthonormal basis
    U=np.diag(z); V=(np.eye(n)-2*np.outer(sm,sm))@U
    K=X@U-U@X
    # nu, Phi
    lam,E=np.linalg.eig(V); w=np.angle(lam); o=np.argsort(w); w=w[o]; E=E[:,o]; E/=np.linalg.norm(E,axis=0); nu=np.abs(E.conj().T@sm)**2
    Phi=2/(1-np.exp(1j*(x[:,None]-w[None,:])))*sm[:,None]*np.sqrt(nu)[None,:]
    one=sm.astype(complex); fun=lambda vec: vec/sm     # vector -> function
    S=np.zeros((n,n),complex); s0=np.zeros(n,complex)
    for j in range(r):
        A=0.5*z*a[j]-(z*a[j]*m).sum()                  # A_j = e_1 a_j/2 - (e_1 a_j,1)
        alpha=np.conj((Phi.conj().T@(A*sm))/np.sqrt(nu)) # alpha_j = conj(Phi^* A_j), a function on supp nu
        aV=Phi@np.diag(alpha)@Phi.conj().T
        S+=np.diag(b[j])@aV; s0+=b[j]*fun(aV@one)
    M=np.diag(fun(X@one))
    print(n,r,"rank K",np.linalg.matrix_rank(K,tol=1e-9),"error of X = m(U)+sum b_j(U) alpha_j(V):",np.abs(X-M-S).max()/np.abs(X).max(),"  sum b_j Phi alpha_j:",np.abs(s0).max())
for n,r in ((8,2),(12,2),(12,3),(12,5),(20,4)): test(n,r)
