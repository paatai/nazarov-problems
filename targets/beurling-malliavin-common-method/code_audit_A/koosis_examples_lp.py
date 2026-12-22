# Curated by Paata Ivanisvili
# Theorem 3 on Koosis' two published examples (evidence only).  Clusters at distance D from each other, Omega = M log(D/max(1,dist)) near each cluster
# (this is the profile of -log|f| at height 1 above a zero of multiplicity M that is neutralized at distance D).  A cell c with k clusters has |c| = k D.
# LP: least mass m_c of mu >= 0 on c with int log(4|c|/|x-t|) dmu(t) >= Omega.   1981 example (no multipliers): M = D.   1983 example (multipliers): M = o(D).
import numpy as np
from scipy.optimize import linprog
def mc(D,k):
    s=np.unique(np.round(2.0**np.arange(0,np.log2(D)))); off=np.concatenate([-s[::-1],[0],s]); x=(np.arange(k)[:,None]*D+D/2+off).ravel()
    x=np.unique(x[(x>=0)&(x<=k*D)]); dist=abs((x/D-np.floor(x/D)-.5)*D); g=np.log(D/np.maximum(1,dist)).clip(0)
    K=np.log(4*k*D/np.maximum(abs(x[:,None]-x[None,:]),np.exp(-1)))         # kernel averaged over unit intervals near the diagonal
    r=linprog(np.ones(len(x)),A_ub=-K,b_ub=-g,bounds=(0,None),method='highs'); return r.fun
for D,kk in ((2.0**8,(1,2,4,8,16,32)),(2.0**12,(1,2,4,8,16)),(2.0**16,(1,2,4,8,16))):
    print("D=2^%d, log D=%.1f: "%(np.log2(D),np.log(D))+", ".join("k=%d: m_c/(kM)=%.3f"%(k,mc(D,k)/k) for k in kk),flush=True)
print("m_c/|c| = (M/D)*(numbers above), and the numbers behave like const*log D/(k+const*log D).  M = D: a cell is delta-heavy up to k ~ (log D)/delta clusters.")
print("M = o(D): for large D no cell with k >= 1 clusters is delta-heavy; delta-heavy cells lie inside one cluster and have |c| = O(M/delta) = o(D).")
# summation of |c|^2/x^2 over the maximal heavy cells, D(x) = x/(3 (log x)^2) [x_p = exp(p^(1/3))]
L=np.log(10.0)*np.array([3,6,12,24,48,96,200]); lx=lambda a,b:np.linspace(a,b,200001)
def S(f,b): t=lx(np.log(1e3),b); return np.trapezoid(f(t),t)
print("1981: sum |c|^2/x^2 ~ int (D log D/x) dx/x up to 10^3,6,12,24,48,96,200:",np.round([S(lambda t:(t-np.log(3*t**2))/(3*t**2),b) for b in L],3)," (diverges like log log x)")
print("1983: sum D^2/x^2 ~ int (D/x) dx/x                                    :",np.round([S(lambda t:1/(3*t**2),b) for b in L],4)," (converges)")
