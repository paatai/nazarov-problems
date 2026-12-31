# Curated by Paata Ivanisvili
# (1) control of truth.py; (2) (FI) fails for q=2/5 and small k (claim in Section 1.4); (3) display formulas of Prop 6.4; (4) own rigorous proof of (HN2);
# (5) random test of Lemma 6.3; (6) random test of the grouping in Prop 5.6; (7) random test of the Z,W step in Prop 5.4; (8) map/harmonic measure in Prop 5.5.
import numpy as np
from flint import arb,ctx
from truth import Two,U,a,Hstar,Hlow,Dtab
rng=np.random.default_rng(5)
print('(1) b=-sum(p)/2 :',max(abs(T.b+sum(T.p)/2) for T in (Two(q,k) for q,k in ((.3,.01),(.1,.3),(.5,1e-4),(.02,.4),(1e-3,1e-5)))), ' period-1:',max(abs(Two(q,k).per-1) for q,k in ((.3,.01),(.1,.3),(.5,1e-4),(1e-3,1e-5))))
print('(2) q=.4: tau, H_*, n, max(H_*,q)-n (negative => (FI) false for d=0 and every D>0)')
for t in (1e3,3e3,1e4,3e4,1e5,1e6,1e8):
    q=.4;k=q/t;T=Two(q,k,60000) if t>1e6 else Two(q,k); print('   %.0e %.5f %.5f %.5f'%(t,Hstar(q,k),T.u2.max(),max(Hstar(q,k),q)-T.u2.max()))
e=0
for _ in range(20000):
    q=rng.uniform(1e-4,.5); t=np.exp(rng.uniform(-5,6.9)); k=q/t
    if k>.5: continue
    rho=np.sqrt((q+k)/(1+k)); be=1-q if q<=.1 else 1-q/2; H=np.pi/4*be*q/np.arctan(rho); n1=q/(2*a(k)); s=rng.uniform(1/(2*t+1),1); R=q+k/2
    e=max(e,abs(rho/q*H-np.pi*be/4*rho/np.arctan(rho)),abs(rho/q*n1-(1+2*k)*np.sqrt(1+t)/(4*(1+k))),abs(H/np.sqrt(q)-np.pi*be/4*np.sqrt((t+q)/(t+1))*rho/np.arctan(rho)),
      abs(n1/np.sqrt(q)-(1+2*k)*np.sqrt(t)/(4*np.sqrt(1+k)))/np.sqrt(t),abs(U(q,k,s*R)/np.sqrt(q)-np.sqrt((1-q*(1-s)+k/2*(1+s))*(1+1/(2*t))*(1-s))),abs(np.sqrt(q*(1-q+k))/np.sqrt(q)-np.sqrt(1-q+k)),abs(rho**2-k*(1+t)/(1+k)),
      abs(q+(1-q)*k/(1+k)-rho**2),abs(k/2/R-1/(2*t+1)))
print('(3) largest error of the display formulas:',e)
# (4) natural interval extension for (HN2), rho=sqrt q, 1/10<=q<=1/2, beta=1-q/2
ctx.prec=64; pi=arb.pi(); cnt=[0]
def iv(x,y): x,y=arb(x),arb(y); return (x+y)/2+((y-x)/2)*arb(0,1)
def quot(q0,q1,s0,s1):         # range of atan(sqrt q y)/atan sqrt q by the integral-free bound: split atan(rho y)=pi/2-atan(1/(rho y))
    r=iv(q0,q1).sqrt(); s=iv(s0,s1); w=(1-s)/(1+s); return (pi/2-(w/r).atan())/r.atan()
def f(q0,q1,s0,s1,be,d=0):
    cnt[0]+=1; q=iv(q0,q1); s=iv(s0,s1)
    if (1+(1-q)/q*2*s*s/(1+s*s)-be(q)*quot(q0,q1,s0,s1)).lower()>0: return True
    if d>36: return False
    if q1-q0>s1-s0: m=(q0+q1)/2; return f(q0,m,s0,s1,be,d+1) and f(m,q1,s0,s1,be,d+1)
    m=(s0+s1)/2; return f(q0,q1,s0,m,be,d+1) and f(q0,q1,m,s1,be,d+1)
print('(4) (HN2) on [3/32,1/2]x[0,1]:',f(.09375,.5,0.,1.,lambda q:1-q/2),'boxes',cnt[0]); cnt[0]=0
print('    control beta=1-0.45q:',f(.09375,.5,0.,1.,lambda q:1-arb('0.45')*q),'  control beta=1-0.35q:',f(.09375,.5,0.,1.,lambda q:1-arb('0.35')*q))
for Q0,Q1 in ((1e-3,.01),(.01,.1)): cnt[0]=0; print('    small q with beta=1-q on',(Q0,Q1),f(Q0,Q1,0.,1.,lambda q:1-q),cnt[0])
# grid for the hand part: all y (also s<0), all k
m=9
for q in np.geomspace(1e-7,.1,60):
    for k in (0,1e-6,1e-3,.05,.5):
        r=np.sqrt((q+k)/(1+k)); s=np.linspace(-.999999,.999999,20001); m=min(m,((1+(1-q)/q*2*s*s/(1+s*s)-(1-q)*np.arctan(r*(1+s)/(1-s))/np.arctan(r))/q).min())
print('    hand part, min of (right-left)/q on a grid:',m)
# (5)
bad=n=0
while n<200000:
    q=rng.uniform(0,.5);k=rng.uniform(0,.5);D=rng.uniform(0,.6);H=rng.uniform(0,.6);nn=rng.uniform(0,.5)*H; l=1+2*D;aD=a(D);r2=(q+k)/(1+k);Z2=max(H,r2);mm=min(k,(1+k)*max(H-q,0)/(1-q))
    if not(H>=l*nn and 2*aD*Z2>=k and 4*aD*(Z2-l*nn)>=k and 2*aD*H>=mm and 4*aD*(H-l*nn)>=mm): 
        n+=1; continue
    n+=1; d=np.linspace(0,k/(1+k),60); Z=np.maximum(H,q+(1-q)*d); bad+= (aD*np.minimum(2*Z,4*(Z-l*nn))-(1+k)*d).min()<-1e-12
print('(5) Lemma 6.3 violated:',bad,'of',n)
# (6)
bad=0;mx=0;cs=[0,0,0,0]
for _ in range(60000):
    N=rng.integers(1,9); L=rng.dirichlet(np.ones(N)*rng.choice([.2,1,5])); g=rng.exponential(rng.choice([.02,.1,.3,1]),N-1); lf=np.concatenate([[0],np.cumsum(L[:-1]+g)]); rt=lf+L; u=rng.uniform(0,1,N); D=rng.uniform(.001,.5); l=1+2*D
    i0=int(np.argmax(u)); cg=np.concatenate([[0],np.cumsum(g)]); gam=abs(cg-cg[i0]); I=gam<=D; 
    lenI=rt[I].max()-lf[I].min(); bad+= lenI>l+1e-12 or not all(I[np.where(I)[0].min():np.where(I)[0].max()+1])
    if I.all(): cs[0]+=1; continue
    out=np.where(~I)[0]; y1=out[np.argmax(u[out])]; w=l-L[out].sum(); side=np.sign(np.arange(N)-i0); Rg=np.array([j for j in out if side[j]==side[y1] and abs(gam[j]-gam[y1])<w/2])
    lenR=rt[Rg].max()-lf[Rg].min(); mx=max(mx,lenR/l); bad+= lenR>=l or w<2*D-1e-12 or len(Rg)!=Rg.max()-Rg.min()+1
    rest=[j for j in out if j not in Rg]; bad+= gam[y1]<=D
    if rest:
        y2=rest[int(np.argmax(u[rest]))]; dist=abs(cg[y2]-cg[y1]); bad+= gam[y2]<=D or dist<D-1e-12; cs[1 if side[y2]==side[y1] else 2]+=1
    else: cs[3]+=1
print('(6) grouping violated:',bad,' max length(R)/l',mx,' cases [all in I, y2 same side, y2 other side, no y2]:',cs)
# (7)
bad=0;mn=9
for _ in range(4000):
    q=rng.uniform(.01,.5);k=np.exp(rng.uniform(-6,0));t=rng.uniform(1,12);s1,s2=1-q,q
    f1=rng.uniform(-s1-k/2,-k/2,8)*t;f2=rng.uniform(k/2,k/2+s2,8)*t;c1=rng.normal(size=8)+1j*rng.normal(size=8);c2=(rng.normal(size=8)+1j*rng.normal(size=8))*np.exp(rng.normal())
    x=np.linspace(-40/t,40/t,6001);E1=np.exp(2j*np.pi*np.outer(x,f1));E2=np.exp(2j*np.pi*np.outer(x,f2));F=[E1 @ c1,E2 @ c2];dF=[E1 @ (c1*2j*np.pi*f1),E2 @ (c2*2j*np.pi*f2)];sup=[abs(c1).sum(),abs(c2).sum()]
    # Bernstein uses the sup over R; use M=(max of l1 norms)^2 only as upper bound for |F'-2 pi i c F|; test the algebraic inequality at x0 with M^(1/2):=that bound
    i=int(np.argmax([abs(F[0]).max(),abs(F[1]).max()]));j=1-i;x0=int(np.argmax(abs(F[i])));sg=[s1,s2];cen=[(-s1/2-k/2)*t,(k/2+s2/2)*t]
    ri=abs(dF[i][x0]-2j*np.pi*cen[i]*F[i][x0]);rj=abs(dF[j][x0]-2j*np.pi*cen[j]*F[j][x0]);W=abs(F[i][x0]*dF[j][x0]-dF[i][x0]*F[j][x0])
    low=np.pi*t*(2*k+1)*abs(F[i][x0]*F[j][x0])-ri*abs(F[j][x0])-rj*abs(F[i][x0]); bad+= W<low-1e-9*(1+W)
    Z=abs(F[0])**2-abs(F[1])**2; bad+= abs(Z-((F[0]+F[1])*np.conj(F[0]-F[1])).real).max()>1e-9*max(sup)**2
print('(7) Z/W identities violated:',bad)
# (8)
e=0
for _ in range(2000):
    q=rng.uniform(1e-3,.5);k=rng.uniform(1e-4,.5);a0=(1-q)/2;de=rng.uniform(1e-3,1-1e-3)*2*a0;xi=a0-de;y=np.sqrt((a0+xi)/(a0-xi));rho=np.sqrt((q+k)/(1+k))
    v=np.linspace(0,np.sqrt(q+k),4001);s=v*v;den=2/np.pi*np.sqrt(de*(2*a0-de))/((s+de)*np.sqrt(s+2*a0));om=np.trapezoid(den,v)
    e=max(e,abs(om-2/np.pi*np.arctan(rho*y)),abs(np.sqrt(a0**2-xi**2)-(1-q)*y/(1+y*y)))
print('(8) density of Step 4 integrates to (2/pi)atan(rho y), error',e)
