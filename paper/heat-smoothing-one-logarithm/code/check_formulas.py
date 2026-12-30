# Curated by Paata Ivanisvili
# Numerical test of the formulas of the paper as printed: (4.1)-(4.6), Lemma 3.1, Lemma 3.2, (5.2), Lemma 6.1 for vectors.
import numpy as np
rng=np.random.default_rng(2026); n=5; N=1<<n; idx=np.arange(N)
lev=np.array([bin(k).count("1") for k in range(N)]); X=1-2*((idx[:,None]>>np.arange(n))&1)
H=np.array([[(-1)**bin(a&b).count("1") for b in range(N)] for a in range(N)],float); fl=[idx^(1<<j) for j in range(n)]
P=lambda t,u:H @ (np.exp(-t*lev)*(H @ u))/N
d=lambda j,u:X[:,j]*(u-u[fl[j]])/2                               # partial_j
Lap=lambda u:sum(u-u[f] for f in fl)/2
G1=lambda u:sum(d(j,u)**2 for j in range(n)); G2=lambda u:sum(d(i,d(j,u))**2 for i in range(n) for j in range(n) if i!=j)
E=np.mean; m=dict.fromkeys(["Fp","Fpp","decomp","K","taylor","low"],-np.inf)
for _ in range(400):
    q=1+rng.random()*.999+1e-3; b=q-1; L=10**rng.uniform(-1,1.3); al=1+L; f=rng.normal(size=N)*(rng.random(N)<rng.choice([.2,1]))
    if not f.any(): f[0]=1.
    t1=rng.random(); T1=10**rng.uniform(-2,.5); T=lambda t:T1+L*(t-t1)
    def parts(t):
        h=P(t,f); return P(T(t),h*h),P(T(t),G1(h)),P(T(t),G2(h))
    F=lambda t:E(parts(t)[0]**q); u,g,k=parts(t1); e=1e-4*min(1,T1/L)
    Fp=(F(t1+e)-F(t1-e))/(2*e); Fpp=(F(t1+e)-2*F(t1)+F(t1-e))/e**2; F0=E(u**q)
    fp=-q*E(u**b*(al*Lap(u)+2*g)); fpp=q*b*E(u**(b-1)*(al*Lap(u)+2*g)**2)+q*E(u**b*(al**2*Lap(Lap(u))+4*al*Lap(g)+4*g+4*k))
    m["Fp"]=max(m["Fp"],abs(Fp-fp)/abs(fp)); m["Fpp"]=max(m["Fpp"],abs(Fpp-fpp)/abs(fpp))
    ub=u**b; Y=al/2*(b*u**(q/2-1)*Lap(u)+u**(1-q/2)*Lap(ub))+q*u**(q/2-1)*g
    K=b*E(u**(b-1)*Lap(u)**2)+(1-b)*E(Lap(u)*Lap(ub))-E(u**(1-b)*Lap(ub)**2)
    m["decomp"]=max(m["decomp"],abs(fpp-4*E(Y*Y)-al**2*K-4*q*E(ub*(g+k-g*g/u)))/abs(fpp),abs(E(u**(q/2)*Y)+fp/2)/abs(fp))
    m["K"]=max(m["K"],-K/(abs(b*E(u**(b-1)*Lap(u)**2))+1e-300)); s=1-np.exp(-2*T1)
    m["taylor"]=max(m["taylor"],np.max((g*g-u*(k+g/s))/(g*g+1e-300)))
    dd=int(rng.integers(1,n+1)); ft=H @ (np.where(lev>=dd,H @ f,0))/N; LT=np.log(np.e/T1) if T1<=1 else 1.
    if np.abs(ft).max()>1e-9:
        D=lambda t,Tt:np.log(E(P(Tt,P(t,ft)**2)**q)); h=1e-5*min(1,T1); v=-(D(t1+h,T1+LT*h)-D(t1-h,T1-LT*h))/(2*h); m["low"]=max(m["low"],(2*q*dd/np.e-v)/v)
r=[]
for p in (2.2,3.,4.):
    for _ in range(20000):
        a,c=rng.normal(size=(2,3))*rng.exponential(size=2)[:,None]; ph=lambda x:np.linalg.norm(x)**(p-2)*x; ps=lambda x:np.linalg.norm(x)**(p/2-1)*x
        r.append((a-c) @ (ph(a)-ph(c))/np.sum((ps(a)-ps(c))**2))
print("max rel. errors: F' (4.3) %.1e, F'' (4.4) %.1e, decomposition (4.6) and E u^{q/2}Y %.1e"%(m["Fp"],m["Fpp"],m["decomp"]))
print("Lemma 3.1 max(-K)/scale %.1e | Lemma 3.2 max(lhs-rhs)/lhs %.1e | (5.2) max (claimed-actual)/actual %.3f (<=0)"%(m["K"],m["taylor"],m["low"]))
print("Lemma 6.1 for vectors in R^3: quotient in [%.4f, %.4f], claimed [0.75, 2]"%(min(r),max(r)))
