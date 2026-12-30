# Curated by Paata Ivanisvili
# Sanity check of Lemma 1.1 / Lemma 1.2: positivity of J for F_eps = x + eps*psi (n = 3, functions of (x, r) plus w^2/2).
import numpy as np
def eta(s):
    out = np.zeros_like(s); m = s > -1
    out[m] = np.exp(-1.0/(s[m]+1)); return out
def deta(s):
    out = np.zeros_like(s); m = s > -1
    out[m] = np.exp(-1.0/(s[m]+1))/(s[m]+1)**2; return out
def Wfun(x, r):
    s = -r*r/2
    ss = np.maximum(s, -1.5)
    return eta(s)*(ss+2)**-0.5*np.exp(-x*x/(4*(ss+2)))
# constant c_W
rng = np.random.default_rng(1)
W0 = np.exp(-1)/np.sqrt(2)
P = rng.normal(size=(400000,2)); P /= np.linalg.norm(P,axis=1)[:,None]
rad = rng.uniform(1e-3,1,size=400000)
x = P[:,0]*rad; r = abs(P[:,1])*rad
cW = np.min((W0-Wfun(x,r))/rad**2); M = 10/cW; C1 = M*W0-1
print("c_W", cW, "M", M, "C1", C1)
# smooth concave mu: mollified min(t,0): second derivative = -bump on (-1/2,1/2)
def mu(t):
    # mu'' = -(15/8)(1-(2t)^2)^2 on |t|<1/2 ; mu'(-1/2)=1, mu'(1/2)=0 (C^2, enough for the test)
    u = np.clip(2*t,-1,1)
    F = 0.5 - (15/16)*(u - 2*u**3/3 + u**5/5)      # mu'
    # integral of mu' from -1/2
    G = -0.5 + 0.5*(0.5*(u+1) - (15/16)*((u**2-1)/2 - (u**4-1)/6 + (u**6-1)/30))
    return np.where(t<=-0.5, t, np.where(t>=0.5, G*0+(-0.5+0.5*(1.0-(15/16)*0)), G)), np.where(t<=-0.5,1,np.where(t>=0.5,0,F))
print("mu(1/2) should be 0:", mu(np.array([0.5]))[0])
def U(x, r):
    R = np.sqrt(x*x+r*r); b = M*Wfun(x,r); a = C1-np.sqrt(R)
    val = b + mu(a-b)[0]
    return np.where(R<=0.75, val, b)
X0 = 14.0
def zeta(x):
    u = np.clip(abs(x)-X0,0,1); return 1-(10*u**3-15*u**4+6*u**5)
def U1(x,r): return U(x,r)*zeta(x)
def d(f,x,r,h):
    fx=(f(x+h,r)-f(x-h,r))/(2*h); fr=(f(x,r+h)-f(x,abs(r-h)))/(2*h)
    f0=f(x,r)
    fxx=(f(x+h,r)-2*f0+f(x-h,r))/h**2; frr=(f(x,r+h)-2*f0+f(x,abs(r-h)))/h**2
    fxr=(f(x+h,r+h)-f(x+h,abs(r-h))-f(x-h,r+h)+f(x-h,abs(r-h)))/(4*h*h)
    return fx,fr,fxx,frr,fxr
def Jhat_lin(x,r,ang,h):
    # psi = w^2/2 - U1 ; w = r cos(ang)
    fx,fr,fxx,frr,fxr = d(U1,x,r,h)
    # y_perp plane basis: rhat, that ; e_w = (cos, -sin)
    c,s = np.cos(ang),np.sin(ang)
    a11 = c*c - frr; a22 = s*s - fr/r; a12 = -c*s
    lam = (a11+a22)/2+np.sqrt(((a11-a22)/2)**2+a12**2)
    return -fxx+lam
N=400000
R = 10**rng.uniform(-2.5,np.log10(18),size=N)
P = rng.normal(size=(N,3)); P/=np.linalg.norm(P,axis=1)[:,None]
x=P[:,0]*R; r=np.sqrt(P[:,1]**2+P[:,2]**2)*R; ang=np.arctan2(P[:,2],P[:,1])
h=1e-3*np.minimum(R,1)
ok = r>5*h
J=Jhat_lin(x,r,ang,h)[ok]
print("min Jhat:", J.min(), " at R,x,r:", R[ok][J.argmin()], x[ok][J.argmin()], r[ok][J.argmin()])
for lo,hi in [(0,0.05),(0.05,0.2),(0.2,0.5),(0.5,1),(1,1.5),(1.5,3),(3,18)]:
    m=(R[ok]>=lo)&(R[ok]<hi); print(lo,hi,"min Jhat",J[m].min())
