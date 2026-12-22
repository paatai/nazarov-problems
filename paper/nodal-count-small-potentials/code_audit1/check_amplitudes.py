# Curated by Paata Ivanisvili
# usage: check_amplitudes.py n p
# Independent test of Proposition 6.1 / Lemma 5.1(c): local two-wave form and amplitudes a_i = 2 sqrt(c_*/(2 pi |d_tau b(w_i)|)), c_* = 1/(2 period).
# Own construction: V_0 with mean b_p is applied on H_n through products in the basis T_m(theta) cos(m phi) (axis e2), Gauss-Legendre in cos(theta).
import numpy as np, sys
n,p=int(sys.argv[1]),int(sys.argv[2])
rng=np.random.default_rng(3)
from fractions import Fraction as Fr
from math import comb
def coeffs(p):
    g=[]
    for k in range(p):
        if k==0: g.append([Fr(-1,2)]); continue
        I=Fr(comb(2*k,k),4**k)/(2*k+2); a=[Fr((-1)**m*comb(k-1,m)) for m in range(k)]
        q=[Fr(0)]*(k+1)
        for m in range(k): q[m]-=a[m]*I; q[m+1]+=(2*k+1)*a[m]*I
        g.append(q)
    r=[Fr(1)]*p; c=[Fr(0)]*p
    for k in reversed(range(p)):
        c[k]=r[k]/g[k][k]; r=[r[m]-c[k]*(g[k][m] if m<=k else 0) for m in range(p)]
    return [float(x) for x in c]
c=coeffs(p)
def leg(n,x):
    # normalised Theta_m of degree n, m=0..n: recursion upward in the degree, logarithmic scaling
    s2=1-x*x; T=np.zeros((n+1,len(x))); lead=np.zeros(len(x))+.5*np.log(.5)
    for m in range(n+1):
        if m: lead=lead+.5*np.log(s2)+.5*np.log((2*m+1)/(2*m))
        a=np.zeros(len(x)); b=np.ones(len(x)); sc=lead.copy()
        for l in range(m+1,n+1):
            A=np.sqrt((4*l*l-1)/(l*l-m*m)); B=np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)) if l-1>m else 0.
            a,b=b,A*(x*b-B*a)
            if l%20==0:
                q=np.maximum(abs(a),abs(b)); q[q==0]=1; a/=q; b/=q; sc+=np.log(q)
        T[m]=np.sign(b)*np.exp(np.clip(sc+np.log(np.maximum(abs(b),1e-300)),-700,700))
    return T
x,w=np.polynomial.legendre.leggauss(n+p+6); T=leg(n,x)
# mean over C of polynomial V0: V0=(x1^2-x3^2) h(x2^2), h=sum c_k s^k (moderate p only)
h=np.polyval(c[::-1],x*x); rad=(1-x*x)*h*w
ms=np.arange(0,n+1,2); H=np.zeros((len(ms),)*2)
for i in range(len(ms)-1): H[i,i+1]=H[i+1,i]=(T[ms[i]]*T[ms[i+1]]*rad).sum()*(np.sqrt(.5) if ms[i]==0 else .5)
E,U=np.linalg.eigh(H)
b=lambda v:(v[...,0]**2-v[...,2]**2)*sum(v[...,1]**(2*k) for k in range(p))
def grad(v,s=1e-6): return np.array([(b(v+s*e)-b(v-s*e))/(2*s) for e in np.eye(3)])
def period(E0):
    # period of the flow w' = w x grad b on Gamma, a component of {b=E0}
    from scipy.integrate import solve_ivp
    w0=np.array([np.cos(.5*np.arccos(E0)),0.,np.sin(.5*np.arccos(E0))])  # theta=pi/2: b=cos 2phi
    f=lambda t,v:np.cross(v,grad(v))
    ev=lambda t,v:v[1]; ev.direction=np.sign(f(0,w0)[1])
    s=solve_ivp(f,(0,400),w0,events=ev,rtol=1e-9,atol=1e-11,max_step=.05,dense_output=False)
    ts=s.t_events[0]; ts=ts[ts>1e-3]
    # Gamma={phi=+-alpha}: crosses theta=pi/2 in this direction once per period
    return ts[0]
def psi(j,X):
    X=X/np.linalg.norm(X,axis=1)[:,None]; TT=leg(n,X[:,1])[ms]; ph=np.arctan2(X[:,2],X[:,0])
    C=np.cos(np.outer(ms,ph))/np.sqrt(np.pi); C[0]/=np.sqrt(2); return (U[:,j][:,None]*TT*C).sum(0)
def crossings(x0,E0):
    u=np.cross(x0,[0,1,0]); u/=np.linalg.norm(u); v=np.cross(x0,u); t=np.linspace(0,np.pi,20001); W=np.outer(np.cos(t),u)+np.outer(np.sin(t),v)
    g=b(W)-E0; k=np.nonzero(g[:-1]*g[1:]<0)[0]; out=[]
    for i in k:
        s=t[i]-g[i]*(t[i+1]-t[i])/(g[i+1]-g[i]); om=u*np.cos(s)+v*np.sin(s); out.append((om,abs(grad(om)@np.cross(x0,om))))
    return out
for E0 in (.3,-.55,.8):
    j=np.argmin(abs(E-E0)); e0=E[j]; per=period(e0); cs=1/(2*per); R=[]
    for x0 in (np.array([.55,.6,.58]),np.array([.35,.75,.56]),np.array([.3,.5,.81])):
        x0=x0/np.linalg.norm(x0); r1=[];
        for _ in range(12):
            x1=x0+.06*rng.normal(size=3); x1/=np.linalg.norm(x1); cr=crossings(x1,e0)
            if len(cr)!=2: continue
            f1=np.cross(x1,[0,0,1]); f1/=np.linalg.norm(f1); f2=np.cross(x1,f1); L=9/n
            z=L*np.sqrt(rng.random(300))*np.exp(2j*np.pi*rng.random(300)); Y=np.outer(z.real,f1)+np.outer(z.imag,f2); rr=np.linalg.norm(Y,axis=1)[:,None]
            X=x1*np.cos(rr)+Y/rr*np.sin(rr); val=psi(j,X); hh=1/np.sqrt(n*(n+1)); B=[]
            for om,_s in cr:
                eta=np.cross(om,x1); a=Y@eta/hh; B+= [np.cos(a),np.sin(a)]
            B=np.array(B).T; sol,res,_,_=np.linalg.lstsq(B,val,rcond=None)
            am=[np.hypot(sol[0],sol[1]),np.hypot(sol[2],sol[3])]; pr=[2*np.sqrt(cs/(2*np.pi*s)) for _,s in cr]
            r1.append([am[0]/pr[0],am[1]/pr[1],np.linalg.norm(B@sol-val)/np.linalg.norm(val),pr[0]/pr[1]])
        r1=np.array(r1); print(f'n={n} p={p} E={e0:.3f} x0={np.round(x0,2)}: measured/predicted amplitude {r1[:,0].mean():.3f}+-{r1[:,0].std():.3f}, {r1[:,1].mean():.3f}+-{r1[:,1].std():.3f}; residual {r1[:,2].mean():.3f}; predicted ratio a1/a2 {r1[:,3].mean():.2f}')
