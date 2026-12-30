# Curated by Paata Ivanisvili
"""Second order formula: e_A(lam*eta+lam^2 U)/lam^4 -> N*sum_w A(2cos w)|U^(w)-V^(w)|^2 (per period),
V = -(1/16)(cot^2(th/2)+(-1)^j tan^2(th/2))(1-cos(2 th j+2 tau))."""
import mpmath as mp, random
from t2 import energy, polymul_mp
mp.mp.dps=50
random.seed(5)
def hat(x,h):
    n=len(x); return mp.fsum(x[j]*mp.e**(-1j*mp.pi*h*j/(n//2)) for j in range(n))/n
for (l,N) in [(2,7),(3,8),(1,3),(1,4),(3,4),(1,2),(2,5)]:
    th=mp.pi*l/N; tau=mp.mpf('0.37')
    A=[mp.mpf(1)]
    for _ in range(4): A=polymul_mp(A,[-2*mp.cos(th),mp.mpf(1)])
    A=polymul_mp(A,[mp.mpf('1.3'),mp.mpf('0.4'),mp.mpf(1)])  # positive factor
    Aval=lambda y: mp.polyval(A[::-1],y)
    U=[mp.mpf(random.uniform(-1,1)) for _ in range(2*N)]
    V=[-(mp.cot(th/2)**2+(-1)**j*mp.tan(th/2)**2)*(1-mp.cos(2*th*j+2*tau))/16 for j in range(2*N)]
    for name,W in [('U=0',[mp.mpf(0)]*(2*N)),('U rand',U),('U=V',V)]:
        pred=mp.fsum(Aval(2*mp.cos(mp.pi*h/N))*abs(hat(W,h)-hat(V,h))**2 for h in range(2*N))
        vals=[]
        for lam in ['0.01','0.001']:
            L=mp.mpf(lam)
            x=[L*mp.cos(th*j+tau)+L**2*W[j] for j in range(2*N)]
            vals.append(mp.nstr(energy(x,A)/L**4,8))
        print((l,N),name,'pred per site',mp.nstr(pred,8),vals)
