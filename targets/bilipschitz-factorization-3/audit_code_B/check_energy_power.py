# Curated by Paata Ivanisvili
# (1) Lemma 11 / (12) of constructor_B.md for phi = phi0*H, H solves div(phi0^2 grad H)=0, tested mode by mode:
#     H = 1 + sum c_n g_n(r) cos(n t), lacunary data chosen to be as bad as possible for |log H| <= B.
# (2) Theorem 6: h_zbar = beta (z/zbar) h_z has the solution z|z|^{2k}, k=beta/(1-beta); quotient e^{-4kT}.
import numpy as np
from scipy.integrate import solve_ivp
kap=lambda s: np.where((s>0.5)&(s<2),np.exp(-1/np.clip((s-0.5)*(2-s),1e-9,None)+16/9),0.0)
def dk(s): e=1e-5; return (kap(s+e)-kap(s-e))/(2*e)
print('kappa(1), kappa\'(1):',float(kap(np.array(1.0))),float(dk(np.array(1.0))))
s=np.array([2.0**(-4*k) for k in(1,2,3)]); eps=0.2
phi0=lambda r:1+eps*sum(kap((1-r)/x) for x in s)
dphi0=lambda r:-eps*sum(dk((1-r)/x)/x for x in s)
def mode(n,rg):          # r^2 g'' + r g'(1+2 r phi0'/phi0) - n^2 g = 0 ; g=exp(p), ptilde=p' solves a Riccati equation
    r0=0.3
    f=lambda r,y:[y[1], n*n/r**2-y[1]*(1/r+2*dphi0(r)/phi0(r))-y[1]**2]
    so=solve_ivp(f,[r0,1-1e-9],[0,n/r0],t_eval=rg,rtol=1e-9,atol=1e-11,max_step=2e-4,method='LSODA')
    p=so.y[0]-so.y[0][-1]; return np.exp(p),so.y[1]*np.exp(p)
rg=np.concatenate([np.linspace(0.3,0.9,400,endpoint=False),1-np.geomspace(0.1,1e-5,1400)]); rg=np.unique(rg)
nt=8192; t=np.arange(nt)*2*np.pi/nt
for amps in({4:0.45,64:0.45},{16:0.9},{4:0.3,16:0.3,256:0.3}):
    H=np.ones((len(rg),nt)); Hr=np.zeros_like(H); Ht=np.zeros_like(H)
    for n,c in amps.items():
        g,gp=mode(n,rg); H+=c*np.outer(g,np.cos(n*t)); Hr+=c*np.outer(gp,np.cos(n*t)); Ht-=c*n*np.outer(g/rg,np.sin(n*t))
    v=np.log(H); B=abs(v).max(); G2=((Hr**2+Ht**2)/H**2).mean(axis=1)*2*np.pi*rg
    I=np.trapezoid(G2*(1-rg),rg)
    q=[]
    for x in s:
        rr=(1-rg>2*x/3)&(1-rg<4*x/3); q.append(np.trapezoid((G2*rr),rg)*x/(2*np.pi)) # upper bound for the mean of e_{k,j}^2 over j
    print(f'amps={amps}: B={B:.3f}, energy={I:.3f} <= 40B={40*B:.1f}; sum over rings of the mean e^2 <= {sum(q):.3f} <= 16B={16*B:.1f}')
for beta in(-0.6,-0.2,0.3,0.6):
    k=beta/(1-beta); R=lambda w:w*abs(w)**(2*k); w=0.7*np.exp(0.9j); e=1e-6
    fx=(R(w+e)-R(w-e))/(2*e); fy=(R(w+1j*e)-R(w-1j*e))/(2*e)
    print('beta',beta,'mu/(w/wbar)=',np.round(((fx+1j*fy)/(fx-1j*fy))/(w/np.conj(w)),8),' 1+2k=',round(1+2*k,6),' (1+b)/(1-b)=',round((1+beta)/(1-beta),6))
