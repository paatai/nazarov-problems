# Curated by Paata Ivanisvili
# Rank of the commutator from the definition: 3x3 and 4x4 minors of kappa(omega,omega'), high precision; and the r=5 example of Section 9
import itertools, random
from mpmath import mp, mpf, mpc, sqrt, expj, matrix, det
mp.dps=300; random.seed(7)
D=[[mpf(x) for x in ('-1.7','-0.6','0.45','2.1')],[mpf(x) for x in ('-2.9','-0.8','0.7','1.3','4.0')]]
I=mpc(0,1); vb=lambda b:((b-I)/(b+I))**2
L=[mpf(10),mpf(20)]; w=[mpf(1),mpf(1)/4]; N=[mpf(1)]
for j in range(2): N.append(1600*mpf(4)**(j+1)*L[j]**4*N[-1]**2/w[j])
l=[1/N[1],1/N[2]]; eta=[sqrt(l[j]/w[j]) for j in range(2)]
P=list(itertools.product(range(4),range(5)))
b=[sum(eta[k]*D[k][o[k]]*vb(D[k][o[k]]) for k in range(2)) for o in P]; g=[sum(eta[k]/D[k][o[k]] for k in range(2)) for o in P]
d=[-eta[1]*eta[0]*D[0][o[0]]*vb(D[0][o[0]])/D[1][o[1]] for o in P]
K=[[b[i]*(g[j]-g[i])+d[j]-d[i] for j in range(20)] for i in range(20)]
def mx(k,T=300):
    m=mpf(0)
    for _ in range(T):
        r=random.sample(range(20),k); c=random.sample(range(20),k); m=max(m,abs(det(matrix([[K[i][j] for j in c] for i in r]))))
    return m
s=max(abs(x) for r in K for x in r)
print('max |kappa| %s; largest random minors of order 2, 3, 4: %s'%(mp.nstr(s,4),[mp.nstr(mx(k),4) for k in (2,3,4)]))
print('scale eta_1^2*eta_2^2 = %s, eta_1^2*(eta_1 eta_2)^2 = %s'%(mp.nstr(eta[0]**2*eta[1]**2,4),mp.nstr(eta[0]**4*eta[1]**2,4)))
print('single block kappa_1 has rank 2: largest 3x3 minor',mp.nstr(max(abs(det(matrix([[D[0][i]*vb(D[0][i])*(1/D[0][j]-1/D[0][i]) for j in c] for i in r]))) for r in itertools.combinations(range(4),3) for c in itertools.combinations(range(4),3)),4))
