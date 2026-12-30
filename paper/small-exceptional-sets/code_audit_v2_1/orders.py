# Curated by Paata Ivanisvili
# Paper audit 1 (small-exceptional-sets, version 2, Section 9): power counting. Every quantity is Z^a beta^b L^c (L = log(e/beta), 1 <= L <= 1/beta) up to absolute constants.
# "X <= (C/Z) Y" holds for large Z iff a_X < a_Y and beta^(b_X-b_Y) L^(c_X-c_Y) is bounded, that is b_X > b_Y or (b_X = b_Y and c_X <= c_Y).
from fractions import Fraction as F
class q:
    def __init__(s,a=0,b=0,c=0): s.v=(F(a),F(b),F(c))
    def __mul__(s,o): return q(*[x+y for x,y in zip(s.v,o.v)])
    def __truediv__(s,o): return q(*[x-y for x,y in zip(s.v,o.v)])
    def __pow__(s,k): return q(*[x*k for x in s.v])
def small(x,y,name,gain=None):
    d=(x/y).v; bounded=d[1]>0 or (d[1]==0 and d[2]<=0); ok=bounded and d[0]<0
    print(('ok  ' if ok else 'FAIL'),name,' X/Y = Z^%s beta^%s L^%s'%d)
    return ok
Z,b,L,one=q(1),q(0,1),q(0,0,1),q()
kap=sig=b; r=b**2; Gam=L; D=L/b; m0=L/b**2; lA=L                       # upper orders of Gamma, D, m0, log(A/eps)
th=Z*b**-4*L**3; Ms=Z**2*b**-5*L**3; Ss=Gam*Ms/sig; ls=Z/b; Mp=Z**3*b**-7*L**5
e1=Z**-3*b**14*L**-9; rho=e1/Z; e2=one/(Z*Mp); x1=Z**-9*b**21*L**-14; n1=b**-8
R=[]
R.append(small(lA*D/th,D,'L9.5: L*2^l D M/theta << 2^l D M'))
R.append(small(lA,D*Z,'L9.5: L << D*M (M>=Z)'))
R.append(small(th,b*Ms,'L9.6: theta << y'))
eta=(D/sig)**2*e1
R.append(small(eta,one,'L9.6: eta <= 1/2'))
R.append(small(D*eta*th**2,b,'L9.6: D M eta theta^2 << y'))
R.append(small(rho,e1,'(9.14): rho/eta_1 small'))
R.append(small(m0*D*lA/th,b,'L9.8: m log(A/eps) << kappa M'))
R.append(small(one,kap*Ms,'L9.8: kappa M large'))
R.append(small(D*Ss,Mp,'L9.9: D Sigma_* << M_+'))
R.append(small(D*Mp/th,Mp,'L9.9: D M_+/theta << M_+'))
R.append(small(Mp*e2,one,'L9.9: m eta_2 <= 1'))
R.append(small(L**14,ls,'L9.9: log^14 << l_* (powers of log Z are not counted)'))
R.append(small(ls,Gam*Ms*q(0,0,-1),'P9.10: 8 l_* <= Gamma M_* (Gamma >= const)'))
R.append(small(ls,sig*Ms,'P9.10: l_* << sigma M_*'))
R.append(small(x1,e2*rho,'P9.10: x_1 < eta_2 rho/8'))
eta3=b**-2*rho
R.append(small(eta3,one,'L9.11: eta <= 1/2'))
R.append(small(eta3*th**2/r,b,'L9.11: eta theta^2/r << beta'))
for nm,x in (('M_+',Mp),('D Sigma_*',D*Ss),('Gamma M_*/beta',Gam*Ms/b),('l_*/beta',ls/b),('theta/beta',th/b)):
    d=(x/n1).v; ok=d[1]>0 or (d[1]==0 and d[2]<=0); R.append(ok); print('ok  ' if ok else 'FAIL','(9.4): %s <= C(Z) beta^-8:  X beta^8 = Z^%s beta^%s L^%s'%((nm,)+d))
print('all ok' if all(R) else 'PROBLEM')
# exponents of Q (all must be < 0): lengths and kernels
E={'delta_l<=': F(-13,4),'delta_2 (j=0)':F(3,4)-2,'delta_*':F(7,8)-2,'W delta (L9.5)':1+F(1,8)-F(5,4),'W delta_* (L9.6)':-1+F(7,8),'R/delta_2 (L9.6)':-2-F(3,4),'(5/4) xi delta (L9.8)':-F(1,2)+F(1,4),'d (L9.8)':F(1,8)-2}
print('exponents of Q:',{k:str(v) for k,v in E.items()},'all negative:',all(v<0 for v in E.values()))
G={'xi delta_2':(-F(1,2)+F(3,4),F(1,4)),'w d':(F(1,8),F(1,8)),'xi delta_*':(-F(1,2)+F(7,8),F(3,8)),'w delta_2':(F(3,4),F(3,4)),'theta\' delta_* = 2 delta_2':(F(7,8)-F(1,8),F(3,4))}
print('identities:',all(x==y for x,y in G.values()))
print('x_1 = eta_2 rho / Z:',(e2*rho/Z).v==x1.v,'; exponent of L in beta(x): 14/21 =',F(14,21))
