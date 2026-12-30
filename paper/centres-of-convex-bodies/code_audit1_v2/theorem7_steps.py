# Curated by Paata Ivanisvili
# Paper audit 1 (N121, version 2): numerical check of the steps in the proof of Theorem 7 (Section 9.3). Evidence only.
import numpy as np, math
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
q=lambda a:(math.cos(a)+a/2*math.sin(a))/(2+math.pi-2*a+4*math.sin(a/2))
r=minimize_scalar(lambda a:-q(a),bounds=(0,1),method="bounded",options={"xatol":1e-14}); a0,ka=r.x,-r.fun; de=a0/2
print("alpha0",a0,"kappa",ka,"sin(alpha0/2)<kappa<sin(alpha0):",math.sin(a0/2)<ka<math.sin(a0))
w=lambda t:math.sin(t)-ka
print("(9.3):",quad(lambda t:math.sin(a0-t)*w(t),a0/2,a0)[0])
Q=lambda th:quad(lambda t:math.sin(th-t)*w(t),a0/2,th)[0]
print("max of Q inside (alpha0/2,alpha0):",max(Q(t) for t in np.linspace(a0/2,a0,60)[1:-1]))
Qp=quad(lambda t:math.cos(a0-t)*w(t),a0/2,a0)[0]; A0=2*Qp+quad(w,a0,math.pi-a0)[0]
n=20001; th=np.linspace(-math.pi-de,de,n); W=ka-np.sin(th); hh=th[1]-th[0]; wt=np.full(n,hh); wt[0]=wt[-1]=hh/2; wt=wt*W
def J(P): return float((np.max([np.cos(th-p) for p in P],0)*wt).sum())
J0=J([0,math.pi]); print("A0-J(P0) =",A0-J0," J(0) closed form error:",J0-(2*ka*(1+math.sin(de))+math.cos(de)**2))
a=math.cos(de)**2+2*ka*math.sin(de); c=math.pi/2-de+a*math.tan(de)-2*ka/math.cos(de); print("a=%.5f c=%.5f"%(a,c))
e=0
for f in np.linspace(0,math.pi/2,40):
    v=2*ka+f*math.sin(f)+a*math.cos(f) if f<=math.pi/2-de else 4*ka+c*math.sin(f); e=max(e,abs(v-J([f,f+math.pi])))
print("max error of the closed forms of J(phi):",e)
rng=np.random.default_rng(3); best=9; bad=0; N=60000; cc=np.cos(th); ss=np.sin(th)
for k in range(N):
    p=np.sort(rng.random(3)*2*math.pi); g=np.diff(np.append(p,p[0]+2*math.pi))
    if g.max()>math.pi: continue
    v=J(p)-J0
    if v<best: best,bp=v,p
print("min over random triples of J(P)-J(P0):",best,"at",bp)
# second derivative formula
def d2(p3,p1,p2,h=1e-3): return (J([p1,p2,p3+h])-2*J([p1,p2,p3])+J([p1,p2,p3-h]))/h**2
for p1,p2,p3 in ((0.6,2.4,-1.7),(0.2,2.9,-1.2),(1.0,2.8,-2.1)):
    dp=((p1-p3)%(2*math.pi))/2; dm=((p3-p2)%(2*math.pi))/2
    def part(d,sg):
        if (p3+sg*d<=de and sg>0) or (p3-d>=-math.pi-de and sg<0): return -0.5*(ka*math.sin(d)-d*math.sin(p3))
        L=(de-p3) if sg>0 else (p3+math.pi+de)
        return -quad(lambda t:math.cos(t)*(ka-math.sin(p3+sg*t)),0,L)[0]
    print("J'' numeric %.5f formula %.5f"%(d2(p3,p1,p2),part(dp,1)+part(dm,-1)))
