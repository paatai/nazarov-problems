# Curated by Paata Ivanisvili
# F=psi_0(C;.) on [-1,1], int_{-1}^1 F^2=1. kappa1 = F(1)^2/(C int_1^inf F^2) = -(log(1-lam))', kappa2 = C int_0^1 F * int_0^1 s F.
# (*) kappa1 >= kappa2 ;  stronger (J): kappa1 >= 2 kappa2  <=> int_1^inf F/s^2 >= 0.   t1 = b(1)/a(1).
import mpmath as mp
def pswf(C,N=60):
    mp.mp.dps=60
    # expand in normalized Legendre P_{2k}: tridiagonal eigenproblem
    C=mp.mpf(C); n=N
    d=[];e=[]
    for k in range(n):
        j=2*k
        d.append(j*(j+1)+C**2*mp.mpf(2*j*(j+1)-1)/((2*j+3)*(2*j-1)))
        e.append(C**2*mp.mpf((j+2)*(j+1))/((2*j+3)*mp.sqrt(mp.mpf((2*j+5)*(2*j+1)))))
    A=mp.zeros(n)
    for k in range(n):
        A[k,k]=d[k]
        if k+1<n: A[k,k+1]=e[k];A[k+1,k]=e[k]
    # inverse iteration
    sh=min(C**2/3,C)*mp.mpf('0.9')-mp.mpf(1)/10
    v=mp.matrix([mp.mpf(1)/(k+1)**2 for k in range(n)])
    for it in range(12):
        v=mp.lu_solve(A-sh*mp.eye(n),v); nr=mp.sqrt(sum(x*x for x in v)); v=v/nr
        Av=A*v; chi=sum(Av[i]*v[i] for i in range(n)); 
        if it<4: continue
        sh=chi-mp.mpf(10)**(-20)
    if v[0]<0: v=-v
    be=[v[k]*mp.sqrt(mp.mpf(4*k+1)/2) for k in range(n)]  # F=sum be_k P_{2k}
    return chi,be
def ev(be,x): 
    return sum(be[k]*mp.legendre(2*k,x) for k in range(len(be)))
print('C chi F(1)^2 1-lam kappa1 kappa2 ratio(*) ratio(J)')
for C in (0.25,0.5,1,1.5,2,3,4,6,8,12,16,24):
    chi,be=pswf(C,N=26+int(C)); n=len(be)
    F1=sum(be); I0=be[0]              # int_0^1 F = be_0
    # int_0^1 s P_{2k}(s) ds
    M1=mp.mpf(0)
    for k in range(n):
        j=2*k; # int_0^1 s P_j = (-1)^{k+1} (2k-2)!/(2^{2k} (k-1)! (k+1)!) for k>=1, 1/2 for k=0
        M1+=be[k]*(mp.mpf(1)/2 if k==0 else (-1)**(k+1)*mp.factorial(2*k-2)/(mp.mpf(2)**(2*k)*mp.factorial(k-1)*mp.factorial(k+1)))
    F0=sum(be[k]*mp.legendre(2*k,0) for k in range(n)); nu=2*be[0]/F0; lam=C*nu**2/(2*mp.pi)
    k1=2*lam*F1**2/(C*(1-lam)); k2=C*I0*M1
    print(C,mp.nstr(chi,6),mp.nstr(F1**2,5),mp.nstr(1-lam,5),mp.nstr(k1,6),mp.nstr(k2,6),mp.nstr(k1/k2,6),mp.nstr(k1/k2/2,6))
