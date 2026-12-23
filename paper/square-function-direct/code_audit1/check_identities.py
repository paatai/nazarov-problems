# Independent numerical checks of the identities in Sections 3, 4 and 6 (evidence only; no proof uses them).
import numpy as np, mpmath as mp
rng=np.random.default_rng(12345)

def K(u,s): 
    n=np.linalg.norm(u); return u/n**(s+1)

def sides(x,y,z):
    return np.linalg.norm(x-y),np.linalg.norm(x-z),np.linalg.norm(y-z)

def kappa2(x,y,z):
    p,q,r=sides(x,y,z)
    c=np.dot(y-x,z-x)/(p*q); return 4*(1-c*c)/r**2

def B(x,y,z):
    p,q,r=sides(x,y,z)
    return np.log(q/r)/p**2+np.log(p/r)/q**2+K(y-x,1)@K(y-z,1)+K(z-x,1)@K(z-y,1)

def beta(t,g):
    h=np.cosh(t); return t*np.sinh(t)+h-h*np.log(2*(h-g))-np.sinh(t)**2/(h-g)
def beta_n(n,t):
    h=np.cosh(t)
    if n==0: return t*np.sinh(t)-h*np.log(2*h)+1/h
    return h**(-n-1)-(n-1)/n*h**(1-n)

e1=e2=e3=e4=0; prat=np.inf
for d in (2,3,5):
    for _ in range(4000):
        x,y,z=rng.normal(size=(3,d))*np.exp(rng.normal(size=(3,1)))
        p,q,r=sides(x,y,z)
        S=B(x,y,z)+B(y,z,x)+B(z,x,y); k=kappa2(x,y,z)
        e1=max(e1,abs(S-k)/(1/min(p,q,r)**2))
        c=(y-x)@(z-x)/(p*q); t=np.log(p/q)
        e2=max(e2,abs(B(x,y,z)-beta(t,c)/(p*q))/(abs(B(x,y,z))+1/(p*q)))
        if np.cosh(t)>1.3*abs(c):
            ser=sum(c**n*beta_n(n,t) for n in range(0,400)); e3=max(e3,abs(ser-beta(t,c)))
        R=K(y-x,1)@K(z-x,1)+K(z-y,1)@K(x-y,1)+K(x-z,1)@K(y-z,1)
        e4=max(e4,abs(R-k/2)*min(p,q,r)**2)
        for s in (0.1,0.5,0.9):
            R=K(y-x,s)@K(z-x,s)+K(z-y,s)@K(x-y,s)+K(x-z,s)@K(y-z,s)
            prat=min(prat,R*max(p,q,r)**(2*s)/(2-2**s))
print("Sym B = kappa^2:",e1," B = beta/(pq):",e2," series:",e3," Sym Riesz = kappa^2/2:",e4)
print("Prat: min of Sym * L^{2s} / (2-2^s) over random triangles:",prat,"(the paper claims >= 1/2)")

# Fourier transforms of beta_n
mp.mp.dps=20
def Theta(n,tau): return mp.mpf(2)**(n-1)*abs(mp.gamma((n+1j*tau)/2))**2/mp.gamma(n)
def bh(n,tau):
    f=lambda t: (t*mp.sinh(t)-mp.cosh(t)*mp.log(2*mp.cosh(t))+1/mp.cosh(t)) if n==0 else mp.cosh(t)**(-n-1)-mp.mpf(n-1)/n*mp.cosh(t)**(1-n)
    return 2*mp.quad(lambda t: f(t)*mp.cos(tau*t),[0,1,2,4,8,16,32,60])
worst=0
for n in (0,1,2,3,4,7,12):
    for tau in (0.3,1.0,2.7,5.0):
        th=(tau**2/(1+tau**2)*Theta(1,tau) if n==0 else Theta(2,tau) if n==1 else tau**2/(n*(n-1))*Theta(n-1,tau))
        worst=max(worst,abs(bh(n,tau)-th))
print("Fourier transforms of beta_n, largest error:",mp.nstr(worst,3))
print("lower bound (4.5): min Theta_n sqrt(n) exp(3tau^2/2n) =",mp.nstr(min(Theta(n,tau)*mp.sqrt(n)*mp.exp(3*mp.mpf(tau)**2/(2*n)) for n in range(1,60) for tau in (0,0.5,1,2,3,5,8,13)),5))
