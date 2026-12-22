# Curated by Paata Ivanisvili
# Hostile audit A: P'(theta) from the Monte Carlo table of p' (virial_check.py), h=(1-|x|^2)^4.
import numpy as np, math
z3=1.2020569031595942
T=[(-.6,-1.4540),(-.5,-.9129),(-.4,-.5797),(-.3,-.3899),(-.2,-.2154),(-.1,-.0914),(.15,.1328),(.25,.1963),(.5,.3419),(1.,.5521),(2.,.8140),(3.,.9863)]
s=np.array([a for a,_ in T]+[0.]); ratio=np.array([b/(.5*math.log(1+math.pi*a/2)) for a,b in T]+[z3]); o=np.argsort(s); s,ratio=s[o],ratio[o]   # ratio to log(tau)/2; exact limit zeta(3) at 0
dp=lambda x: np.interp(x,s,ratio)*.5*np.log(1+np.pi*x/2)
q=(np.arange(200000)+.5)/200000; g=16*(1-q)**2*(4*q-1); P1=lambda th: float(np.sum(g/(2*np.pi)*dp(th*g/(2*np.pi)))*math.pi/200000)
print('ratio p\'/(log(tau)/2):',dict(zip(s.tolist(),ratio.round(3).tolist()))); print('P\'(theta):',{th:round(P1(th),4) for th in (.1,.17,.225,-.4,-.8)})
# Theorem 7 (p-p_G convex): p'(s)-log<|F^|^2>/2 must increase in s and vanish at 0; measured bulk means of |F^|^2 from virial_check.py (radius 7 for s=-0.6,-0.5, else 4.5).
W=[(-.6,-1.4540,.0979),(-.5,-.9129,.2294),(-.4,-.5797,.3918),(-.3,-.3899,.5241),(-.2,-.2154,.6987),(-.1,-.0914,.8584),(.15,.1328,1.2450),(.5,.3419,1.7884),(1.,.5521,2.5542),(2.,.8140,4.0892),(3.,.9863,5.5990)]
d=[(a,round(b-.5*math.log(c),4)) for a,b,c in W]; print('p\'(s)-log<|F^|^2>/2:',d,' increasing:',all(x[1]<y[1] for x,y in zip(d,d[1:])))
