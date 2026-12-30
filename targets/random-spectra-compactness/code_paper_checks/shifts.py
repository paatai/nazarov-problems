# Curated by Paata Ivanisvili
# random test of the statements (a), (b), (c) in the proof of Proposition 7.1 (finite dimensional linear algebra)
import numpy as np
rng=np.random.default_rng(2)
def proj(B): Q,_=np.linalg.qr(B); return Q @ Q.conj().T,Q
G=4096; x=np.arange(G)/G
for trial in range(60):
    A=np.sort(rng.choice(np.arange(1,60),size=rng.integers(5,16),replace=False)); n=len(A); k=rng.integers(1,4)
    B=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))
    P,Q=proj(B)
    E=np.exp(2j*np.pi*np.outer(x,A))
    NV=lambda Q:(abs(E @ Q)**2).sum(1)
    # diagonal part = average of the shifted projections
    ys=np.arange(256)/256
    avg=sum(np.diag(np.exp(2j*np.pi*A*y)) @ P @ np.diag(np.exp(-2j*np.pi*A*y)) for y in ys)/256
    assert np.allclose(avg,np.diag(np.diag(P)),atol=1e-9)
    r=np.real(np.diag(P)); assert np.allclose(r-r**2,(abs(P-np.diag(r))**2).sum(0),atol=1e-10)
    y=rng.integers(1,200)/G; D=np.diag(np.exp(2j*np.pi*A*y)); Qy=D @ Q; Py=Qy @ Qy.conj().T
    assert np.allclose(NV(Qy),np.roll(NV(Q),-int(round(y*G))),atol=1e-8)      # N_{V_y}(x)=N_V(x+y)
    d=np.linalg.norm(P-Py,2); I=np.eye(n)
    assert abs(d-max(np.linalg.norm((I-Py) @ P,2),np.linalg.norm((I-P) @ Py,2)))<1e-9
    # (b): sum |P_{V_y} f_j|^2 <= N_{V_y}
    assert (((abs(E @ (Py @ Q))**2).sum(1))<=NV(Qy)+1e-8).all()
    # (c): N_{V'}<=lambda_i+4 lambda_i/gamma^2 where N_V, N_{V_y}<=lambda_i
    U,s,Vh=np.linalg.svd((I-P) @ Py); f=Vh[0].conj(); f/=np.linalg.norm(f); g=f-P @ f; ga=np.linalg.norm(g); assert abs(ga-d)<1e-8
    Q2=np.column_stack([Q,g/ga]); lam=np.maximum(NV(Q),NV(Qy)); assert (NV(Q2)<=lam+4*lam/ga**2+1e-7*(1+lam/ga**2)).all()
print('statements (a),(b),(c): 60 random tests passed')
