# Tests (not proofs) of the two quantitative inputs on the sphere:
#  (i)  lambda_m = int_{B(x,C1 M/n)} e_m^2 dsigma >= c M/n^2 for |m|<=M  (mass of low modes)
#  (ii) ||Pi_x^M Pi_y^M||^2 <= C M^2/(n sin b), and |e_m| <= sqrt2 (r/2)^m/m!, r=(n+1/2) sin(theta)
import numpy as np
from math import lgamma,log,pi
def R_all(n,th):
    """R_m(theta), m=0..n: normalised so that R_0=P_n and R_0^2+2 sum R_m^2=1"""
    s=np.sin(th); c=np.cos(th); out=np.zeros((n+1,len(th)))
    for m in range(n+1):
        # start: sqrt((2m)!)/(2^m m!) s^m, then upward recurrence in degree, normalised by sqrt((l-m)!/(l+m)!)
        a=np.exp(.5*lgamma(2*m+1)-m*log(2)-lgamma(m+1)+m*np.log(np.maximum(s,1e-300))); b=np.zeros_like(a)
        for l in range(m,n):
            a,b=((2*l+1)*c*a-np.sqrt(max(l*l-m*m,0))*b)/np.sqrt((l+1)**2-m*m),a
        out[m]=a
    return out
def wigner(n,b):
    m=np.arange(-n,n+1); jp=np.sqrt(n*(n+1)-m[:-1]*(m[:-1]+1.)); Jy=np.zeros((2*n+1,2*n+1),complex)
    Jy[np.arange(1,2*n+1),np.arange(2*n)]=-.5j*jp; Jy=Jy+Jy.conj().T
    return Jy
print('(i) min over |m|<=M of lambda_m n^2/M, disc radius 8M/n')
for n in (60,200,500):
    th=(np.arange(6000)+.5)/6000*min(np.pi,1.2); Rm=R_all(n,th); w=th[1]-th[0]
    print('   identity R_0^2+2 sum R_m^2 = 1: max error',abs(Rm[0]**2+2*(Rm[1:]**2).sum(0)-1).max())
    for M in (1,2,5,10,20):
        if 8*M/n>1.2: continue
        k=th<8*M/n; lam=2*np.pi*(Rm[:M+1][:,k]**2*np.sin(th[k])).sum(1)*w
        print(f'   n={n} M={M}: {lam.min()*n*n/M:.3f} (max {lam.max()*n*n/M:.3f})')
    r=(n+.5)*np.sin(th); bad=0
    for m in range(1,n+1,7):
        ub=np.exp(m*np.log(r/2)-lgamma(m+1)); bad+=int((abs(Rm[m])>ub*(1+1e-9)).any())
    print('   violations of |R_m| <= (r/2)^m/m!:',bad)
print('(ii) sup over b of ||Pi_x Pi_y||^2 n sin(b)/M^2 (where the bound is below 1), n=300')
n=300; ev,Q=np.linalg.eigh(wigner(n,0))
for M in (1,2,4,8):
    best=0
    for b in np.linspace(.02,np.pi-.02,240):
        idx=np.arange(n-M,n+M+1); A=Q[idx]; d=(A*np.exp(-1j*b*ev))@A.conj().T
        nr=np.linalg.norm(d,2)**2; best=max(best,nr*n*np.sin(b)/M**2 if n*np.sin(b)>M*M else 0)
    print(f'   M={M}: {best:.3f}')
