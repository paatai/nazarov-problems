# Curated by Paata Ivanisvili
# Exact V for cubic harmonics in every dimension (derived by hand, independent of Lemma 4):
#   F(x)=T(x,x,x), T symmetric traceless, n=d-1:  V_F(u) = 18|S|/(n(n+2)) * [ |T_u|^2 - 2|T_uu|^2 + (1-1/n) F(u)^2 ].
# (1) compare with V computed from the definition (Monte-Carlo-free: exact moments up to order 4 on S^{n-1});
# (2) Cartan's isoparametric cubic in R^5: V = const + 18|S|(1-1/n)/(n(n+2)) F^2, not constant;
# (3) complex u -> infinity: compare with the leading coefficient of Lemma 4 for m=3.
import numpy as np, math
from itertools import permutations
rng=np.random.default_rng(0)
def area(k): return 2*math.pi**((k+1)/2)/math.gamma((k+1)/2)
def randT(d):
    A=rng.normal(size=(d,d,d)); T=sum(np.transpose(A,p) for p in permutations(range(3)))/6
    tr=np.einsum('iij->j',T); c=3/(d+2); I=np.eye(d)
    return T-c/3*(np.einsum('ij,k->ijk',I,tr)+np.einsum('ik,j->ijk',I,tr)+np.einsum('jk,i->ijk',I,tr))
def cartan():
    q=[np.zeros((3,3)) for _ in range(5)]; s=1/math.sqrt(2)
    q[0][0,1]=q[0][1,0]=s; q[1][0,2]=q[1][2,0]=s; q[2][1,2]=q[2][2,1]=s; q[3]=np.diag([1,-1,0])*s; q[4]=np.diag([1,1,-2])/math.sqrt(6)
    T=np.einsum('aij,bjk,cki->abc',q,q,q); return sum(np.transpose(T,p) for p in permutations(range(3)))/6*math.sqrt(6)
def V_formula(T,u):                                  # bilinear, valid for complex u with u.u=1
    n=len(u)-1; Tu=np.einsum('ijk,i->jk',T,u); Tuu=Tu @ u; F=Tuu @ u
    return 18*area(n-1)/(n*(n+2))*(np.sum(Tu*Tu)-2*Tuu @ Tuu+(1-1/n)*F*F)
def V_def(T,g):                                      # definition on the group: d/dk F(g(cos k x+sin k e_d)) = 3T(ge_d,gx,gx), exact moments
    n=T.shape[0]-1; u=g[:,-1]; E=g[:,:n]; B=3*E.T @ np.einsum('ijk,i->jk',T,u) @ E; S=area(n-1)
    m1=S*np.trace(B)/n; m2=S*(2*np.sum(B*B)+np.trace(B)**2)/(n*(n+2)); return m2-m1*m1/S
def rot(d):
    q,_=np.linalg.qr(rng.normal(size=(d,d))); q[:,0]*=np.sign(np.linalg.det(q)); return q
def a(d,t):
    M=np.eye(d,dtype=complex); M[0,0]=M[-1,-1]=np.cosh(t); M[-1,0]=-1j*np.sinh(t); M[0,-1]=1j*np.sinh(t); return M
for d in (3,4,5,6,8,14):
    T=randT(d); g=rot(d) @ a(d,.7) @ rot(d); n=d-1
    k=rot(d); t=9.0; nu=np.zeros(d,complex); nu[0]=1; nu[-1]=-1j; Ph=np.einsum('ijk,i,j,k',T,k @ nu,k @ nu,k @ nu)
    S=area(n-1); br=3*S/(n*(n+2))-S/n**2                      # int x_1^4 - (int x_1^2)^2/|S|
    lead=-9*(math.exp(t)/2)**6*Ph**2*br
    print("d=%2d  |V_def-V_formula|/|V| at a complex g: %.1e ;  V(k a_9)/(leading term of Lemma 4) = %.6f%+.1ei"%(d,abs(V_def(T,g)-V_formula(T,g[:,-1]))/abs(V_def(T,g)),(V_def(T,k @ a(d,t))/lead).real,(V_def(T,k @ a(d,t))/lead).imag))
T=cartan(); us=rng.normal(size=(6,5)); us/=np.linalg.norm(us,axis=1)[:,None]
F=np.array([np.einsum('ijk,i,j,k',T,u,u,u) for u in us]); V=np.array([V_formula(T,u) for u in us])
gr=np.array([9*np.sum(np.einsum('ijk,i,j->k',T,u,u)**2) for u in us]); c=18*area(3)*(1-1/4)/(4*6)
print("Cartan cubic: |grad F|^2 =",np.round(gr,6),"; V-c F^2 =",np.round(V-c*F**2,6),"; V ranges in [%.3f,%.3f]"%(V.min(),V.max()))
