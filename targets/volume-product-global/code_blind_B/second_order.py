# Curated by Paata Ivanisvili
# Blind reconstruction B, evidence only.  (1) The ratio of consecutive terms k(k+n-2)|mu_k| used in Section 8, Step 2.  (2) Exponents of Sections 5, 7, 8.
# (3) The cube: degree-4 part of G by Monte Carlo against 1+(kappa_4/8)(sum u_i^4-3/(n+2)), kappa_4=-6/5, and the second-order prediction for
#     1-|IK||(IK)°|/kappa_n^2, namely n(n+4)Var(psi) for a function of degree 4.
import numpy as np
from fractions import Fraction as F
bad=0
for n in range(7,400):
    for k in range(4,2000,2): bad+=(k+2)*(k+n)*(k+1)>k*(k+n-2)*(k+n-1)
print('ratio of consecutive terms <=1 for 7<=n<400, 4<=k<2000: failures',bad)
for B in (2,41):
    k0=4*B+4; q=4*B; print('B=%d: k0=%d, exponent of |T2|_2: %s <= -B: %s;  n^{B/q-1/2}=n^%s'%(B,k0,F(1,2)-F(k0,4),F(1,2)-F(k0,4)<=-B,F(B,q)-F(1,2)))
B,p=41,20; print('Prop.10: case 1 exponent of eta',F(1-B,2),' case 2 exponent',-p)
s=F(4); print('Section 8 with eta<=n^-4: |G-1|<=n^%s, n*|phi|<=n^%s'%((1-s)/2,1+(1-s)/2))
rng=np.random.default_rng(7)
for n in (20,40,80):                                          # E over W: weight |Y|^{-1}, Y uniform in [-1,1]^n
    m=0;tot=0;d=0
    for _ in range(60):
        Y=rng.uniform(-1,1,(40000,n)); R2=(Y*Y).sum(1); a=R2**-.5; m+=(a*(Y**4).sum(1)/R2**2).sum(); d+=a.sum()
    e4=m/d-3/(n+2); vq=24*(n-1)/((n+2)**2*(n+4)*(n+6)); al=e4/vq; mu4=3/((n-1)*(n+1)); c4=al*mu4
    print('cube n=%d: |r_4|_2^2/n=%.4f; coefficient of sum u_i^4 in G: %.4f (Edgeworth: -0.15); n*(n(n+4)Var psi)=%.3f'%(n,al*al*vq/n,c4,n*n*(n+4)*c4*c4*vq))
