# Curated by Paata Ivanisvili
import numpy as np
# explicit example: a uniform on the 2^m bottom cubes, R(child) = R(P)(1 +- 1/2), sigma(S) = R(S)a(S), M'(P) = (R(P)/2)^{1/2}
def test(m):
    n=2**m; R=[np.ones(1)]
    for j in range(m): 
        r=np.repeat(R[-1],2); r[0::2]*=1.5; r[1::2]*=.5; R.append(r)
    a=1.0/n; sig=R[m]*a
    Mp=[np.sqrt(R[j]/2) for j in range(m)]              # M(S) for S in ch(P), P of level j
    M=[np.zeros(1)]+[np.repeat(Mp[j],2) for j in range(m)] # M(S), level j
    # (LT): a(S) M(S)^2 <= sigma(S);  (N) without 2^d: mu_P^2 a(P) <= sigma(P), mu_P = M'(P)-M(P)
    LT=max((M[j]**2/R[j]).max() for j in range(m+1))
    N0=max(((Mp[j]-M[j])**2/R[j]).max() for j in range(m)); N1=max(((Mp[j]-M[j])**2/R[j]*2.0**(m-j)).max() for j in range(m))
    # V f = -g sum_S M(S) delta_S 1_S ; matrix from normalized L2(sigma) to l2(a)
    mat=np.zeros((n,n))
    for j in range(1,m+1):
        blk=2**(m-j)
        for i in range(2**j):
            P=i//2; row=np.zeros(n); row[i*blk:(i+1)*blk]+=1/(R[j][i]*2.0**-j)
            row[P*2*blk:(P+1)*2*blk]-=1/(R[j-1][P]*2.0**-(j-1))
            mat[i*blk:(i+1)*blk]+=M[j][i]*row
    mat=mat*np.sqrt(a)*np.sqrt(sig)[None,:]
    return LT,N0,N1,np.linalg.svd(mat,compute_uv=False)[0]**2, ((np.sqrt(a)*np.ones(n) @ mat)**2).sum()
for m in range(1,11): print(m,['%.3f'%x for x in test(m)],'m/6 = %.3f'%(m/6))
