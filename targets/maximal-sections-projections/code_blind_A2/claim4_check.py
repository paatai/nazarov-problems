# Curated by Paata Ivanisvili
# Section 5: (1) kernels: 1/lambda_{1/2}(p) = 1+int(1-e^{-pr})pi dr; 1/lambda_{3/2}(p) = 1+c p+int(e^{-pr}-1+pr)Pi dr, Pi>=0. (2) identity (g-m)^2 = A^{-1}V+Gamma(m) for d=3,5 with a test function.
# (3) d=3: phi=g-m from the Volterra equation phi^2 = W-int(Delta m)^2 pi, solved forward: m increasing, phi>0 up to S=0.99.
import mpmath as mp, numpy as np
mp.mp.dps=40
pi_=lambda r: mp.e**(-2*r)*(1-mp.e**(-2*r))**(-1.5); Pi=lambda r: 1.5*pi_(r)*mp.e**(-2*r)/(1-mp.e**(-2*r)); lam=lambda al,p: mp.gamma((p+1)/2)*mp.gamma(al+.5)/(mp.gamma(.5)*mp.gamma(p/2+al+.5))
Q=lambda f: mp.quad(f,[0,.01,.1,.5,1,2,5,20,60]); c=mp.mpf(.5)+Q(lambda r: r*pi_(r))
for p in (.5,1,2,3.7): print("p=%.1f: %s | %s"%(p,mp.nstr(1/lam(.5,p)-1-Q(lambda r:(1-mp.e**(-p*r))*pi_(r)),4),mp.nstr(1/lam(1.5,p)-1-c*p-Q(lambda r:(mp.e**(-p*r)-1+p*r if r>1e-12 else (p*r)**2/2-(p*r)**3/6)*Pi(r)),4)))
# (2) g = S^2+S^3/2: m, V, A^{-1}V by multipliers
for al in (.5,1.5):
    co={2:mp.mpf(1),3:mp.mpf(.5)}; S=mp.mpf(.8); L=lambda q: lam(al,q); m=lambda x: sum(co[q]*L(q)*x**q for q in co); g=sum(co[q]*S**q for q in co)
    AV=sum(co[a]*co[b]*S**(a+b)*(1-L(a)*L(b)/L(a+b)) for a in co for b in co)
    Ga=-Q(lambda r:(m(S)-m(S*mp.e**(-r)))**2*pi_(r)) if al==.5 else Q(lambda r:(m(S)-m(S*mp.e**(-r)))**2*Pi(r)); print("alpha=%.1f: (g-m)^2 - A^{-1}V - Gamma = %s"%(al,mp.nstr((g-m(S))**2-AV-Ga,4)))
# (3) product integration in s=ln S for d=3; m(s)=a s+m1(s) before s0 (series), unknown m on a uniform grid; phi=int Delta m pi, m found by secant at each step
from series import coeffs
a,cc=coeffs(3,40); a=float(a); s0=-1.6; H=.004; back=np.arange(s0-14,s0+H/2,H); e=[float(lam(.5,2*j)) for j in range(0,41)]
m=a*back+sum(float(cc[j])*e[j]*np.exp(2*j*back) for j in range(1,41)); s=back.copy(); W=lambda s: sum(np.exp(2*j*s)/float(lam(.5,2*j)) for j in range(0,1500) if 2*j*s>-45)
R=H*np.arange(0,len(back)+500)

def J(D):                                                                                               # int_0^inf D(r) pi dr, D piecewise linear with D(0)=0: = int D' Pbar
    k=len(D); d=np.diff(D)/H;  F=lambda r: np.log(np.exp(r)+np.sqrt(np.maximum(np.exp(2*r)-1,0)))-r   # int_0^r (1-e^{-2x})^{-1/2}-1 dx
    f=F(R[:k]); return (d*np.diff(f)).sum()
from scipy.optimize import brentq
minphi=9; inc=True
while s[-1]<np.log(.99):
    sn=s[-1]+H; Wn=W(sn)
    def eq(v):
        D=v-np.append(m,v)[::-1]; ph=J(D); return ph*ph+J(D*D)-Wn if ph>0 else -Wn
    v=brentq(eq,m[-1]-.5,m[-1]+5); D=v-np.append(m,v)[::-1]; minphi=min(minphi,J(D)); inc&=v>m[-1]; m=np.append(m,v); s=np.append(s,sn)
print("d=3: forward solution up to S=%.3f, m increasing: %s, min of phi on the way: %.4f"%(np.exp(s[-1]),bool(inc),minphi))
