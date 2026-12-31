# Curated by Paata Ivanisvili
# Numerical test (evidence only): exponents of C(E,t Sigma)=1/(1-sqrt(lambda_0)) for finite unions E and two intervals Sigma, against pi|E||Sigma| and Theorem 1.2.
# lambda_0 = largest eigenvalue of P_E P_{t Sigma} P_E; Gauss-Legendre Nystroem, 45 digits; slope of log C between two values of t, corrected by (1/2) log t.
import mpmath as mp, random, time
mp.mp.dps=45; random.seed(5)
def gl(n):
    x,w=[],[]
    for i in range(1,n+1):
        z=mp.cos(mp.pi*(i-mp.mpf(1)/4)/(n+mp.mpf(1)/2))
        for _ in range(8):
            p0,p1=mp.mpf(1),z
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*z*p1-(k-1)*p0)/k
            dp=n*(z*p1-p0)/(z*z-1); z-=p1/dp
        x.append(z); w.append(2/((1-z*z)*dp*dp))
    return x,w
G={}
def C(E,S,t):
    X,W=[],[]
    for a,b in E:
        n=max(12,int(9+6*t*float(b-a)*sum(float(d-c) for c,d in S)+4*t*float(b-a)*float(S[-1][1]-S[0][0])))
        n=min(n,44); 
        if n not in G: G[n]=gl(n)
        for u,v in zip(*G[n]): X.append((a+b)/2+(b-a)/2*u); W.append(mp.sqrt((b-a)/2*v))
    N=len(X); c0=(S[0][0]+S[-1][1])/2; M=mp.matrix(N,N)
    # kernel sum over intervals, real symmetric after splitting: use the Hermitian kernel -> real 2N matrix avoided by the power method
    K=[[None]*N for _ in range(N)]
    for i in range(N):
        for j in range(i,N):
            d=X[i]-X[j]; s=mp.mpc(0)
            for a,b in S:
                L=t*(b-a); m=t*((a+b)/2-c0); s+=(L if d==0 else mp.sin(mp.pi*L*d)/(mp.pi*d))*mp.expjpi(2*m*d)
            K[i][j]=W[i]*W[j]*s; K[j][i]=mp.conj(K[i][j])
    A=mp.matrix(N,N)
    for i in range(N):
        for j in range(N): A[i,j]=(1 if i==j else 0)-K[i][j]
    # smallest eigenvalue of 1-K by inverse iteration
    v=mp.matrix([mp.mpc(random.random(),random.random()) for _ in range(N)]); LU=None
    B=A+mp.mpf(10)**(-40)*mp.eye(N); inv=mp.inverse(B); mu=None
    for it in range(60):
        w=inv*v; nr=mp.sqrt(sum(abs(z)**2 for z in w)); v=w/nr; nu=1/nr
        if mu is not None and abs(nu-mu)<1e-12*nu: break
        mu=nu
    lam=1-nu; return 1/(1-mp.sqrt(lam))
def run(E,S,ts,bound=None):
    mE=sum(float(b-a) for a,b in E); mS=sum(float(b-a) for a,b in S); L=[float(mp.log(C(E,S,t))) for t in ts]
    import math
    sl=(L[-1]-L[-2]+.5*(math.log(ts[-1])-math.log(ts[-2])))/(ts[-1]-ts[-2]); return sl/(math.pi*mE*mS)
f=lambda *a:[(mp.mpf(str(x)),mp.mpf(str(y))) for x,y in a]
t0=time.time()
print('intervals (should be 1):',round(run(f((0,1)),f((0,1)),(3,4)),4),flush=True)
for (E,S,name) in ((f((0,1)),f((0,.7),(.75,1.05)),'q=.3,k=.05,E interval'),(f((0,1)),f((0,.6),(.9,1.3)),'q=.4,k=.3'),(f((0,.8),(.85,1.05)),f((0,.7),(.75,1.05)),'both two'),(f((0,.5),(.52,1.02)),f((0,.5),(.52,1.02)),'near equal'),(f((0,.3),(.33,.93),(.98,1.08)),f((0,.75),(.80,1.05)),'three vs two')):
    print(name,'exponent/(pi|E||Sigma|) ~',round(run(E,S,(3,4)),4),' time',round(time.time()-t0),flush=True)
# Theorem 1.2: sigma_1=.6, sigma_2=.4, distances g
for g in (.5,1,2):
    S=f((0,.6),(.6+g,1+g)); print('g=',g,' exponent/pi ~',round(run(f((0,1)),S,(2.5,3.5)),4),' bound of Theorem 1.2:',round(.6+.4/(2*g),4),' time',round(time.time()-t0),flush=True)
