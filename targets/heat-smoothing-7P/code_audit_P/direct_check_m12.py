# Curated by Paata Ivanisvili
"""Independent check of Proposition C without any symmetry: all 2^12 points, P_s by the fast Walsh transform, p=4 (alpha=1/2)."""
import numpy as np
m=12; K=2**m; bits=(np.arange(K)[:,None]>>np.arange(m))&1; x=1-2*bits; S=x.sum(1); f=x.prod(1).astype(float); lev=bits.sum(1)
def wht(a):
    a=a.copy(); h=1
    while h<K:
        a=a.reshape(-1,2*h); u,v=a[:,:h].copy(),a[:,h:].copy(); a[:,:h]=u+v; a[:,h:]=u-v; a=a.reshape(-1); h*=2
    return a
def P(rho,g): return wht(wht(g)*rho**lev)/K
u=(S**2).astype(float); al=0.5
for rho in (0.05,0.1,0.15,0.2,0.24,0.3):
    lhs=abs(np.mean(f*P(rho,u)**al)); alt=np.sqrt(np.mean(P(rho,f*P(rho,u)**al)**2)); rhs=rho**m*np.mean(u**2)**(al/2)
    print("rho=%.2f |E f (P u)^(1/2)| = %.6e  rho^12 ||u||^(1/2) = %.6e  quotient %.4f ; with the best v: %.4f"%(rho,lhs,rhs,lhs/rhs,alt/rhs))
print("||f||_4=%g, f orthogonal to all levels <12: %s"%(np.mean(f**4)**.25,np.abs(wht(f)[lev<12]).max()==0))
