# Curated by Paata Ivanisvili. Direct finite-difference test of (4.1): d_t G = -Lap G - 2K, d_T G = -Lap G, d_t g = -Lap g - 2G, and Lemma 1.
import numpy as np
n=6; N=1<<n; lev=np.array([bin(k).count("1") for k in range(N)]); flip=[np.arange(N)^(1<<i) for i in range(n)]
H=np.array([[(-1)**bin(a&b).count("1") for b in range(N)] for a in range(N)],float)
D=lambda i,u:(u-u[flip[i]])/2; Lap=lambda u:sum(D(i,u) for i in range(n)); P=lambda t,u:H @ (np.exp(-t*lev)*(H @ u))/N
Gam=lambda u:sum(D(i,u)**2 for i in range(n)); Gam2=lambda u:Gam(u)+sum(D(i,D(j,u))**2 for i in range(n) for j in range(n) if i!=j)
rng=np.random.default_rng(5); e=1e-5; m=[0]*4
for _ in range(50):
    f=rng.normal(size=N); t,T=rng.uniform(.01,1.5,2); u=P(t,f)
    m[0]=max(m[0],np.max(abs(Lap(u*u)-2*u*Lap(u)+2*Gam(u))),np.max(abs(2*sum(D(i,u)*D(i,Lap(u)) for i in range(n))-Lap(Gam(u))-2*Gam2(u))))
    g=lambda t,T:P(T,P(t,f)**2); G=lambda t,T:P(T,Gam(P(t,f))); K=P(T,Gam2(u))
    m[1]=max(m[1],np.max(abs((g(t+e,T)-g(t-e,T))/(2*e)+Lap(g(t,T))+2*G(t,T))))
    m[2]=max(m[2],np.max(abs((G(t+e,T)-G(t-e,T))/(2*e)+Lap(G(t,T))+2*K)))
    m[3]=max(m[3],np.max(abs((G(t,T+e)-G(t,T-e))/(2*e)+Lap(G(t,T)))))
print("Lemma 1 residual %.1e | d_t g %.1e | d_t G %.1e | d_T G %.1e (finite differences, step 1e-5)"%tuple(m))
