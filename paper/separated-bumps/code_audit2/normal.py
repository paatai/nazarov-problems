# End of Section 5 (normalization): Phi growth function with Phi(t)/t^theta nondecreasing, Phi(c)<inf, Phi*(t)=max(Phi(ct)/Phi(c),t).
# (a) Phi*(1)=1, Phi*>=t, Phi*/t^theta nondecr. (b) Phi(ct)/Phi(c)<=Phi*(t)<=Phi(ct)/c, t>=1. (c) ||u||_Phi <= c^-1 Phi(c)^(1/theta) ||u||_Phi*
import numpy as np, math, random
rng=random.Random(11); nr=np.random.default_rng(11); worst=0
def rand_phi(theta):
    # log Phi piecewise linear in log t with slopes >= theta, jumps up allowed, finite; then raise to be >= t for t>=1
    x=[-40.]; y=[-40.*theta+rng.uniform(-3,3)]; kn=[]
    while x[-1]<60:
        dx=rng.uniform(.2,8); s=rng.choice([theta,theta,1,1.5,3]); kn.append((x[-1],y[-1],s)); x.append(x[-1]+dx); y.append(y[-1]+s*dx+rng.choice([0,0,0,rng.uniform(0,6)]))
    X=np.array([k[0] for k in kn]); Y=np.array([k[1] for k in kn]); Sl=np.array([k[2] for k in kn])
    def base(lt): i=np.clip(np.searchsorted(X,lt,side='right')-1,0,len(X)-1); return Y[i]+Sl[i]*(lt-X[i])
    g=np.linspace(0,60,4001); sh=max(0,(g-base(g)).max())           # shift so that Phi(t)>=t for t>=1
    return lambda t: np.where(t>0,np.exp(np.minimum(base(np.log(np.maximum(t,1e-300)))+sh,690)),0.)
def lux(Phi,x):
    lo,hi=1e-12,1e14
    for _ in range(120):
        m=math.sqrt(lo*hi)
        if Phi(x/m).mean()<=1: hi=m
        else: lo=m
    return hi
for trial in range(400):
    th=rng.choice([.15,.3,.5,.8,1.]); Phi=rand_phi(th); c=math.exp(rng.uniform(0,6)); A=float(Phi(np.array(c))); Ps=lambda t:np.maximum(Phi(c*t)/A,t)
    t=np.exp(np.linspace(0,30,2001)); assert abs(float(Ps(np.array(1.)))-1)<1e-9 and (Phi(c*t)/A<=Ps(t)*(1+1e-9)).all() and (Ps(t)<=Phi(c*t)/c*(1+1e-9)).all()
    tt=np.exp(np.linspace(-20,30,3001)); q=np.log(Ps(tt))-th*np.log(tt); assert (np.diff(q)>=-1e-7).all()
    u=np.exp(nr.standard_normal(256)*rng.uniform(.1,4))*(nr.random(256)<rng.uniform(.02,1)); 
    if u.sum()==0: continue
    a,b=lux(Phi,u),lux(Ps,u); r=a/(A**(1/th)/c*b); worst=max(worst,r); assert r<=1+1e-6,(trial,r)
print("400 random growth functions: all statements hold; largest ratio ||u||_Phi/(c^-1 Phi(c)^(1/theta)||u||_Phi*) = %.3f"%worst)
