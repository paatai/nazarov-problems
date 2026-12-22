# Curated by Paata Ivanisvili
# Facts used in the two supplements of audit_hostile_A4.md (evidence only).
# (1) Q^+(M,M)=nu(M)M through Q^+(f,f)(v)=(1/pi) int f(v+p)/|p| int_{q perp p} f(v+q)dq dp            (2) |v'-v|=|g|sin(theta/2), |v'-v_*|=|g|cos(theta/2), theta=angle(sigma,g); |v+p|^2+|v+q|^2=|v|^2+|v+p+q|^2 for p perp q
# (3) splitting of |g|: theta<=pi/2: |g|<=C<v_*><v>^{1/p}<v'>^{1/p'};  theta>=theta_0: |g|<=C(theta_0)<v><v_*>^{1/p}<v'>^{1/p'}
# (4) for S<=2(1-d)r^2 both |w'|,|w'_*|<=r with sigma-probability >= d                                 (5) T_+/T_- = 2 at M^2=(9+4 sqrt 6)/5
import numpy as np, math
from scipy.integrate import quad,dblquad
from scipy.optimize import brentq
rng=np.random.default_rng(5)
for R in (0.,.7,1.5,3.):                                                   # f = standard Maxwellian, v=(R,0,0): the plane integral is (2 pi)^{-1/2}exp(-(v.p^)^2/2)
    I=dblquad(lambda c,r: 2*math.pi*r*(2*math.pi)**-1.5*math.exp(-(R*R+2*R*r*c+r*r)/2)*(2*math.pi)**-.5*math.exp(-(R*c)**2/2),0,R+9,-1,1,epsabs=1e-11)[0]/math.pi
    nu=quad(lambda r: 4*math.pi*r*r*(2*math.pi)**-1.5*math.exp(-r*r/2)*((R+r**2/(3*R)) if r<R else (r+R*R/(3*r))),0,12,points=[R] if R>0 else None,limit=200)[0]
    print(f'(1) |v|={R}: Q^+(M,M)/(nu M) = {I/(nu*(2*math.pi)**-1.5*math.exp(-R*R/2)):.8f}')
n=400000; v=rng.normal(size=(n,3))*np.exp(rng.normal(0,2.5,(n,1))); q=rng.normal(size=(n,3))*np.exp(rng.normal(0,2.5,(n,1))); s=rng.normal(size=(n,3)); s/=np.linalg.norm(s,axis=1)[:,None]; g=v-q; gn=np.linalg.norm(g,axis=1); vp=(v+q)/2+gn[:,None]/2*s; qp=(v+q)/2-gn[:,None]/2*s
c=np.clip((s*g).sum(1)/gn,-1,1); sh=np.sqrt((1-c)/2); ch=np.sqrt((1+c)/2); print(f"(2) errors {np.max(abs(np.linalg.norm(vp-v,axis=1)-gn*sh)/(gn)):.1e} {np.max(abs(np.linalg.norm(vp-q,axis=1)-gn*ch)/gn):.1e}; {np.max(abs((vp**2).sum(1)+(qp**2).sum(1)-(v**2).sum(1)-(q**2).sum(1))/((v**2).sum(1)+(q**2).sum(1))):.1e}; p.q {np.max(abs(((vp-v)*(qp-v)).sum(1))/gn**2):.1e}")
br=lambda z: np.sqrt(1+(z**2).sum(1))
for p in (1.2,2.,2.8,6.):
    A=gn/(br(q)*br(v)**(1/p)*br(vp)**(1-1/p)); B=gn/(br(v)*br(q)**(1/p)*br(vp)**(1-1/p)); m=ch>=math.cos(math.pi/4); print(f'(3) p={p}: sup over theta<=pi/2 {A[m].max():.2f}; sup over theta>=.2 {B[sh>=math.sin(.1)].max():.2f}')
lo=9
for _ in range(20000):
    r=1.; d=rng.uniform(.01,.5); w=rng.normal(size=3); w*=rng.uniform(0,1)/np.linalg.norm(w); w2=rng.normal(size=3); w2*=rng.uniform(0,1)/np.linalg.norm(w2); S=w@w+w2@w2; k=math.sqrt(2*(1-d)*r*r/S)*rng.uniform(0,1)**.1; w*=k;w2*=k; S*=k*k; R=np.linalg.norm(w+w2)*np.linalg.norm(w-w2)/2; lo=min(lo,min(1,(r*r-S/2)/max(R,1e-300))/d)
print(f'(4) min of probability/d = {lo:.3f} (>=1)')
M=brentq(lambda M:(5*M*M-1)*(M*M+3)/(16*M*M)-2,1.1,5); print(f'(5) T_+=2T_- at M={M:.6f}, sqrt((9+4 sqrt6)/5)={math.sqrt((9+4*math.sqrt(6))/5):.6f}')
# (6) S2(B): Q^+(M 1_{|w|<=r},M 1_{|w|<=r})(v)/(M(v)<v>) against d, for |w|^2=2(1-d)r^2-1 (M standard Maxwellian, w=v): the quotient by d stays bounded below
# (7) S2(B): the recursion r_{n+1}^2=2(1-2^{-n-2})r_n^2-1, a_{n+1}=c 2^{-2n-3}a_n^2, a_0=1/2: log(1/a_n) R^2/r_n^2 is bounded independently of n and R
m=400000
for r in (3.,6.,12.):
    out=[]
    for d in (.5,.1,.02,.004):
        W=math.sqrt(2*(1-d)*r*r-1); q=rng.normal(size=(m,3)); z=2*rng.random(m)-1; ph=2*math.pi*rng.random(m); s=np.stack([z,np.sqrt(1-z*z)*np.cos(ph),np.sqrt(1-z*z)*np.sin(ph)],1); v0=np.array([W,0,0]); gn=np.linalg.norm(v0-q,axis=1); a=((v0+q)/2+gn[:,None]/2*s); b=((v0+q)/2-gn[:,None]/2*s); out.append(np.mean(gn*(((a**2).sum(1)<=r*r)&((b**2).sum(1)<=r*r)))/math.sqrt(1+W*W)/d)
    print(f'(6) r={r}: quotient/d for d=.5,.1,.02,.004:',np.round(out,3))
for R in (4.,20.,100.):
    for c in (.1,1e-3):
        x,L=R*R,math.log(2); best=0
        for n_ in range(60): x,L=2*(1-2.**(-n_-2))*x-1,2*L+(2*n_+3)*math.log(2)+math.log(1/c); best=max(best,L*R*R/x)
        print(f'(7) R={R}, c={c}: sup_n log(1/a_n) R^2/r_n^2 = {best:.2f}; r_n^2/(2^n R^2) >= {x/2.**60/R**2:.3f}')
