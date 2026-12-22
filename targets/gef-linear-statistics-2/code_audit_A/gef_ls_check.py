# Curated by Paata Ivanisvili
# Hostile audit A of N078: numerical sanity checks (evidence only, no proof).
#  1. constants Z_p of Ghosh-Nishry (2019, Thm 6) against the functional E of the claim
#  2. exact Gaussian cost of {|F(rw)| <= exp(r^2 u(|w|)) for all w}, u radial, against E(u)
#  3. radial variational problem for h = +-(1-|w|^2)_+^3: small c, large c, h <= 0 with the endpoint c_*
# s = |w|^2, F(s) = nu_u(D(0,sqrt s)), G = F - s.  For radial u:
#   E(u) = (1/2) int (F^2/s - s) ds = (1/2) int G^2/s ds + int G ds,  -v(sqrt s) = (1/2) int_s^S G/t dt >= 0
import numpy as np, cvxpy as cp
from scipy.optimize import brentq

def E_from_F(s,F): return 0.5*np.trapezoid(F**2/s-s,s)

def part1():
    prim=lambda x: 0.0 if x==0 else 0.5*x*x*np.log(x)-0.25*x*x
    def q_of_p(p):
        if p>=np.e: return 0.0
        if p==0: return np.e
        f=lambda q:q*(np.log(q)-1)-p*(np.log(p)-1)
        return brentq(f,1,np.e) if p<1 else brentq(f,1e-12,1)
    for p in [0,0.3,0.7,1.5,2.5,4,8]:
        q=q_of_p(p); lo,hi=min(p,q),max(p,q)
        s=np.concatenate([np.linspace(1e-9,1,400001),np.linspace(1,hi+1,400001)])
        F=np.where(s<=lo,s,np.where(s<1,lo,np.where(s<hi,hi,s))); F[400001]=hi
        print(f"  p={p:.3f}: Z_p={abs(prim(q)-prim(p)):.6f}  E(u_p)={E_from_F(s,F):.6f}")

def part2(S=60.0):
    rng=np.random.default_rng(1)
    for k in range(1,5):
        n=60001; s=np.linspace(1e-9,S,n); v=np.zeros(n)
        for _ in range(k):
            c=rng.uniform(0,4); w=rng.uniform(0.2,1.0); a=rng.uniform(0.2,1.5)
            v-=a*np.maximum(0,1-((s-c)/w)**2)**2
        psi=s/2+v; t=0.5*np.log(s); x=np.linspace(1e-6,S-5,8000); T=np.empty_like(x)
        for i in range(0,len(x),500):
            T[i:i+500]=np.max(x[i:i+500][:,None]*t[None,::3]-psi[None,::3],axis=1)
        cost=2*np.trapezoid(T-(0.5*x*np.log(x)-0.5*x),x)
        ss=np.linspace(1e-4,S-6,8000); tt=0.5*np.log(ss); F=np.empty_like(ss)
        for i in range(0,len(ss),500):
            F[i:i+500]=x[np.argmax(x[None,:]*tt[i:i+500][:,None]-T[None,:],axis=1)]
        print(f"  {k} bumps: Gaussian cost {cost:.4f}   E(u) {E_from_F(ss,F):.4f}")

def solve(hp,c,S,n,power=2.0):
    s=S*np.linspace(0,1,n+1)**power; mid=(s[1:]+s[:-1])/2; ds=np.diff(s)
    G=cp.Variable(n); F=G+mid
    wl=np.log(np.maximum(s[1:],1e-300)/np.maximum(s[:-1],s[1:]*1e-12)); wl[0]=ds[0]/mid[0]
    A=np.triu(np.ones((n,n)))*wl[None,:]
    pr=cp.Problem(cp.Minimize(0.5*cp.sum(cp.multiply(wl,cp.square(G)))+cp.sum(cp.multiply(ds,G))),
        [cp.diff(F)>=0,F[0]>=0,A@G>=0,-cp.sum(cp.multiply(ds*hp(mid),G))>=c])
    pr.solve(solver=cp.CLARABEL); return pr.value

def part3():
    hp=lambda s: np.where(s<1,-3*(1-s)**2,0.0)     # h=(1-|w|^2)_+^3: max h=1, max(-Lap h)=12
    for c,S in [(1e-3,1.0),(1e-4,0.4),(1e-5,0.2),(1e-6,0.1)]:
        print(f"  h>=0, c={c:.0e}: J/(4c/A_+)={solve(hp,c,S,400)/(4*c/12):.4f}")
    for c in [0.1,1,4,16,64]:
        J=solve(hp,c,12*c+4,400,3.0); print(f"  h>=0, c={c}: J={J:.4f}  J/c^2-(log c)/2={J/c**2-0.5*np.log(c):.4f}")
    hm=lambda s: np.where(s<1,3*(1-s)**2,0.0)      # h=-(1-|w|^2)_+^3: c_*=1/4, max(-Lap h)=4
    for c in [1e-4,0.05,0.2,0.249,0.2499]:
        print(f"  h<=0, c={c}: J={solve(hm,c,3.5,400,1.0):.5f}")
    print("  e^2/4 =",np.e**2/4)
print("1. Z_p"); part1(); print("2. Gaussian cost"); part2(); print("3. variational problem"); part3()
