# Curated by Paata Ivanisvili
# one average, exponent q>2: explicit g_0 = exp(n W(tau)), tau=|x|^2/n, W=-(B/2)(tau-tau1)^2 ; second derivative of log E(P_s g_0)^q at s=0,
# computed directly from F, F', F'' (no use of Prop. 1), against the limit formula
import numpy as np
def second(n,q,B,t0):
    a=q-1; W1=(1-1/t0)/(2*q); t1=t0+W1/B
    sd=1/np.sqrt(n*(q*B+0.5/t0**2)); t=np.linspace(max(1e-9,t0-14*sd),t0+14*sd,40001)
    W=-(B/2)*(t-t1)**2; Wp=-B*(t-t1); Wpp=-B+0*t
    lw=n*(q*W+0.5*np.log(t)-t/2)-np.log(t); lw-=lw.max(); m=np.exp(lw); m/=m.sum()
    # L f = (4 tau/n) f'' + 2(1-tau) f' ; for f=e^{cnW}: L f/f = 4 tau (cW''+c^2 n W'^2) + 2(1-tau) c n W'
    Lr=lambda c:4*t*(c*Wpp+c*c*n*Wp**2)+2*(1-t)*c*n*Wp
    A=Lr(1.0); Aa=Lr(a)
    F1=q*(m @ A); F2=q*a*(m @ A**2)+q*(m @ (A*Aa))
    lim=4*a*a*W1**2*(1+1/t0)**2/(q*B+0.5/t0**2)-8*a*(a-1)*W1**2*(1+t0)
    return (F2-F1**2)/n,lim
for q in (2.05,2.2,2.5,3.0):
    for B,t0 in ((1.0,4.0),(20.0,4.0)):
        print("q",q,"B",B,"tau0",t0,"|",[(n,round(second(n,q,B,t0)[0],4)) for n in (10,100,1000,10000,100000)],"limit",round(second(10,q,B,t0)[1],4))
# smallest n with a violation for some (B,t0) on a grid
for q in (2.5,3.0,4.0,6.0):
    for n in range(1,400):
        v=min(second(n,q,B,t0)[0] for B in (.05,.1,.2,.5,1,2,5,10) for t0 in (.05,.1,.2,.5,2,4,8,16,40))
        if v<-1e-9: print("q",q,"smallest n found",n,"value",v); break
