# Curated by Paata Ivanisvili
# Paper audit 1, addition: floating point tests of the auxiliary function in the second proof of Theorem 3
# (blind reconstruction, Section 16, b = 1). Reads only certificate.json; no code of the reader is used.
import json, numpy as np, mpmath as mp
from math import comb, pi, factorial
C=json.load(open('certificate.json')); D=C['D']; mp.mp.dps=60
K=160; r=float(eval(C['r'])); r2=float(eval(C['r2'])); J=C['J']; K0=C['K0']; lam=[1.0,float(C['lam2'])]; dl=C['del']/D
cp=pi*(1+0.7/2**.5)
def m0(a,b):                      # symbol from the kernels, first formula of Section 16
    R1=np.sqrt((a+b)**2+b*b); R2=np.sqrt((a+b)**2+a*a); return pi*((a+.7*b)/R1+(b+.7*a)/R2)/(a+b)
def Nser():                       # Taylor coefficients by the closed formula, 60 digits, circle |Y| = 1.1
    n=512; rad=mp.mpf('1.1'); vals=[]
    for j in range(n):
        Y=rad*mp.expjpi(mp.mpf(2*j)/n); z=mp.mpc(1.2,.4)
        Pi=mp.sqrt(2)*mp.sqrt(1-Y/z)*mp.sqrt(1-Y/mp.conj(z)); k=1-Y
        rho=(1+Y)/(k+Y*Y/2+Y*Pi) if abs(k+Y*Y/2+Y*Pi)>abs(k+Y*Y/2-Y*Pi) else (k+Y*Y/2-Y*Pi)/k**3
        g=k*mp.sqrt(rho)          # square root with the factor (1-Y) taken out
        vals.append((mp.sqrt(2*k+1+2*Pi)-mp.mpf('0.3')*g)/Pi/(1+mp.mpf('0.7')/mp.sqrt(2)))
    return [float(mp.re(sum(v*mp.expjpi(-mp.mpf(2*j*k)/n) for j,v in enumerate(vals))/n/rad**k)) for k in range(K+1)]
n_=Nser(); rng=np.random.default_rng(5)
err=0
for _ in range(400):
    th=rng.uniform(0,2*pi); a,b=np.cos(th),np.sin(th); Y=-2*a*b
    if abs(a+b)<1e-3 or abs(Y)>.93: continue
    err=max(err,abs(m0(a,b)/cp-sum(c*Y**k for k,c in enumerate(n_))))
print('N(Y) = m_0 sigma/c_p, largest error, |Y|<0.93: %.1e, n_0 = %.12f'%(err,n_[0]))
a_=[comb(2*k,k)/4.0**k for k in range(K+1)]
v=np.zeros((2,K+1,J+4)); v[0,0,0]=1
for k in range(1,K+1):
    if k<=K0:
        for i,c in C['v0'].get(str(k),{}).items(): v[0,k,int(i)]=c/D
        for i,c in C['v1'].get(str(k),{}).items(): v[1,k,int(i)]=c/D
        v[0,k,0]=n_[k]-v[1,k,0]; v[0,k,1]=v[0,k,0]-v[1,k,1]+lam[1]*v[1,k,0]
    else:
        v[0,k,0]=v[0,k,1]=n_[k]; v[0,k,2]=2*n_[k]-n_[k-1]+dl*a_[k]*r2**k
        for i,c in C['V'].items(): v[0,k,int(i)]=c/D*a_[k]*r**k
mn=1e9
for k in range(1,121):
    for l in (0,1):
        for i in range(0,min(2*k-1,J)+1):
            e=v[l,k,i+2]-2*lam[l]*v[l,k,i+1]+(lam[l]**2-1)*v[l,k,i]+v[l,k-1,i]; mn=min(mn,e/(a_[k]*r**k))
        for i in range(2*k,J+1):
            e=v[l,k,i+2]-2*lam[l]*v[l,k,i+1]+(lam[l]**2-1)*v[l,k,i]+v[l,k-1,i]; assert abs(e)<1e-13,(k,l,i,e)
print('(16.3): smallest scaled eps for k <= 120: %.2e (0 up to rounding is allowed)'%mn)
# potential by (16.2), real contour, t > 0
TH=np.arange(4096)*2*pi/4096; Yt=-np.sin(2*TH); A=np.array([[sum(v[l,k,i]*Yt**k for k in range(K+1)) for i in range(J+1)] for l in (0,1)])
def pot(V,W,t,which):
    S=V*np.cos(TH)+W*np.sin(TH); ct=(np.cos(TH)+np.sin(TH)); tot=0
    for l in (0,1):
        z=lam[l]*t-1j*S
        for i in range(J+1):
            p=t**i*z**(-i-1); L=lam[l]
            if which=='P': f=-((i*t**(i-1) if i else 0)*z**(-i-1)-L*(i+1)*t**i*z**(-i-2))
            elif which=='E':
                f=(i*(i-1)*t**(i-2) if i>1 else 0)*z**(-i-1)-2*L*(i+1)*(i*t**(i-1) if i else 0)*z**(-i-2)+L*L*(i+1)*(i+2)*t**i*z**(-i-3)
                f=f+(1j*ct)**2*(i+1)*(i+2)*t**i*z**(-i-3)
            elif which=='D': f=1j*ct*(i+1)*t**i*z**(-i-2)
            tot=tot+A[l,i]*f
    return float(np.real(tot.mean()*2*pi)*cp/4/pi**2)
lo=(1e9,)
for t in (0.03,0.05,0.1,0.2,0.4,0.7,1,1.5,2.5,5,20):
    for om in np.linspace(0,2*pi,121):
        V,W=np.cos(om),np.sin(om); q=pot(V,W,t,'P')*(t*t+1)**1.5/t
        if q<lo[0]: lo=(q,t,om)
print('(H1): min of P (t^2+R^2)^{3/2}/t on the grid = %.4f at t/R = %.2f, angle %.2f'%lo)
k1=lambda V,W:(-1.3*V+.3*W)/(V*V+(V-W)**2)**1.5
def bnd(V,W,which):                 # t = 0, contour theta = om + u - (i/5) sin u: only the terms with t^0 remain
    om=np.arctan2(W,V); u=np.arange(20000)*2*pi/20000; th=om+u-.2j*np.sin(u); jac=1-.2j*np.cos(u); Y=-np.sin(2*th)
    S=np.hypot(V,W)*np.cos(u-.2j*np.sin(u)); f=0
    for l in (0,1):
        A0,A1=(sum(v[l,k,q]*Y**k for k in range(K+1)) for q in (0,1))
        f=f+(A0*1j*(np.cos(th)+np.sin(th))*(-1j*S)**-2. if which=='D' else (A1-lam[l]*A0)*(-1j*S)**-2.)
    return complex((f*jac).mean()*2*pi*cp/4/pi**2)
e2=e3=0
for _ in range(40):
    om=rng.uniform(0,2*pi); V,W=np.cos(om),np.sin(om); k=.5*(k1(V,W)+k1(W,V))
    e2=max(e2,abs(bnd(V,W,'D')-k)); e3=max(e3,abs(bnd(V,W,'T')))
print('(H2): (d_v+d_w)H(.,.,0) against k on R = 1, 40 points, largest error: %.1e'%e2)
print('(H1): d_t H(.,.,0) = 0, largest value: %.1e'%e3)
low=1e9
for t in (.3,1,3):
    for _ in range(6):
        y=rng.uniform(-3,3,9); G=np.array([[pot(-a,-b,t,'E') for b in y] for a in y]); ev=np.linalg.eigvalsh((G+G.T)/2); low=min(low,ev[0]/ev[-1])
print('(H3): smallest / largest eigenvalue of (E(-y_i,-y_j,t)), 18 random sets: %.1e'%low)
