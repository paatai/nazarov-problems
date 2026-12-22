# Curated by Paata Ivanisvili
# Audit of Theorem 2+, Step 4(b): follow the construction of the proof for arbitrary continuous levels 0<=t<h (evidence only).  Usage: python3 check_propagation.py [thin]
import sys, numpy as np
THIN='thin' in sys.argv[1:]   # levels t/h in (0.97,0.9995)
rng=np.random.default_rng(11)
def run(n,p,tries=400):
    a=rng.uniform(.5,2,n); q=p/(p-1)
    N=lambda x:(np.abs(x/a)**p).sum()**(1/p); h=lambda u:(np.abs(a*u)**q).sum()**(1/q)
    nor=lambda x:(lambda g:g/np.linalg.norm(g))(np.sign(x)*np.abs(x/a)**(p-1)/a)
    xx=lambda u:np.sign(u)*np.abs(a*u)**(q-1)*a*h(u)**(1-q)
    f=rng.normal(size=(3,n)); lo,hi=(.97,.9995) if THIN else (rng.uniform(0,.5),rng.uniform(.6,.995))
    def tau(u):
        s=np.abs(np.sin(3*(f@np.abs(u)))).mean(); return lo+(hi-lo)*s if hi>lo else lo
    worst=0; bad=0; mingain=9
    for _ in range(tries):
        x=np.abs(rng.normal(size=n)); x[:2]*=10.**rng.uniform(-6,0,2); x/=N(x); v=nor(x); steps=0
        while True:
            t=tau(v)*h(v); x=xx(v); r1=v[:2]@x[:2]; r2=v[2:]@x[2:]; Pn=N(np.r_[x[:2],0*x[2:]]); amax=1/Pn
            if amax*r1>t: break                       # end point of the arc lies in G(v) and in A_0
            eps=min(.5*(h(v)-t),r1)                    # L=t+eps, eps<2 r1
            lo_,hi_=1.,amax                             # bisection for alpha on the arc
            bet=lambda al:max(0,(1-(al*Pn)**p))**(1/p)/N(np.r_[0*x[:2],x[2:]])
            for _i in range(200):
                m=.5*(lo_+hi_)
                if m*r1+bet(m)*r2>t+eps: lo_=m
                else: hi_=m
            y=np.r_[lo_*x[:2],bet(lo_)*x[2:]]; w=nor(y)
            A,B=v[0]*y[0],v[1]*y[1]; z=v[2:]@y[2:]
            if eps>1e-13 and not (abs(t-z)<A+B and w[0]>0 and w[1]>0 and abs(N(y)-1)<1e-9): bad+=1   # smaller eps: rounding
            mingain=min(mingain,lo_); v=w; steps+=1
            if steps>100000: bad+=1; break
        worst=max(worst,steps)
    return worst,bad,mingain
for n in (3,4,6):
    for p in (1.6,2.,3.5):
        print('n=%d p=%.1f: max steps to A_0 %d, violations %d, smallest factor alpha %.4f'%((n,p)+run(n,p)))
