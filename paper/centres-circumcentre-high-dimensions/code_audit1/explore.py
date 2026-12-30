# Curated by Paata Ivanisvili
# Paper audit 1 of N121: floating point values of both sides of Lemma 2.3 and (2.13), used by soundness.py
import numpy as np, itertools, math
from scipy.special import gamma
from scipy.optimize import minimize
d=8;n=7
g8=gamma(4)/(math.sqrt(math.pi)*gamma(4.5)); vt=g8/6
Nphi=4000
phi=(np.arange(Nphi)+0.5)*(math.pi/2)/Nphi; w=(math.pi/2)/Nphi
C=np.cos(phi);S=np.sin(phi)
def lhs(c,t,y,h,kaps=(0,.2,.4,.6,.8,1.0)):
    th=t*y;m=h*t*math.sqrt(max(0,1-y*y))
    Js=[]
    for k in kaps:
        r=max(0,1-th+k*th*(y-t)-k*k*m*m);V=th*(1-k*y)*(1+k*t)
        Js.append(0.5*w*np.sum(np.maximum(t*C,k*th*C+np.sqrt(np.maximum(0,r*S*S-V*C*C)))))
    A=0.5*w*np.sum(np.maximum(c*C,np.sqrt(np.maximum(0,S*S-th))))
    D=-1
    if t>0 and th>0:
        D=0.5*w*np.sum(np.maximum(np.maximum(c*C,np.sqrt(np.maximum(0,m*m/th*S*S-th*C*C))),0.5*((c+y)*C+(m/t-math.sqrt(1-t*t)/n)*S)))
    elif t>0:
        D=0.5*w*np.sum(np.maximum(c*C,0.5*((c+y)*C+(m/t-math.sqrt(1-t*t)/n)*S)))
    return max(Js)+max(A,D),Js,A,D
def rhs(c,t):
    z=c+(c-t)/6
    mu=np.linspace(0,0.4,4001)
    N=np.sqrt((16/9)*(1-mu**2-(2/9)*(1-1.125*mu+(7*c-t)*t/8)))
    return min(z/(1-vt),np.max(np.minimum(z+mu/6,N)))
def c0(t): return 1-(1+g8-t)/7
def F(x):
    s,t,y,h=x
    t=min(max(t,0),0.9);s=min(max(s,0),1);y=min(max(y,0),1);h=min(max(h,0),1)
    c=c0(t)+s*(1-c0(t))
    return lhs(c,t,y,h)[0]-rhs(c,t)
if __name__=="__main__":
    print(g8,vt)
    rng=np.random.default_rng(1)
    best=[]
    for t in np.linspace(0,0.9,10):
        res=[]
        for s in np.linspace(0,1,6):
            for y in np.linspace(0,1,6):
                for h in np.linspace(0,1,5):
                    res.append((F((s,t,y,h)),s,t,y,h))
        res.sort();print(round(t,2),[tuple(round(float(v),4) for v in r) for r in res[:2]])
        best+=res[:3]
    best.sort()
    for b in best[:8]:
        r=minimize(F,b[1:],method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-10,maxiter=2000))
        print(r.fun,r.x)
