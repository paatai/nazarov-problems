# Curated by Paata Ivanisvili
"""Size of the constant in Lemma S2 for long perturbed chains (homogeneous masses, random right sides): is it bounded as the chain grows? evidence only"""
import numpy as np
rng=np.random.default_rng(3); q=6; tn=(np.arange(q)+.5)*np.pi/q; tc=np.arange(1,q)*np.pi/q
def const(J,l0,curv):
    ang=curv*np.arange(J)/J; e=np.exp(1j*ang); p=np.cumsum(e)-e/2
    n=np.minimum(np.arange(J),J-1-np.arange(J)); N=max(8,J//8); l=l0*np.minimum(1,(n+.0)/N); l=np.where(l<=0,1e-3,l)
    Y=(p[:,None]+l[:,None]*e[:,None]*np.cos(tn)).ravel(); Z=(p[:,None]+l[:,None]*e[:,None]*np.cos(tc)).ravel()
    A=np.zeros((J*q,J*q),complex); row=(np.arange(J)[:,None]*q+np.arange(q-1)).ravel()
    A[row]=1/(Z[:,None]-Y[None,:])/q*np.repeat(l,q-1)[:,None]
    for j in range(J): A[j*q+q-1,j*q:(j+1)*q]=1/q
    B=np.linalg.inv(A)                                   # h_j density values Q_j at nodes; right side: -l_j r_j at the collocation points
    B=B[:,row]; M=np.abs(B).sum(1).reshape(J,q).mean(1)  # sup over |l_j r_j|<=1 of int|h_j| (upper bound)
    return M.max()
for l0 in (.3,.42,.46,.48):
    print('l/s=',l0,[round(const(J,l0,c),2) for J,c in ((40,0.),(80,0.),(160,0.),(160,1.5),(300,1.5))])
