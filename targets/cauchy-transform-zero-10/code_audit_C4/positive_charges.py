# Curated by Paata Ivanisvili
# Audit of constructor_C4, Remark (4): positive charges m_j = 1/cosh(ju) at x_j = tanh(ju), j in Z, are in equilibrium (absolutely convergent sums);
# (C nu)^2 = sum m_j^2/(z-x_j)^2 + (M^2 - sum m_j^2)/(z^2-1): simple poles at the two limit points.
from mpmath import mp, mpf, mpc, tanh, cosh, nstr, log
mp.dps=200
for u in (log(2),mpf(1),mpf('0.3')):
    N=int(230/u); J=range(-N,N+1); x=[tanh(j*u) for j in J]; m=[1/cosh(j*u) for j in J]; n0=N
    f=[sum(m[l]/(x[j]-x[l]) for l in range(len(x)) if l!=j) for j in range(n0-8,n0+9)]
    M=sum(m); S=sum(t*t for t in m); d=[]
    for z in (mpf(2),mpc('0.3','0.7'),mpc('1.001','0.002')):
        F=sum(a/(z-b) for a,b in zip(m,x)); d.append(abs(F**2-sum((a/(z-b))**2 for a,b in zip(m,x))-(M*M-S)/(z*z-1))/abs(F**2))
    print('u=%s: M=%s, max|force| at 17 points %s; M^2-sum m^2 = %s; formula for (C nu)^2, relative errors %s'%(nstr(u,4),nstr(M,8),nstr(max(abs(t) for t in f),2),nstr(M*M-S,8),[nstr(t,2) for t in d]))
