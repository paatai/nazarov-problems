# Curated by Paata Ivanisvili
# Black box check for A_m=m T_m^4 U_m^2 on the HALF LINE: Lambda_A(J(N)) from spectral data (Jost function, eigenvalues) against
# tr[Phi_A(J(N))-Phi_A(J_0)]-a_0 sum log p_k ([NPVY,(10)]), with Phi_A, a_0 from the definition.  Also Lemma 6 and Lemma 7.
import numpy as np
from numpy.polynomial import polynomial as P, Polynomial as Po
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(7)
def TU(m):
    x=Po([0,1]); T=[Po([2.]),x]; U=[Po([0.]),Po([1.])]
    for j in range(2,m+1): T.append(x*T[-1]-T[-2]); U.append(x*U[-1]-U[-2])
    return T[m],U[m]
mom=lambda k:0. if k%2 else 2*np.prod([(2*j+1)*2./(j+2) for j in range(k//2)])  # (1/pi) int t^k sqrt(4-t^2)=2*Catalan
def Phi_a0(A):
    c=A.coef; d=[0.]*(len(c)+1)
    for k,ck in enumerate(c):                      # z*z^k - sum_{i+j=k-1} z^i * mom(j)
        d[k+1]+=ck
        for i in range(k): d[i]-=ck*mom(k-1-i)
    return Po(d).integ(), sum(ck*mom(k) for k,ck in enumerate(c))
for m in (1,2,3):
    Tm,Um=TU(m); A=m*Tm**4*Um**2; Ph,a0=Phi_a0(A); Ph4,a4=Phi_a0(Po([0,0,0,0,1.])); dif=np.r_[(Ph-Ph4(Tm)).coef,0.]
    print(f"m={m}: a_0={a0:.10f} (4m={4*m}); Phi_A-Phi(T_m) non-constant part {abs(dif[1:]).max():.1e}")
    for t in range(3):
        n=6; amp=.25 if t<2 else .6; p=1+amp*rng.uniform(-1,1,n); q=amp*rng.uniform(-1,1,n)+(0.9 if t==2 else 0)*np.eye(n)[0]   # p_1..p_{n-1}: coefficients k<N=n
        pp=np.ones(n+1); pp[1:n]=p[1:n]; N=n+3*m*6+10; J=np.diag(np.r_[q,np.zeros(N-n)])+0.; off=np.ones(N-1); off[:n-1]=pp[1:n]; J+=np.diag(off,1)+np.diag(off,-1); J0=np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1)
        def mat(P_,M_):
            R=np.zeros_like(M_)
            for c in P_.coef[::-1]: R=R@M_+c*np.eye(len(M_))
            return R
        coef=np.diag(mat(Ph,J)-mat(Ph,J0))[:N-6*m-2].sum()-a0*np.log(pp[1:n]).sum()
        def jost(z,ze):                            # Delta=(p_n P_n - zeta P_{n-1}) zeta^n, p_n=1
            a,b=0.*z,1.+0*z
            for k in range(n): a,b=b,((z-q[k])*b-(pp[k] if k>0 else 0)*a)/pp[k+1]
            return (b-ze*a)*ze**n
        f=lambda th:np.log(abs(jost(2*np.cos(th)+0j,np.exp(1j*th)))**2)*A(2*np.cos(th))*4*np.sin(th)**2/(2*np.pi)  # log(sqrt(4-x^2)/(2 pi sigma'))=log|Delta|^2
        ac=quad(f,0,np.pi,limit=800,epsabs=1e-12)[0]
        ev=0; ne=0
        for s in (1,-1):
            g=lambda ze:np.real(jost(s*(ze+1/ze)+0j,s*ze)); zs=np.linspace(1e-3,1-1e-9,40001); v=np.array([g(z) for z in zs])
            for i in np.nonzero(v[1:]*v[:-1]<0)[0]:
                z=brentq(g,zs[i],zs[i+1],xtol=1e-15); x=z+1/z; ne+=1
                ev+=quad(lambda t:A(s*t)*np.sqrt(t*t-4),2,x,epsabs=1e-13)[0]
        print(f"   J({n}): eigenvalues outside [-2,2]: {ne}; spectral side {ac+ev:.10f}  coefficient side {coef:.10f}  difference {ac+ev-coef:.1e}")
