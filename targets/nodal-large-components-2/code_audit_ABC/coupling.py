# Curated by Paata Ivanisvili
# rms difference of f_n (sphere of radius N=(n(n+1))^{1/2}) and the plane wave F with the same coefficients, at distance r
import numpy as np
def bess(r,kmax):
    J=np.zeros(kmax+2); J[kmax]=1e-200
    for k in range(kmax,0,-1):
        J[k-1]=2*k/r*J[k]-J[k+1]
        if abs(J[k-1])>1e100: J/=1e100
    J/=np.max(np.abs(J)); s=np.sqrt(J[0]**2+2*np.sum(J[1:]**2)); J/=s
    return J if J[kmax-5]>=0 else -J
def leg(r,n,kmax):
    N=np.sqrt(n*(n+1.0)); th=r/N; ct=1/np.tan(th)
    R=np.zeros(kmax+2); R[kmax]=1e-200
    for k in range(kmax,0,-1):
        R[k-1]=(2*k*ct*R[k]-np.sqrt((n-k)*(n+k+1.0))*R[k+1])/np.sqrt((n+k)*(n-k+1.0))
        if abs(R[k-1])>1e100: R/=1e100
    R/=np.max(np.abs(R)); s=np.sqrt(R[0]**2+2*np.sum(R[1:]**2)); R/=s
    return R if R[kmax-5]>=0 else -R
print("columns: r, n, rms(F-f_n), rms*n^2/r^3")
for n in (2000,20000,200000):
    for r in (1.0,2.0,5.0,10.0,20.0,40.0,80.0,160.0):
        if r**3>n*n/20: continue
        kmax=int(1.3*r+60)
        J=bess(r,kmax); R=leg(r,n,kmax)
        d=J-R
        rms=np.sqrt(d[0]**2+2*np.sum(d[1:]**2))
        print(f"{r:7.1f} {n:8d} {rms:.4e} {rms*n*n/r**3:.4f}")
