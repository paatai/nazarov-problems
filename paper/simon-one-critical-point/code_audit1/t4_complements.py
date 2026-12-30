# Curated by Paata Ivanisvili
# Audit check 4: Proposition 11.1 (third wave) and Proposition 11.2 (eigenvalues below -2).
import numpy as np
from scipy.linalg import eigh_tridiagonal
bump=lambda y: np.where(abs(y)<1,np.exp(1-1/np.maximum(1-y*y,1e-12)),0.0)
f1=lambda X:0.9*bump(X); f2=lambda X:0.7*bump((X-.2)/0.9)
X=np.linspace(-1.2,1.2,240001); dX=X[1]-X[0]
print("Prop 11.1: |b(e^{i(w*+eps lam)})|/eps^2 against |int beta e^{i lam x}|, lam=0 and 0.5")
for w1,w2,name in [(0.0,-np.pi/2,'right angle'),(1.0,0.2,'generic'),(0.3,0.3-2*np.pi/3,'equilateral'),(0.0,-2*np.pi/5,'pentagon side')]:
    D=w1-w2; ws=2*w1-w2; eq=abs(np.exp(3j*D)-1)<1e-9
    beta=(f1(X)**2*f2(X)+(f1(X)*f2(X)**2 if eq else 0))/abs(1-np.exp(1j*D))**2
    for lam in [0,0.5]:
        lim=abs(np.sum(beta*np.exp(1j*lam*X))*dX); out=[]
        for eps in [1/50,1/200,1/800,1/3200]:
            n=np.arange(int(-1.3/eps),int(1.3/eps)+1); al=eps*(f1(eps*n)*np.exp(-1j*w1*n)+f2(eps*n)*np.exp(-1j*w2*n)); z=np.exp(1j*(ws+eps*lam))
            a,b=1+0j,0j
            for c in al[::-1]:
                r=1/np.sqrt(1-abs(c)**2); a,b=r*(np.conj(c)*z*b+a),r*(z*b+c*a)
            out.append(abs(b)/eps**2)
        print(f"  {name:13s} lam={lam}: "+' '.join(f"{v:.5f}" for v in out)+f"   limit {lim:.5f}")
print("Prop 11.2: x_j=eta cos(mu j), 0<=j<2L. delta=eta^2 theta^2/(8 mu^2), theta=1-cos mu")
for mu,eta,L in [(0.3,0.2,20000),(0.2,0.1,60000),(0.2,0.04,100000),(0.1,0.1,100000)]:
    j=np.arange(2*L); x=eta*np.cos(mu*j); R=20000
    p=1+0.5*x[0::2]; q=x[1::2]; d=np.zeros(L+2*R); d[R:R+L]=q; e=np.ones(L+2*R-1); e[R-1:R-1+L]=p
    th=1-np.cos(mu); de=eta**2*th**2/(8*mu**2)
    ev=eigh_tridiagonal(d,e,eigvals_only=True,select='v',select_range=(-3,-2-de/3))
    print(f"  mu={mu} eta={eta} L={L}: bottom -2-{-(ev[0]+2):.4e}, delta={de:.4e}; number below -2-delta/3: {len(ev)}, divided by L*eta*mu: {len(ev)/(L*eta*mu):.4f}")
