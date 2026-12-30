# Curated by Paata Ivanisvili
# Audit check 6: attempts to refute Proposition 8.4. E_m(V)=int (V^{(2m)})^2+... = -8*4^{2m} I_{2m+1}, where log a(iK)=sum_j I_j K^{-2j-1}
# for -d^2/dx^2+V and dI_j/dV=g_j (diagonal of the resolvent, computed by the algebraic recursion). Minimise E_m/(||V^{(2m)}||^2+||V||_{2m+2}^{2m+2}).
import numpy as np
from scipy.optimize import minimize
n=512; L=24.0; x=(np.arange(n)-n//2)*2*L/n; h=x[1]-x[0]; k=2*np.pi*np.fft.fftfreq(n,h); kc=k.copy()
filt=(abs(k)<0.6*abs(k).max()).astype(float)
def D(f,r=1): return np.real(np.fft.ifft((1j*kc)**r*np.fft.fft(f)*filt))
def grads(V,J):
    g=[0.5*np.ones(n)]; g1=[np.zeros(n)]; g2=[np.zeros(n)]
    for j in range(1,J+1):
        s=np.zeros(n)
        for a in range(1,j): s-=g[a]*g[j-a]
        for a in range(0,j): b=j-1-a; s-= -0.5*g[a]*g2[b]+0.25*g1[a]*g1[b]+V*g[a]*g[b]
        g.append(s); g1.append(D(s)); g2.append(D(s,2))
    return g
def E_and_grad(V,m):
    J=2*m+1; dE=-8*4.0**(2*m)*grads(V,J)[J]
    # homogeneity: V_l=l^2 V(l x) -> (4m+3)E=int dE (2V+xV')
    return np.sum(dE*(2*V+x*D(V)))*h/(4*m+3),dE
# test: m=1 density
V=1.3*np.exp(-x**2)*np.sin(2*x+.3); e,_=E_and_grad(V,1); print("m=1 test:",e,np.sum(D(V,2)**2+10*V*D(V)**2+5*V**4)*h)
# solitons: E_m must be the eigenvalue term only (|a|=1): proportional to kappa^(4m+3)
for m in [1,2,3]:
    vals=[E_and_grad(-2*q*q/np.cosh(q*x)**2,m)[0]/q**(4*m+3) for q in [0.8,1.0,1.2]]; print(f"m={m}: E(soliton)/kappa^{4*m+3} =",vals)
from numpy.polynomial.hermite import hermval
def basis(M):
    B=[]
    for j in range(M):
        c=np.zeros(j+1); c[j]=1; f=hermval(x,c)*np.exp(-x*x/2); B.append(f/np.sqrt(np.sum(f*f)*h))
    return np.array(B)
rng=np.random.default_rng(1); 
for m in [1,2,3]:
    B=basis(26)
    best=9
    for trial in range(24):
        c0=rng.normal(size=26)*np.exp(-np.arange(26)/rng.uniform(2,10))*rng.uniform(.5,6)
        def fun(c):
            V=c@B; E,dE=E_and_grad(V,m); d=D(V,2*m); N=np.sum(d*d)*h+np.sum(V**(2*m+2))*h
            dN=2*D(d,2*m)+(2*m+2)*V**(2*m+1); R=E/N
            return R,(B@(dE-R*dN))*h/N
        r=minimize(fun,c0,jac=True,method='L-BFGS-B',options=dict(maxiter=300))
        if r.fun<best: best=r.fun; V=r.x@B; info=(np.sum(D(V,2*m)**2)*h,np.sum(V**(2*m+2))*h,abs(V[:20]).max())
    print(f"m={m}: smallest E/N found {best:.6f} (quadratic {info[0]:.3e}, l^(2m+2) {info[1]:.3e}, tail {info[2]:.1e})")
