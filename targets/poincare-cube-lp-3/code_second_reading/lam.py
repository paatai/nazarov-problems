# Curated by Paata Ivanisvili
# Second reading of n207_A_audit_hostile.md, 3.1-3.3: own computation of Lam(p) and of the half-line eigenvalues lam1(a,p).
# lam1(a,p) = inf int_a^inf |f'|^p g / int_a^inf |f|^p g over f(a)=0 (g = Gaussian weight); Lam(p) = lam1(0,p).
# Inverse iteration h -> (g^{-1} int_x^inf (Ah)^{p-1} g)^{q-1} in the variable x = a+e^tau, uniform tau grid, 4th order cumulative rule
# (method and grid differ from the auditor's Gauss-Legendre panels and from the constructor's shooting).
import numpy as np
def cum(f,d):                                   # cumulative integral, 4th order; f decays at the left end
    c=np.empty(len(f)); s=np.empty(len(f)-1)
    s[1:-1]=d/24*(-f[:-3]+13*f[1:-2]+13*f[2:-1]-f[3:]); s[0]=d/2*(f[0]+f[1]); s[-1]=d/24*(f[-4]-5*f[-3]+19*f[-2]+9*f[-1])
    c[0]=f[0]; c[1:]=f[0]+np.cumsum(s); return c        # int_{-inf}^{tau0} e^tau dtau * const = f[0]
def lam1(a,p,d=0.01,XM=None,start=None,it=3000,tol=1e-13,full=False):
    q=p/(p-1); XM=XM or max(10.0,a+8.0); tau=np.arange(np.log(1e-17),np.log(XM-a),d); s=np.exp(tau); x=a+s
    g=np.exp(-(x*x-a*a)/2) if a>-3 else np.exp(-x*x/2)
    h=np.exp(-s/(p-1)) if start is None else start(s); old=0
    for k in range(it):
        F=cum(h*s,d); F/=F[-1]; psi=F**(p-1)
        fb=(psi*g*s)[::-1]; X=x[-1]; tail=psi[-1]*g[-1]/X*(1-1/X**2+3/X**4)
        I=np.empty(len(x)); c=np.empty(len(x)); c[0]=0
        st=np.empty(len(x)-1); st[1:-1]=d/24*(-fb[:-3]+13*fb[1:-2]+13*fb[2:-1]-fb[3:]); st[0]=d/24*(9*fb[0]+19*fb[1]-5*fb[2]+fb[3]); st[-1]=d/2*(fb[-2]+fb[-1])
        c[1:]=np.cumsum(st); I=(c+tail)[::-1]; u=I/g; h=u**(q-1)
        F=cum(h*s,d); N=cum(u**q*g*s,d)[-1]; D=cum(F**p*g*s,d)[-1]+F[-1]**p*g[-1]/X; L=N/D
        if abs(L-old)<tol*L: break
        old=L
    return (L,x,h,F,u) if full else L
if __name__=="__main__":
    table={1.02:.85896227,1.03:.88048860,1.05:.91667990,1.10:.98372347,1.11:.99437468,1.115:.99942781,1.1155772249:1.,1.12:1.00430969,1.15:1.03036934,1.30:1.10400083,1.50:1.12155428,1.90:1.03486937}
    for p,v in table.items():
        L=lam1(0.,p); L2=lam1(0.,p,d=.02); print(f"p={p}: Lam={L:.9f} (grid 2d: {L2:.9f}), table {v:.8f}, difference {L-v:+.1e}")
