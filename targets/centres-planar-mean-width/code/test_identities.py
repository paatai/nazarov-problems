# Curated by Paata Ivanisvili
# Sanity test (floating point, not part of the proof): identities of 8.6 and 9.1 on fine polygons, data of K_0
import math, numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
def side(k,mu,tau,n=4000):
    sg=math.sin(tau); YT=(k+sg)/2
    def th(p):
        E=YT*YT/2-mu*math.sin(p); return math.asin(k+mu+math.sqrt((k+mu)**2-k*k+2*E))
    def D(p):
        t=th(p); return math.cos(tau)-1.5*(k+sg)*math.tan(p)-math.cos(t)-quad(lambda s: mu*math.sin(s)/math.sqrt(YT*YT+2*mu*(math.sin(s)-math.sin(p))),p,t,epsabs=1e-13)[0]
    p=brentq(D,0.38,0.44,xtol=1e-15); t=th(p); pts=[(math.cos(tau),-math.sin(tau))]
    l=1.5*(k+sg)/math.cos(p); X=[pts[0][0]-l*math.sin(p),pts[0][1]+l*math.cos(p)]; pts.append(tuple(X))
    ps=np.linspace(p,t,n+1)
    for a,b in zip(ps[:-1],ps[1:]):
        f=lambda s: mu/math.sqrt(YT*YT+2*mu*(math.sin(s)-math.sin(p))); h=b-a; m=(a+b)/2
        # Simpson
        X[0]-=h/6*(f(a)*math.sin(a)+4*f(m)*math.sin(m)+f(b)*math.sin(b)); X[1]+=h/6*(f(a)*math.cos(a)+4*f(m)*math.cos(m)+f(b)*math.cos(b)); pts.append(tuple(X))
    err=math.hypot(X[0]-math.cos(t),X[1]-math.sin(t))
    for a in np.linspace(t,math.pi/2,n+1)[1:]: pts.append((math.cos(a),math.sin(a)))
    return pts,p,t,err
def body(k,mu,d):
    R,p1,t1,e1=side(k,mu,-d); Lf,p2,t2,e2=side(k,mu,d)
    V=np.array(R+[(-x,y) for x,y in Lf[::-1][1:]]); x,y=V[:,0],V[:,1]; X,Y=np.roll(x,-1),np.roll(y,-1); cr=x*Y-X*y; A=cr.sum()/2
    return dict(A=A,mx=((x+X)*cr).sum()/6,my=((y+Y)*cr).sum()/6,L=np.hypot(X-x,Y-y).sum(),p1=p1,p2=p2,err=max(e1,e2),rmax=np.hypot(x,y).max(),conv=min(a[0]*b[1]-a[1]*b[0] for a,b in zip(np.roll(V,-1,0)-V,np.roll(V,-2,0)-np.roll(V,-1,0))))
for k,mu,d in ((0.4267,0.1239,0.02),(0.4252,0.133,0.015),(0.4283,0.118,0.01)):
    b=body(k,mu,d); s,c=math.sin(d),math.cos(d); p1,p2=b['p1'],b['p2']
    f=-2/3*s-3/8*(k-s)**2*math.sin(p1-d)/math.cos(p1)+3/8*(k+s)**2*math.sin(p2+d)/math.cos(p2)+mu*(math.cos(p1-d)-math.cos(p2+d))
    print("m_x polygon %.9f formula %.9f"%(b['mx'],f),"phi1 %.5f phi2 %.5f"%(p1,p2),"closure err %.1e rmax-1 %.1e minturn %.1e"%(b['err'],b['rmax']-1,b['conv']))
b=body(0.426656871440339121785,0.123859202697953259210,0.0)
print("K0: g_y %.12f  L %.10f  A %.10f  pi*g/L %.12f  mx %.1e rmax-1 %.1e"%(b['my']/b['A'],b['L'],b['A'],math.pi*b['my']/b['A']/b['L'],b['mx'],b['rmax']-1))
