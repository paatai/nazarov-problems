# Curated by Paata Ivanisvili
# Common functions for check_circle3.py and check_line3.py: vectorized local terms h of H (circle) and H_A (line).
import numpy as np, math
from numpy.polynomial import polynomial as P
def weight(th,m):                                                      # Fourier coefficients W_{-M..M} of prod (1-cos(theta-theta_k))^{m_k}
    c=np.array([1.+0j])
    for t,k in zip(th,m):
        for _ in range(k): c=np.convolve(c,[-.5*np.exp(1j*t),1,-.5*np.exp(-1j*t)])
    return c
def Wval(c,x): M=len(c)//2; return sum(c[j+M]*np.exp(1j*j*np.asarray(x)) for j in range(-M,M+1)).real
def smul(a,b): return np.array([sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))])
def dens(al,c):
    """h(alpha_n,...,alpha_{n+M}) for n=0..N-1, alpha=0 beyond the end; H = sum"""
    M=len(c)//2; N=len(al); a=np.concatenate([al.astype(complex),np.zeros(M+1)]); f=np.zeros((M+1,N),complex)
    for s in range(M,-1,-1):
        x=a[s:s+N]; zf=np.concatenate([np.zeros((1,N)),f[:-1]]); u=np.conj(x)*zf
        if s==0:
            lg=np.zeros((M+1,N),complex)
            for k in range(1,M+1): lg[k]=u[k]-sum(j*lg[j]*u[k-j] for j in range(1,k))/k
            return -c[M].real*np.log(1-abs(x)**2)+2*sum((c[M-j]*lg[j]).real for j in range(1,M+1))
        inv=np.zeros((M+1,N),complex); inv[0]=1
        for k in range(1,M+1): inv[k]=-sum(u[i]*inv[k-i] for i in range(1,k+1))
        num=zf.copy(); num[0]=num[0]+x; f=smul(num,inv)
def H(al,c): return dens(al,c).sum()
def G(al):
    """two-sided Geronimus map, al real on 0..n-1; x on 0..n+3 (x_{2m}=2(p_m-1), x_{2m+1}=q_m)"""
    a=np.concatenate([np.zeros(4),al,np.zeros(8)]); A=lambda j:a[j+4]; J=np.arange(len(al)+4)
    return np.where(J%2==0,2*(np.sqrt((1-A(J-3))*(1-A(J-2)**2)*(1+A(J-1)))-1),(1-A(J-2))*A(J-1)-(1+A(J-2))*A(J-3))
def G2(u):                                                             # quadratic part (6.1), same indexing as G
    a=np.concatenate([np.zeros(4),u,np.zeros(8)]); A=lambda j:a[j+4]; J=np.arange(len(u)+4)
    return np.where(J%2==0,-A(J-2)**2-.25*(A(J-1)+A(J-3))**2,-A(J-2)*(A(J-1)+A(J-3)))
def Lop(u): a=np.concatenate([np.zeros(4),u,np.zeros(8)]); J=np.arange(len(u)+4); return a[J+3]-a[J+1]
def sc(k): return 0. if k%2 else math.comb(k,k//2)/(k//2+1)
def phi(A):
    d=P.polymul([0,1],A); r=np.zeros(max(len(A)-1,1))
    for k in range(1,len(A)):
        for i in range(k): r[i]+=A[k]*2*sc(k-1-i)
    return P.polyint(P.polysub(d,r)),sum(A[k]*2*sc(k) for k in range(len(A)))
def HA(x,A):
    """H_A of the two-sided matrix J_0+x, x on 0,1,2,... (finite)"""
    Ph,a0=phi(A); D=len(Ph); n=len(x)//2+1; x=np.append(x,np.zeros(2*n+2-len(x))); pad=2*D+4; N=n+2*pad
    p=np.ones(N+1); q=np.zeros(N); p[pad:pad+n]+=x[0:2*n:2]/2; q[pad:pad+n]=x[1:2*n+1:2]
    def diagpoly(p,q):
        W=2*D+1; M=np.zeros((N,W)); M[:,D]=Ph[-1]; idx=np.arange(N)[:,None]+np.arange(-D,D+1)[None]; ok=(idx>=0)&(idx<N); im=np.clip(idx,0,N-1)
        qi=np.where(ok,q[im],0); pi=np.where(ok[:,1:],p[im[:,1:]],0); pj=np.where(ok[:,:-1],p[np.clip(im[:,:-1]+1,0,N)],0)
        for c in Ph[-2::-1]: R=M*qi; R[:,1:]+=M[:,:-1]*pi; R[:,:-1]+=M[:,1:]*pj; R[:,D]+=c; M=R
        return M[:,D]
    d=diagpoly(p,q)-diagpoly(np.ones(N+1),np.zeros(N)); return d[D:N-D].sum()-a0*np.log(p[pad:pad+n]).sum()
def WA(A):                                                             # Fourier coefficients of 4 sin^2(phi) A(2cos phi)
    c=np.array([0.]); pw=np.array([1.])
    for k in A: L=(len(pw)-len(c))//2; c=np.pad(c,max(L,0))+k*np.pad(pw,max(-L,0)); pw=np.convolve(pw,[1,0,1])
    return np.convolve(c,[-1,0,2,0,-1]).astype(complex)
