# Curated by Paata Ivanisvili
# (A) Lemma A: convexity of F(s)=-s log Lam(1/s), one sign change; (B) Proposition B on a dense p-grid; (R) the inequality 1-xR >= (2/pi)R^2
import numpy as np, mpmath as mp
from lam import lam1
s=np.linspace(1/1.012,1/3.0,120); L=np.array([lam1(0.,1/t) for t in s]); F=-s*np.log(L); o=np.argsort(s); s,F,L=s[o],F[o],L[o]
d2=np.diff(F,2)/(s[1]-s[0])**2
i2=np.argmin(abs(s-.5))
print(f"(A) p from {1/s[-1]:.4f} to {1/s[0]:.4f}: min second difference quotient of F {d2.min():.5f}, max {d2.max():.4f}; at p=2: Lam={lam1(0.,2.):.10f}")
m=s>.5+1e-9; sg=np.sign(F[m]); print("    sign changes of F on (1/2,1):",int((np.diff(sg)!=0).sum()),"; F<0 exactly for p in",(1/s[m][sg<0]).min().round(4),"..",(1/s[m][sg<0]).max().round(4))
def M(p): return (2/np.pi)**(p/2)*(p-1)**-(p-1)
bad=0; r=[]
for p in np.concatenate([np.linspace(1.012,1.2,40),np.linspace(1.21,1.995,60)]):
    e=p-1; l=lam1(0.,p); lo=(2-p)**e*M(p); up=M(p)/(1-2*e*e-e**3) if p<=1.5 else np.inf
    if not lo<=l*(1+1e-9)<=up*(1+2e-9): bad+=1
    r.append((p,lo,l,up))
print("(B) violations of lower <= Lam <= upper on 100 values of p in [1.012,1.995]:",bad)
z=[(l/M(p)-1)/(p-1)**2 for p,lo,l,up in r]; print("    range of (Lam/M-1)/(p-1)^2 on these p:",round(min(z),4),"..",round(max(z),4),"at p =",round(r[int(np.argmax(z))][0],3))
for p in (1.012,1.05,1.09,1.15,1.2,1.5,1.9):
    e=p-1; l=lam1(0.,p); print(f"    p={p}: {(2-p)**e*M(p):.6f} <= {l:.6f} <= "+(f"{M(p)/(1-2*e*e-e**3):.6f}" if p<=1.5 else "-")+f"   (Lam/M-1)/e^2={(l/M(p)-1)/e**2:.4f}")
mp.mp.dps=40; R=lambda x: mp.sqrt(mp.pi/2)*mp.erfc(x/mp.sqrt(2))*mp.exp(x*x/2)
G=lambda x: 1-x*R(x)-2/mp.pi*R(x)**2
xs=[mp.mpf(k)/200 for k in range(1,3001)]; v=[G(x) for x in xs]
print("(R) min of G=1-xR-(2/pi)R^2 on (0,15]:",mp.nstr(min(v),5),"; G'(0)=R(0)(4/pi-1):",mp.nstr(mp.diff(G,mp.mpf(0)),8),mp.nstr(R(0)*(4/mp.pi-1),8),"; x^2 G at x=15:",mp.nstr(225*v[-1],6),", 1-2/pi=",mp.nstr(1-2/mp.pi,6))
x=mp.mpf('0.7'); g=mp.diff(G,x); RR=R(x); print("    formula for G' off the zeros: G'-[R(-1+(2/pi)xR)+(4/pi)R(1-xR)] =",mp.nstr(g-(RR*(-1)+x*(1-x*RR)+4/mp.pi*RR*(1-x*RR)),5))
with mp.workdps(30):
    from mpmath import iv
    iv.dps=30; t=iv.mpf(2)/iv.pi
    lo=lambda p: iv.exp(p/2*iv.log(t)+(p-1)*iv.log((2-p)/(p-1))); e=iv.mpf(9)/100
    print("interval arithmetic: lower(1.15) =",lo(iv.mpf(115)/100),"lower(1.2) =",lo(iv.mpf(12)/10),"upper(1.09) =",iv.exp((1+e)/2*iv.log(t)-e*iv.log(e))/(1-2*e**2-e**3))
H=lambda p: mp.quad(lambda s:(1-(1-s)**p)/s,[0,1]); print("H_p <= p:",[(p,mp.nstr(H(mp.mpf(p)),6)) for p in ('1','1.1','1.3','1.5')]," H'_1 =",mp.nstr(mp.zeta(2)-1,6))
