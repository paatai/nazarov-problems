# Curated by Paata Ivanisvili
# Audit of constructor_B_components, 4.5: the numbers R_c in Theorem H6 cannot be omitted.  Two discs with one end each, c_1^* = c = 3 (and c_0^* arbitrary, y_0 at oo):
# T_0 = 1/z, T_1 = beta omega/(1-c omega) = beta(omega+c omega^2+...).  Largest quotient of (4.1), i = 0, 1, for beta -> 0 and fixed N: tends to 0, so every (G_N^M) without (i) is solvable.
import numpy as np, torch
from two_discs_solve import quot, inv, C
for c in (2.2,3.):
    for N in (2,3,4,5):
        out=[]
        for beta in (1/20.,1/80.,1/320.,1/1280.):
            n=2*N+2; k=torch.arange(n,dtype=torch.float64); p0=torch.zeros(n,dtype=C); p0[0]=1; g=(c**k).to(C)            # omega/(1-c omega) = omega*g
            f1=torch.cat([torch.zeros(1,dtype=C),beta*g])[:n]; p1=torch.zeros(n,dtype=C); p1[0]=1; p1[1]=-c; f0=torch.zeros(n,dtype=C); f0[1]=beta
            out.append(max(float(quot(p0,f1,N)[-1]),float(quot(p1,f0,N)[-1])))
        print('c=%.1f N=%d, beta = 1/20, 1/80, 1/320, 1/1280: largest quotient'%(c,N),' '.join('%.3g'%q for q in out))
# The other direction, exact maps: c = 1.8 < 2.  X_0: t_0 = 1/z (omits |w| <= 1); X_1: p/(1-p)^2 = r omega/(1-omega)^2, r = 0.1, p = r(omega+2(1-r)omega^2+...) maps D into D, bounded and balanced
# (constructor_B_components, 5.1).  So (4.1) has to hold for all N with beta_1 = 0.1, R = 10.
N0=10; n=2*N0+2; K=np.arange(n+1)*1.; k=.1*K                                                                     # p = K^{-1}(r K(omega)), K(p) = p/(1-p)^2 = sum k p^k
p=np.zeros(n+1); p[1]=.1
for _ in range(n+1):                                                                                             # fixed point: p = r K(omega)(1-p)^2
    q=-p.copy(); q[0]+=1; q2=np.convolve(q,q)[:n+1]; p=np.convolve(k,q2)[:n+1]
print('p_2/p_1 = %.4f (exact 1.8)'%(p[2]/p[1]),end='; ')
for N in (1,2,3,4,6,8,10):
    m=2*N+2; one=torch.zeros(m,dtype=C); one[0]=1; f1=torch.tensor(p[:m]).to(C); p1=inv(torch.tensor(p[1:m+1]/p[1]).to(C),m); f0=torch.zeros(m,dtype=C); f0[1]=p[1]
    print('N=%d: %.4f'%(N,max(float(quot(one,f1,N)[-1]),float(quot(p1,f0,N)[-1]))),end='  ',flush=True)
print()
