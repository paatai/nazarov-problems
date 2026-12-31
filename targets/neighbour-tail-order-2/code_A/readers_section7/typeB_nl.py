# Curated by Paata Ivanisvili
"""Type B with a non-linear local field: f = exp(P), P'(z) = -conj(X0) + (1+lp) z + b2 z^2 + b3 z^3, X = z - conj(P'(z)).
q = 0 is a stop: X0 = xc (1 + i kappa)/sqrt2, F(0) = 1+lp real, so e_a = 1.  Units Lambda = 1."""
import numpy as np
from scipy.integrate import solve_ivp
S2=np.sqrt(2.0)
rng=np.random.default_rng(11)
def field(xc,lp,kappa,b2,b3):
    X0=xc*(1+1j*kappa)/S2
    X=lambda z: z-np.conj(-np.conj(X0)+(1+lp)*z+b2*z*z+b3*z**3)
    F=lambda z: (1+lp)+2*b2*z+3*b3*z*z
    return X,F
def path(X,back,R,tmax):
    s=-1.0 if back else 1.0
    rhs=lambda t,v:(lambda w:[s*w.real,s*w.imag])(X(v[0]+1j*v[1]))
    ev=lambda t,v: np.hypot(v[0],v[1])-R
    ev.terminal=True
    return solve_ivp(rhs,(0,tmax),[0.0,0.0],method='DOP853',rtol=1e-11,atol=1e-14,events=ev,dense_output=True)
def piece(sol,X,F,zeta,m,back,Psi=None,n=300001):
    # locate the near-maximal window, then refine
    T=sol.t[-1]
    if back: tt=np.unique(np.concatenate([np.geomspace(1e-7,T,40001),np.linspace(1e-7,T,40001)]))
    else: tt=np.unique(np.concatenate([np.geomspace(1e-7,T,40001),np.linspace(1e-7,T,40001)]))
    v=sol.sol(tt); z=v[0]+1j*v[1]; r=-tt if back else tt
    J=(zeta*z).real-r+m*np.log(np.abs(z))
    P=J.max()
    return tt,J,P
def integrate(sol,X,F,zeta,m,back,Psi,tt,J,n=300001):
    k=np.where(J>=Psi-50)[0]
    if len(k)==0: return 0.0,0.0
    lo,hi=tt[max(k[0]-1,0)],tt[min(k[-1]+1,len(tt)-1)]
    t=np.linspace(lo,hi,n); v=sol.sol(t); z=v[0]+1j*v[1]; r=-t if back else t
    Xz=X(z); x=np.abs(Xz); c=F(z)*(Xz/x)**2; al=c.imag
    J_=(zeta*z).real-r+m*np.log(np.abs(z)); y=zeta*Xz+m*Xz/z
    E=np.exp(J_-Psi)/x*np.exp(1j*((zeta*z).imag+m*np.unwrap(np.angle(z)))); g=y*E
    lw=r-np.log(x)     # rho
    # t increases away from the stop on both sides; V(0)=0.  W = e^{rho} V, dV/dr = e^{-rho} g
    # W(r) = +- int_0^t e^{rho(t)-rho(u)} g du  (minus for the incoming side)
    dt=t[1]-t[0]; W=np.zeros(n,complex); acc=0j
    bl=np.unique(np.linspace(0,n-1,200).astype(int))
    for i0,i1 in zip(bl[:-1],bl[1:]):
        rb=lw[i0:i1+1]; er=np.exp(-(rb-rb[0])); S=er*g[i0:i1+1]; inc=.5*dt*(S[1:]+S[:-1])
        C=np.concatenate([[0],np.cumsum(inc)]); W[i0:i1+1]=(acc+C)/er; acc=W[i1]
    if back: W=-W
    q=(np.conj(W)*g).imag+np.abs(W)**2*al
    d=np.abs(E)**2*np.abs(y)**2/np.abs(y-2)**2*(y.imag+al)
    return np.trapezoid(q,dx=dt),np.trapezoid(d,dx=dt)
print("  lp    xc     kappa    zeta          m   |b2|*A_j     Q/Main   sign ok   J_in-J_ex")
bad=0; cnt=0
for tr in range(60):
    lp=rng.choice([0.0,0.01,0.1,0.5,2.0]); kappa=rng.choice([-1,1]); th=rng.uniform(0.1,np.pi/2-0.1)*rng.choice([-1,1])
    zeta=rng.uniform(1,2)*np.exp(1j*th); a,b=zeta.real,zeta.imag; m=int(rng.choice([100,400]))
    xc=S2/a*rng.uniform(1.5,6) if lp<0.02 else 10**rng.uniform(-4,0.3)
    b2=10**rng.uniform(-5,-3.3)*np.exp(2j*np.pi*rng.uniform()); b3=1e-7*np.exp(2j*np.pi*rng.uniform())
    X,F=field(xc,lp,kappa,b2,b3)
    si=path(X,True,8*m/a+200,1e5); tt,J,P=piece(si,X,F,zeta,m,True)
    if J[-1]>P-60: continue          # window not decided inside the disc
    ex=kappa*b>0
    if ex:
        so=path(X,False,8*m/abs(b)+50,200); t2,J2,P2=piece(so,X,F,zeta,m,False); Psi=max(P,P2)
    else: Psi=P; P2=-np.inf
    q,d=integrate(si,X,F,zeta,m,True,Psi,tt,J)
    if ex:
        q2,d2=integrate(so,X,F,zeta,m,False,Psi,t2,J2); q+=q2; d+=d2
    A=abs((si.sol(tt[J.argmax()]))[0]); cnt+=1; ok=q*b>0; bad+=(not ok)
    print(f"{lp:5.2f} {xc:8.1e} {kappa:3d}  {a:5.2f}{b:+5.2f}i  {m:4d}  {abs(b2)*A:9.2e}  {q/d:9.4f}   {ok}   {P-P2:9.2f}")
print("cases",cnt,"sign violations",bad)
