# Curated by Paata Ivanisvili
# paper audit 1, N121: Lemma 4.1 on random polygons; (4.14), (4.15) by numerical differentiation; sign of J''
import numpy as np, random
from mpmath import mp, mpf, sin, cos, tan, acos, atan2, sqrt, diff, pi, nstr
mp.dps=40; random.seed(5); rng=np.random.default_rng(5)
def polyJ():
    P=rng.normal(size=(9,2)); c=P.mean(0); from_hull=[]
    pts=sorted(map(tuple,P)); 
    def half(p):
        h=[]
        for q in p:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(q[0]-h[-2][0])>=0: h.pop()
            h.append(q)
        return h[:-1]
    V=np.array(half(pts)+half(pts[::-1]))           # clockwise
    d=np.roll(V,-1,0)-V; l=np.hypot(*d.T); V=V*2*np.pi/l.sum(); d=np.roll(V,-1,0)-V; l=np.hypot(*d.T)
    th=np.unwrap(np.arctan2(-d[:,1],d[:,0]))         # tangent (cos th,-sin th), normal u(th)
    b=((V+np.roll(V,-1,0))/2*l[:,None]).sum(0)/l.sum(); w=np.append(th[1:],th[0]+2*np.pi)-th
    s=(np.roll(V,-1,0)*w[:,None]).sum(0)/(2*np.pi); N=np.cumsum(l); e=np.append(th,th[0]+2*np.pi)
    G=lambda c,x:(c-x)**2*np.sin(x)-2*(c-x)*np.cos(x)-2*np.sin(x)
    return 2*np.pi*(b-s)[1], -0.5*sum(G(N[i],e[i+1])-G(N[i],e[i]) for i in range(len(l))), w.min()
print("Lemma 4.1, max error:",max(abs(x-y) for x,y,w in (polyJ() for _ in range(300))),"clockwise:",polyJ()[2]>0)
def G(c,x): return (c-x)**2*sin(x)-2*(c-x)*cos(x)-2*sin(x)
e1=e2=mpf(0); mn=mpf(10); bad=0
for _ in range(400):
    p1,p2=sorted(mpf(random.uniform(-1.57,1.57)) for _ in 'ab'); de=p2-p1
    l=2*de+random.choice([0,random.expovariate(1)]); l1=l*mpf(random.uniform(.02,.98)); l2=l-l1; n=mpf(random.uniform(-3,3)); nm=n-l1; np_=n+l2
    X=l1*cos(p1)+l2*cos(p2); Y=l1*sin(p1)+l2*sin(p2); R=sqrt(X*X+Y*Y); al=atan2(Y,X)
    def J(w):
        a=l1+w; b=l2-w; q1=al-acos((a*a+R*R-b*b)/(2*a*R)); q2=al+acos((b*b+R*R-a*a)/(2*b*R))
        return (G(nm,q1)-G(nm,-pi/2)+G(n+w,q2)-G(n+w,q1)+G(np_,pi/2)-G(np_,q2))/2
    T=tan(de/2); m=(p1+p2)/2; sg=de-sin(de)
    J1=(l1-l2)*cos(m)*sin(de/2)/2+l*sin(m)*sin(de/2)**2/cos(de/2)/2-sg*sin(m)/cos(de/2)
    rhs=l*(l-2*sg)*cos(m)+(l1-l2)*T*(l-2*sg-4*sin(de))*sin(m); J2=rhs*T/(4*l1*l2*cos(de/2)); h=min(l1,l2)*mpf(10)**-9
    d1=(J(h)-J(-h))/(2*h); d2=(J(h)-2*J(0)+J(-h))/h**2
    e1=max(e1,abs(d1-J1)/(1+abs(J1))); e2=max(e2,abs(d2-J2)/(1+abs(J2))); bad+=rhs<=0; mn=min(mn,rhs/(2*min(l1,l2)*(l-2*de+2*sin(de))*cos(m)))
print("(4.14) max rel. error",nstr(e1,3)," (4.15)",nstr(e2,3)," J''<=0:",bad," min rhs/(claimed lower bound)",nstr(mn,6))
