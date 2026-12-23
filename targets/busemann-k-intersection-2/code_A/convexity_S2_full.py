# Curated by Paata Ivanisvili
# n=3, full (non-zonal) even functions on S^2: test convexity in s of
# Psi_K(s)=log||Lambda_s rho_K^{3-s}||_{3/s} on (0,3/2], and (H): E_mu[(log U)''] >= 0.
import numpy as np
from scipy.special import sph_harm_y
rng=np.random.default_rng(123)
Lmax=36  # even degrees up to Lmax
nt=56;np_=112
x,wx=np.polynomial.legendre.leggauss(nt)
phi=2*np.pi*np.arange(np_)/np_
th=np.arccos(x)
TH,PH=np.meshgrid(th,phi,indexing='ij')
W=np.outer(wx/2,np.full(np_,1/np_)).ravel()   # normalized measure
B=[];deg=[]
for l in range(0,Lmax+1,2):
    for m in range(-l,l+1):
        Y=sph_harm_y(l,abs(m),TH,PH)
        R=np.sqrt(2)*(Y.real if m>0 else Y.imag) if m!=0 else Y.real
        B.append((R*np.sqrt(4*np.pi)).ravel());deg.append(l)
B=np.array(B);deg=np.array(deg)
G=(B*W)@B.T
print("orthonormality error",np.abs(G-np.eye(len(B))).max())
BW=B*W
def mult(s,n=3):
    j=deg//2; J=j.max()
    r=(np.arange(J)+s/2)/(np.arange(J)+(n-s)/2)
    m=np.concatenate([[1.0],np.cumprod(-r)])
    return m[j]
def U(rho,s): return B.T@(mult(s)*(BW@rho**(3-s)))
def Psi(rho,s):
    q=3/s; u=np.abs(U(rho,s)); lu=np.log(u+1e-300); m=(q*lu).max()
    return (m+np.log((W*np.exp(q*lu-m)).sum()))/q-(3-s)/3*np.log((W*rho**3).sum())
ss=np.linspace(0.06,1.5,25);h=ss[1]-ss[0]
worst=1e9;worstH=1e9;mx=-1e9;cnt=0;neg=0
for tr in range(120):
    c=np.zeros(len(deg)); sel=(deg>0)&(deg<=rng.choice([4,6,8]))
    c[sel]=rng.normal(size=sel.sum())
    g=B.T@c; g=g/np.abs(g).max()*rng.uniform(0.1,0.8)
    rho=np.exp(g)
    tail=np.abs(BW@rho**3)[deg>=Lmax-2].max()/np.abs(BW@rho**3).max()
    if tail>1e-6: continue
    v=np.array([Psi(rho,s) for s in ss])
    worst=min(worst,np.diff(v,2).min()/h**2); mx=max(mx,v.max()); cnt+=1
    for s in [0.3,0.8,1.2]:
        d=1e-3; q=3/s
        Up,Um,U0=[U(rho,t) for t in (s+d,s-d,s)]
        if U0.min()<=0 or Up.min()<=0 or Um.min()<=0: neg+=1;continue
        l2=(np.log(Up)-2*np.log(U0)+np.log(Um))/d**2
        mu=W*U0**q; mu/=mu.sum()
        worstH=min(worstH,(mu*l2).sum())
print("bodies",cnt,"min second derivative of Psi on (0.06,1.5): %.4f"%worst,"max Psi %.2e"%mx)
print("(H) min of E_mu[(log U)''] at s=0.3,0.8,1.2: %.4f"%worstH,"(U not positive in %d cases)"%neg)
