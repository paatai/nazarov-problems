# Curated by Paata Ivanisvili
# Sigma an interval: A(h) = pi|Sigma| max u_S, S = S' u (S''+h). u_S' = P/sqrt|prod(x-e_i)|, P monic of degree M, integral 0 over each component.
# With x = m + r cos(t) on a component, P/sqrt(rest) = sum a_k cos(kt), a_0 = 0, and |u| = |sum a_k sin(kt)/k|.
import numpy as np, sys, time
K=96; TH=(np.arange(K)+.5)*np.pi/K; CN=np.cos(TH); C=np.cos(np.outer(np.arange(K),TH))
class US:
    def __init__(s,I):
        I=np.array(I,float); M=len(I); s.I=I; s.m=I.mean(1); s.r=(I[:,1]-I[:,0])/2; x0=I.mean(); X=s.m[:,None]+s.r[:,None]*CN[None,:]; q=np.ones_like(X)
        for i in range(M):
            for k in range(M):
                if k!=i: q[i]*=np.abs((X[i]-I[k,0])*(X[i]-I[k,1]))
        w=1/np.sqrt(q); D=np.array([[np.mean(w[i]*(X[i]-x0)**d) for d in range(M+1)] for i in range(M)])
        cf=np.append(np.linalg.solve(D[:,:M],-D[:,M]),1.); s.a=(2/K)*(w*sum(cf[d]*(X-x0)**d for d in range(M+1))) @ C.T
    def val(s,i,x):
        t=np.arccos(np.clip((np.atleast_1d(x)-s.m[i])/s.r[i],-1,1)); k=np.arange(1,K); return np.abs(np.sin(np.outer(t,k)) @ (s.a[i,1:]/k))
    def mx(s):
        b=(0,0,0)
        for i in range(len(s.I)):
            t=np.linspace(0,np.pi,201)[1:-1]
            for _ in range(5):
                v=s.val(i,s.m[i]+s.r[i]*np.cos(t)); j=int(np.argmax(v)); d=t[1]-t[0]; top=(v[j],i,s.m[i]+s.r[i]*np.cos(t[j])); t=np.linspace(t[j]-d,t[j]+d,21); t=t[(t>0)&(t<np.pi)]
            b=max(b,top)
        return b
if __name__=="__main__":
    print("check: one interval",US([(0,2.)]).mx()[0],"(1);  far apart",US([(0,2.),(1e3,1e3+1)]).mx()[0],"(1+O(1e-6))",flush=True)
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); bad=np.zeros(4,int); worst=np.zeros(4); n=0; t0=time.time(); ex=None
    for it in range(N):
        def rnd(M):
            L=rng.uniform(.05,1,M); o=[];x=0.
            for k in range(M):
                o.append((x,x+L[k])); x+=L[k]+rng.uniform(.02,.6)*rng.choice([1,.2])
            return o,o[-1][1]
        S1,l1=rnd(int(rng.integers(1,4))); S2,l2=rnd(int(rng.integers(1,4))); S1=[(a-l1,b-l1) for a,b in S1]
        i=int(rng.integers(len(S1))); x=S1[i][0]+rng.uniform(.05,.95)*(S1[i][1]-S1[i][0])
        for h in [.03,.1,.3,1.,3.]:
            t=.1*h; V=[US(S1+[(a+q,b+q) for a,b in S2]) for q in (h-t,h,h+t)]
            for k,v in enumerate([[o.mx()[0] for o in V],[o.val(i,x)[0] for o in V]]):
                d=(v[0]+v[2]-2*v[1])/t**2*h**2/v[1]; m=(v[2]-v[0])/(2*t)*h/v[1]
                bad[2*k]+=d<-1e-7; bad[2*k+1]+=m>1e-9
                if d<worst[2*k]: worst[2*k]=d; ex=(S1,S2,h,k,x) 
                worst[2*k+1]=max(worst[2*k+1],m)
        n+=5
    print("tests",n,"| max u: not convex",bad[0],"min scaled 2nd diff %.2e"%worst[0],", increasing",bad[1],"| u(x): not convex",bad[2],"%.2e"%worst[2],", increasing",bad[3],"%.1e"%worst[3],"|",round(time.time()-t0),"s")
    print("worst example",ex)
