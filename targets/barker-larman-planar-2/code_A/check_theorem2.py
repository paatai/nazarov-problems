# Curated by Paata Ivanisvili
# Direct geometric test of Theorem 2: chords are found by intersecting the tangent lines with the curve (1+iR(u))e^{iu}.
import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(1)
g=lambda S:2*np.arctan(S)-np.pi/2
def test(trial):
    m=np.array([2,4,6,8]); a=rng.normal(size=4)*.03/m; b=rng.normal(size=4)*.03/m
    R=lambda u:1+sum(a[i]*np.cos(m[i]*u)+b[i]*np.sin(m[i]*u) for i in range(4))
    x=lambda u:(1+1j*R(u))*np.exp(1j*u)
    def chord(v):
        # points of the curve on Re(x e^{-iv})=1; roots in u on a period, no use of formula (1.2)
        f=lambda u:(x(u)*np.exp(-1j*v)).real-1
        U=np.linspace(v-np.pi-.013,v+np.pi-.013,721); F=np.array([f(t) for t in U]); r=[brentq(f,U[i],U[i+1],xtol=1e-15) for i in range(720) if F[i]*F[i+1]<0]
        s=sorted((x(t)*np.exp(-1j*v)).imag for t in r); assert len(s)==2,len(s); return s[1]-s[0]
    def D(R,u):
        th=brentq(lambda t:t+g(R(t))-u,u-1,u+1,xtol=1e-15); return R(th)-R(u)
    Rs=lambda u:R(u-np.pi/2); e=[]
    for u in rng.uniform(0,np.pi,12): e.append(abs(chord(u+np.pi/2)-chord(u)-(D(R,u)-D(Rs,u))))
    return max(e),max(abs(chord(u+np.pi/2)-chord(u)) for u in np.linspace(0,3,7))
for t in range(4): print('random R #%d: max error of the formula %.1e  (size of the chord difference %.1e)'%(t,*test(t)))
