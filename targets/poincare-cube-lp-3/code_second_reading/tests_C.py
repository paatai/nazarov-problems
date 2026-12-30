# Curated by Paata Ivanisvili
# Proposition C (3.4): (k) k<=1 with equality only at v=1/2; (i) each inequality of the proof on random monotone y; (ii) sup of q int (kB)^q dv / D by the dual
# iteration, compared with q (2/pi)^{q/2} Lam(p)^{-(q-1)}; (iii) an explicit constant C; (iv) G'_p against the claimed lower bound
import numpy as np
from math import erf,erfc,sqrt,pi,exp,log
from lam import lam1
x=np.linspace(-37,37,148001); dx=x[1]-x[0]
V=np.array([.5*erfc(-t/sqrt(2)) for t in x]); W=V[::-1]; lg=-x*x/2-.5*log(2*pi); g=np.exp(lg)
k=2*sqrt(2/pi)*V*W/g
i=np.argmax(k); print("(k) max k =",k.max(),"at v =",V[i],"; k decreasing in |x|:",bool((np.diff(k[x>=0])<=1e-15).all()),"; k(3/4) =",np.interp(.75,V,k))
# (i) random step functions y with jumps at t_1<..<t_n in (0,1), made admissible: int |y|^{q-1} sgn y dv = 0
rng=np.random.default_rng(1); v=np.linspace(.25,.75,2001); gm=np.interp(v,V[(V>.2)&(V<.8)],k[(V>.2)&(V<.8)]); viol=np.zeros(4,int); best={}; skipped=[0]
def test(q,n,edge):
    t=np.sort(rng.random(n)**(edge if rng.random()<.5 else 1)); t=1-t[::-1] if rng.random()<.5 else t
    f=np.cumsum(np.concatenate([[0],rng.exponential(size=n)**2])); L=np.diff(np.concatenate([[0],t,[1]])); f=f-(f*L).sum()          # f = phi-m, mean 0
    p=q/(q-1); y=np.sign(f)*abs(f)**(p-1); D=(abs(y)**q*L).sum()
    if not D>0: skipped[0]+=1; return
    P=np.concatenate([[0],np.cumsum(y*L)]); b=np.concatenate([[0],t,[1]])
    Y=np.interp(v,b,P); Am=Y/v; Ap=(P[-1]-Y)/(1-v); B=(Ap-Am)/2; j=np.argmax(f>0); v0=b[j]                                       # sign change at v0
    viol[0]+=(B<-1e-12).any() or (B**q>D/(2*v*(1-v))*(1+1e-9)).any()
    for s,z,z0 in ((1,v,v0),(-1,1-v,1-v0)):
        m=z>z0
        if not m.any(): continue
        tt=z0/z[m]
        if z0>=1/8:
            viol[1]+=(B[m]**q>8*D*((1+tt)/2)**q*(1+1e-9)).any() or (((1+tt)/2)**q>np.exp(-2/3*q*(z[m]-z0))*(1+1e-9)).any()
            viol[2]+=(B[m]**q).sum()*(v[1]-v[0])>12*D/q*(1+1e-3)
        else: viol[3]+=(B[m]**q>8*D*.75**q*(1+1e-9)).any()
    best[q]=max(best.get(q,0),q*((gm*B)**q).sum()*(v[1]-v[0])/D)
for q in (3.,4.,6.,10.,30.,100.):
    for r in range(4000): test(q,int(rng.integers(1,9)),float(rng.choice([1,3,8])))
print("(i) 24000 random y: violations of Jensen bound, case v0>=1/8 (pointwise), its integral, case v0<1/8:",viol,"; degenerate samples skipped:",skipped[0])
print("    largest q*int_{1/4}^{3/4}(kB)^q/D:",{q:float(round(b,3)) for q,b in best.items()})
def sup(q,start,it=6000):
    p=q/(q-1); X=np.linspace(-12,12,24001); d=X[1]-X[0]; G=np.exp(-X*X/2)/sqrt(2*pi)*d; h=start(X)
    for _ in range(it):
        f=np.cumsum(h)*d-h*d/2; m=(f*G).sum(); f-=m; y=np.sign(f)*abs(f)**(p-1); yc=y-(y*G).sum(); I=np.cumsum((yc*G)[::-1])[::-1]-yc*G/2; J=-(np.cumsum(yc*G)-yc*G/2)
        u=np.maximum(np.where(X>0,I,J),0)/(G/d); val=q*(2/pi)**(q/2)*(u**q*G).sum()/(abs(f)**p*G).sum(); h=u**(q-1); h/=(h**p*G).sum()**(1/p)
    return val,X[np.argmin(abs(f))]
for q in (3.,5.,12.,20.):
    p=q/(q-1); a=[sup(q,s) for s in (lambda X:np.exp(-(X-1)**2),lambda X:np.exp(-abs(X+1.5)*2)+.1)]
    print(f"(ii) q={q}: sup of q int(kB)^q/D from two non-odd starts {[round(float(t[0]),5) for t in a]} (zeros {[round(float(t[1]),3) for t in a]}); q(2/pi)^(q/2) Lam^-(q-1) = {q*(2/pi)**(q/2)*lam1(0.,p)**-(q-1):.5f}")
o=lambda q: sqrt(2/pi)*(k[(V<.25)|(V>.75)]**(q-1)).sum()*dx+(2*sqrt(2/pi)*(2*sqrt(2/pi))**(q-1)*37**(2-q)/(q-2))
Q=np.concatenate([np.linspace(3,12,91),np.linspace(12.5,200,376)]); c=[q*o(q) for q in Q]; c2=[max(24,4*q*.75**q) for q in Q]; T=np.array(c)+np.array(c2)
print(f"(iii) q*(outer part)/D <= {max(c):.3f} (at q={Q[int(np.argmax(c))]:.1f}); total constant C <= {T.max():.3f}; log C+(1/2)log(pi/2) = {log(T.max())+.5*log(pi/2):.3f}")
for p in (1.02,1.05,1.1,1.2,1.5): print(f"(iv) p={p}: claimed lower bound with this C: {sqrt(2/pi)*exp((p-1)*(log(1/(p-1))-log(T.max())-.5*log(pi/2))):.5f} <= Lam={lam1(0.,p):.5f}")
