# Curated by Paata Ivanisvili
# Hostile audit of constructor_A4.md, evidence only.
# (1) Lemma 3: int_0^oo beta_1 dt <= 6r/c     (2) Lemma 4: k_N(y) <= N(E_1(z)+min(1,1/z)), z=c_1 N y; int_{z<=eps}k_N dy <= (eps/c_1)(3+log(1/eps)); k_N<=2N/eps for z>=eps
# (3) Lemma 4 (2): the density of xi' under |g|dsigma is the indicator of |xi-c_1|<=|g|/2, and this interval lies in |xi|<=sqrt S
# (4) Lemma 2(i): int_O|v-v_*|p_n f_* >= (1/8) int_O f for axisymmetric f on O={1<|v_perp|<2,1<xi<2}, every v in V_n
# (5) Section 3(d): Jacobians (1-+sigma.g/|g|)/8 and injectivity of v_*->v', v_*->v'_*    (6) kernel of entry 378: int|g.w|Phi dw = 2 pi |g| mean of Phi over sigma
# (7) the fixed-point structure of Lemma 4 on a model: rho(x)<=A+sum_+- int C rho(x+-y)k_N(y)dy with total mass of small intervals small
import numpy as np, math
from scipy.special import exp1
from scipy.integrate import quad
rng=np.random.default_rng(1834)
w=0
for r in (.3,1/120,1e-3):
    for c in (.4,1.):
        t=np.exp(np.linspace(math.log(1e-8*r/c),math.log(300*r/c),4000)); x=np.exp(np.linspace(math.log(r*1e-7),math.log(r),2500)); ys=np.clip(1/(c*t[:,None]),1/r,1/x[None,:]); w=max(w,np.trapezoid(2*np.trapezoid(ys*np.exp(-c*ys*t[:,None]),x,axis=1),t)/(6*r/c))
print(f'(1) int beta_1 dt/(6r/c) <= {w:.3f}')
a=b=d=0
for _ in range(300):
    N=10**rng.uniform(0,5); c1=10**rng.uniform(-3,1); z=10**rng.uniform(-6,2); y=z/(c1*N); k=N*quad(lambda u: math.exp(-u)/u,z,z+60,limit=300)[0]+(1-math.exp(-z))/(c1*y); a=max(a,k/(N*(exp1(z)+min(1,1/z)))); e=10**rng.uniform(-6,-1e-3)
    b=max(b,(quad(lambda q: exp1(q)+(1-math.exp(-q))/q,0,e,limit=300)[0])/(e*(3+math.log(1/e)))); d=max(d,(exp1(e)+1)*e/2)
print(f'(2) k_N/bound <= {a:.3f}, integral/bound <= {b:.3f}, k_N eps/(2N) <= {d:.3f}')
v=rng.normal(size=(200000,3))*np.exp(rng.normal(0,2,(200000,1))); q=rng.normal(size=(200000,3))*np.exp(rng.normal(0,2,(200000,1))); g=np.linalg.norm(v-q,axis=1); S=(v*v).sum(1)+(q*q).sum(1); print(f'(3) max of (|c_1|+|g|/2)/sqrt S = {np.max((abs(v[:,0]+q[:,0])/2+g/2)/np.sqrt(S)):.4f} (<=1)')
low=9
for n in (40.,200.):
    for _ in range(400):
        while True:
            v=rng.normal(size=3)*np.exp(rng.uniform(-3,math.log(n))); 
            if v@v<=n*n and abs(v[0])>=1/n: break
        m=400; xi=rng.uniform(1,2); rp=rng.uniform(1,2); ph=2*math.pi*(np.arange(m)+.5)/m; q=np.stack([np.full(m,xi),rp*np.cos(ph),rp*np.sin(ph)],1); g=np.linalg.norm(v-q,axis=1); c=(v+q)/2; S=v@v+(q*q).sum(1); R=np.linalg.norm(c,axis=1)*g; tau=np.minimum(1,(n*n-S/2)/R); low=min(low,np.mean(g*np.maximum(tau-4/(n*g),0)))
print(f'(4) min over v of the mean of |g|(tau-4/(n|g|))_+ over the angle: {low:.3f} (>=0.125)')
e1=e2=0
for _ in range(2000):
    v,q=rng.normal(size=3),rng.normal(size=3); s=rng.normal(size=3); s/=np.linalg.norm(s); h=1e-6; F=lambda q,e: (v+q)/2+e*np.linalg.norm(v-q)/2*s; gh=(v-q)/np.linalg.norm(v-q)
    for e in (1,-1): J=np.linalg.det(np.array([(F(q+h*d_,e)-F(q-h*d_,e))/(2*h) for d_ in np.eye(3)]).T); e1=max(e1,abs(J-(1-e*s@gh)/8))
    p=F(q,1)-v; yy=p@p/(p@s); e2=max(e2,abs(yy-np.linalg.norm(q-v)))
print(f'(5) Jacobian error {e1:.1e}, inversion |y|=|p|^2/(p.sigma) error {e2:.1e}')
om=rng.normal(size=(2000000,3)); om/=np.linalg.norm(om,axis=1)[:,None]; g=np.array([.3,-1.1,2.]); gn=np.linalg.norm(g); Phi=lambda s: np.exp(s[:,0]-.5*s[:,1]**2)*(1+s[:,2]); sg=g/gn-2*(om@(g/gn))[:,None]*om; print(f'(6) {4*math.pi*np.mean(abs(om@g)*Phi(sg)):.4f} = {2*math.pi*gn*np.mean(Phi(om)):.4f}')
C=1.;c1=1.
for K in (1e1,1e3,1e5):                                                 # (7) spike of height K and x-width 1/(K l): largest mass l in the spike for which the emission reproduces half of the height
    xs=np.linspace(1e-9,1,400001)
    def gain(l): W=l/K; y=np.exp(np.linspace(math.log(1e-9*W),math.log(W/2),4000)); z=c1*K*y; return 2*np.trapezoid(C*K*K*(exp1(z)+(1-np.exp(-z))/z),y)
    lo,hi=1e-9,1e3
    for _ in range(80): mid=math.sqrt(lo*hi); lo,hi=(mid,hi) if gain(mid)<K/2 else (lo,mid)
    print(f'(7) K={K:.0e}: a spike can maintain itself only if its mass is at least {lo:.3f} (independent of K)')
