# Curated by Paata Ivanisvili
# Check of (6.7) and of the Wronskian: W = b0^ b1^' - b1^ b0^' = C khat^6 with C = -1/(8 pi^2), so W(0+) = -8/pi^2, i.e. int v^2 A_* dv = -8/pi^2
# for A_* = m(A_(0,1)) A_(1,0) - m(A_(1,0)) A_(0,1).  Data: cylA.npz (written by cylA.py), power series for v < 0.6, tail ~ v^-5.
import numpy as np
from scipy.special import gammaln
D=np.load('cylA.npz'); v=D['v']; As=D['m02']*D['A0']-D['m00']*D['A2']
def series(a0,a2,n=60):
    B=lambda m,i: 0.5*np.exp(gammaln(m+.5)+gammaln(i+.5)-gammaln(m+i+1)); io=lambda m,i: 8*B(m+2,i)-8*B(m+1,i)+B(m,i)
    c=[1.0]
    for k in range(n): c.append(c[-1]*(-1.5-k)/(k+1))
    a=[a0,a2]
    for k in range(2,n): a.append(-sum(a[m]*c[k-m]*io(m,k-m) for m in range(k))/io(k,0))
    return np.array(a)
s=D['m02']*series(1,0)-D['m00']*series(0,1); k=np.arange(len(s))
inner=np.sum(s*0.6**(2*k+3)/(2*k+3)); cut=v<=8
outer=np.trapezoid(v[cut]**2*As[cut],v[cut]); vc=v[cut][-1]; tail=As[cut][-1]*vc**3/2
print("int v^2 A_* dv = %.5f (series %.5f + numerical %.5f + tail %.5f);  -8/pi^2 = %.5f"%(inner+outer+tail,inner,outer,tail,-8/np.pi**2))
print("int A_* dv = %.1e"%(np.sum(s*0.6**(2*k+1)/(2*k+1))+np.trapezoid(As[cut],v[cut])+As[cut][-1]*vc/4))
