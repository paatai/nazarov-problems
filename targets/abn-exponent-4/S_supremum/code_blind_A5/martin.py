# Curated by Paata Ivanisvili
# Martin function u_T on T (finite union of intervals): u' = +-P(x)/sqrt|prod (x-a_k)(x-b_k)|, P monic of degree m, int over each component = 0.
import numpy as np
_x,_w=np.polynomial.legendre.leggauss(80)
class Martin:
    def __init__(s,I):
        s.I=[(float(a),float(b)) for a,b in I]; m=len(s.I); s.c0=(s.I[0][0]+s.I[-1][1])/2; s.L=max((s.I[-1][1]-s.I[0][0])/2,1e-9)
        A=np.zeros((m,m)); r=np.zeros(m); ph=(np.arange(400)+.5)*np.pi/400
        for k,(a,b) in enumerate(s.I):
            x=(a+b)/2+(b-a)/2*np.cos(ph); h=s.h(k,x); y=(x-s.c0)/s.L
            for j in range(m): A[k,j]=np.mean(y**j*h)
            r[k]=-np.mean(y**m*h)
        s.q=np.append(np.linalg.solve(A,r),1.0)*s.L**m
    def h(s,k,x):
        p=np.ones_like(x)
        for i,(a,b) in enumerate(s.I):
            if i!=k: p=p*np.abs((x-a)*(x-b))
        return 1/np.sqrt(p)
    def u(s,x):
        for k,(a,b) in enumerate(s.I):
            if a<=x<=b:
                c=np.clip((x-(a+b)/2)/((b-a)/2),-1,1); f=np.arccos(c); ph=(f+np.pi)/2+(np.pi-f)/2*_x; w=(np.pi-f)/2*_w
                X=(a+b)/2+(b-a)/2*np.cos(ph); return abs(np.sum(w*np.polynomial.polynomial.polyval((X-s.c0)/s.L,s.q)*s.h(k,X)))
        return 0.0
    def m(s,n=60):
        return max(s.u(a+(b-a)*t) for a,b in s.I for t in np.linspace(.02,.98,n))
def merge(I,tol=1e-12):
    J=[list(I[0])]
    for a,b in I[1:]:
        if a-J[-1][1]<=tol: J[-1][1]=b
        else: J.append([a,b])
    return J
if __name__=='__main__':
    print('one interval, length 1: u(mid)=',Martin([(0,1)]).u(.5),' (exact 0.5)')
    rng=np.random.default_rng(5); worst=9; bad=0; n=0
    for _ in range(4000):
        m=rng.integers(2,6); L=np.exp(rng.uniform(-3,0,m)); g=np.exp(rng.uniform(-6,1,m-1)); g2=g*rng.choice([0,1,2],m-1)/2; g2=np.where(rng.random(m-1)<.4,g*rng.random(m-1),g2)
        def build(g):
            I=[];x=0
            for i in range(m): I.append((x,x+L[i])); x+=L[i]+(g[i] if i<m-1 else 0)
            return I
        T,T2=build(g),build(g2); U,U2=Martin(T),Martin(merge(T2))
        for i in range(m):
            for t in (.05,.3,.5,.7,.95):
                d=U2.u(T2[i][0]+t*L[i])-U.u(T[i][0]+t*L[i]); n+=1; worst=min(worst,d); bad+=d<-1e-9
    print('Lemma G: comparisons',n,' min of u_T2(phi x)-u_T(x) =',worst,' violations',bad)
